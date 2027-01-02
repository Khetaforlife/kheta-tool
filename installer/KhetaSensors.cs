// Kheta Tool's own sensor reader: no window, no tray icon. It reads the PC's sensors through LibreHardwareMonitorLib
// (MPL-2.0, the unmodified library) and answers GET /data.json on 127.0.0.1 with the tree Kheta Tool understands.
//  - measures only when it is asked (at most once a second), rarely in between so that the maximums stay right
//  - GET /fps.json: frames per second of the running programs, counted only while somebody asks (see Fps below)
//  - the drives are asked on threads of their own: one that does not answer cannot hold up the rest
//  - closes itself when Kheta Tool is no longer running
// Built by build.ps1 with the C# compiler that is part of Windows (C# 5 syntax only).
using System;
using System.Collections.Generic;
using System.Diagnostics;
using System.Globalization;
using System.IO;
using System.Linq;
using System.Net;
using System.Net.Sockets;
using System.Reflection;
using System.Runtime.InteropServices;
using System.Text;
using System.Threading;
using LibreHardwareMonitor.Hardware;

[assembly: AssemblyTitle("Kheta Tool sensors")]
[assembly: AssemblyProduct("Kheta Tool")]
[assembly: AssemblyVersion("1.2.0.0")]

// Frames per second: Windows itself reports every finished frame (event tracing). Nothing is put into the games. Direct3D
// tells it through DXGI / D3D9, the rest (OpenGL, Vulkan) through the graphics kernel. Only the process id and the time of an
// event are read. The session exists while the number is asked for, and ends 15 seconds after the last question.
static class Fps
{
    const string Name = "KhetaToolFps";
    const long Second = 10000000;                            // of the event clock (100 ns)
    static readonly Guid Dxgi = new Guid("ca11c036-0102-4a2d-a6ad-f03cfed5d3c9");
    static readonly Guid D3d9 = new Guid("783aca0a-790e-4d7f-8451-aa850511c6b9");
    static readonly Guid Kernel = new Guid("802ec45a-1e99-4b83-9920-87c98277ba9d");
    static readonly object Gate = new object();
    static readonly Stopwatch Clock = Stopwatch.StartNew();
    static readonly Dictionary<int, Queue<long>> direct = new Dictionary<int, Queue<long>>(), kernel = new Dictionary<int, Queue<long>>();
    static ulong session, trace;
    static long asked, retry;
    static OnEvent keep;                                     // the system holds only a pointer to it
    static long latest;

    delegate void OnEvent(IntPtr record);

    [DllImport("advapi32", CharSet = CharSet.Unicode)] static extern int StartTraceW(out ulong handle, string name, IntPtr props);
    [DllImport("advapi32", CharSet = CharSet.Unicode)] static extern int ControlTraceW(ulong handle, string name, IntPtr props, uint code);
    [DllImport("advapi32")] static extern int EnableTraceEx2(ulong handle, ref Guid provider, uint code, byte level, ulong any, ulong all, uint wait, IntPtr par);
    [DllImport("advapi32", CharSet = CharSet.Unicode, SetLastError = true)] static extern ulong OpenTraceW(IntPtr logfile);
    [DllImport("advapi32")] static extern int ProcessTrace(ulong[] handles, uint count, IntPtr start, IntPtr end);
    [DllImport("advapi32")] static extern int CloseTrace(ulong handle);

    static IntPtr Zero(int size)
    {
        IntPtr p = Marshal.AllocHGlobal(size);
        for (int i = 0; i < size; i++) Marshal.WriteByte(p, i, 0);
        return p;
    }

    static IntPtr Props()                                    // EVENT_TRACE_PROPERTIES + room for the name
    {
        const int size = 120 + 512;
        IntPtr p = Zero(size);
        Marshal.WriteInt32(p, 0, size);
        Marshal.WriteInt32(p, 40, 1);                        // clock: performance counter
        Marshal.WriteInt32(p, 44, 0x20000);                  // WNODE_FLAG_TRACED_GUID
        Marshal.WriteInt32(p, 48, 64);                       // KB a buffer
        Marshal.WriteInt32(p, 64, 0x100);                    // real time, no file
        Marshal.WriteInt32(p, 68, 1);                        // handed over every second
        Marshal.WriteInt32(p, 116, 120);
        return p;
    }

    static void Enable(Guid provider, ulong keyword, short id)
    {
        IntPtr ids = Zero(8), filter = Zero(16), par = Zero(48);     // only this one event reaches us
        try
        {
            Marshal.WriteByte(ids, 0, 1); Marshal.WriteInt16(ids, 2, 1); Marshal.WriteInt16(ids, 4, id);
            Marshal.WriteInt64(filter, 0, ids.ToInt64()); Marshal.WriteInt32(filter, 8, 6); Marshal.WriteInt32(filter, 12, unchecked((int)0x80000200));
            Marshal.WriteInt32(par, 0, 2); Marshal.WriteIntPtr(par, 32, filter); Marshal.WriteInt32(par, 40, 1);
            EnableTraceEx2(session, ref provider, 1, 5, keyword, 0, 0, par);
        }
        finally { Marshal.FreeHGlobal(ids); Marshal.FreeHGlobal(filter); Marshal.FreeHGlobal(par); }
    }

    static void Event(IntPtr r)
    {
        try
        {
            int id = (ushort)Marshal.ReadInt16(r, 40), pid = Marshal.ReadInt32(r, 12);
            Dictionary<int, Queue<long>> to = id == 42 || id == 1 ? direct : id == 184 ? kernel : null;
            if (to == null || pid <= 4) return;
            long t = Marshal.ReadInt64(r, 16);
            lock (Gate)
            {
                Queue<long> q;
                if (!to.TryGetValue(pid, out q)) to[pid] = q = new Queue<long>();
                q.Enqueue(t);
                if (t > latest) latest = t;
                while (t - q.Peek() > Second) q.Dequeue();
            }
        }
        catch (Exception) { }
    }

    static void Start()                                      // inside the lock
    {
        IntPtr p = Props(), log = Zero(448), name = Marshal.StringToHGlobalUni(Name);
        try
        {
            ControlTraceW(0, Name, p, 1);                    // left behind by a crash
            Marshal.FreeHGlobal(p); p = Props();
            if (StartTraceW(out session, Name, p) != 0) { session = 0; return; }
            Enable(Dxgi, 0, 42); Enable(D3d9, 0, 1); Enable(Kernel, 0x8000000, 184);
            keep = Event;
            Marshal.WriteIntPtr(log, 8, name);
            Marshal.WriteInt32(log, 28, 0x100 | 0x10000000);          // real time, event records
            Marshal.WriteIntPtr(log, 424, Marshal.GetFunctionPointerForDelegate(keep));
            trace = OpenTraceW(log);
            if (trace == ulong.MaxValue) { trace = 0; End(); return; }
            ulong mine = trace;
            new Thread(() => ProcessTrace(new[] { mine }, 1, IntPtr.Zero, IntPtr.Zero)) { IsBackground = true, Priority = ThreadPriority.BelowNormal }.Start();
        }
        finally { Marshal.FreeHGlobal(p); Marshal.FreeHGlobal(log); Marshal.FreeHGlobal(name); }
    }

    static void End()                                        // inside the lock
    {
        if (session != 0)
        {
            IntPtr p = Props();
            ControlTraceW(session, null, p, 1);
            Marshal.FreeHGlobal(p); session = 0;
        }
        if (trace != 0) { CloseTrace(trace); trace = 0; }
        direct.Clear(); kernel.Clear(); latest = 0;
    }

    public static void Stop() { lock (Gate) End(); }

    public static void Rest() { lock (Gate) if (session != 0 && Clock.ElapsedMilliseconds - asked > 15000) End(); }

    /// {"process id": frames per second, ...}
    public static string Json()
    {
        lock (Gate)
        {
            asked = Clock.ElapsedMilliseconds;
            if (session == 0 && asked >= retry) { retry = asked + 30000; Start(); }
            var b = new StringBuilder("{");
            foreach (var from in new[] { direct, kernel })
                foreach (int pid in from.Keys.ToArray())
                {
                    Queue<long> q = from[pid];
                    long last = q.Last();
                    if (latest - last > 2 * Second || DateTime.UtcNow.ToFileTimeUtc() - last > 4 * Second) { from.Remove(pid); continue; }
                    if (from == kernel && direct.ContainsKey(pid) || q.Count < 3 || last <= q.Peek()) continue;
                    b.Append(b.Length > 1 ? "," : "").Append('"').Append(pid).Append("\":")
                     .Append(((q.Count - 1) * (double)Second / (last - q.Peek())).ToString("F1", CultureInfo.InvariantCulture));
                }
            return b.Append('}').ToString();
        }
    }
}

// The drives. A failing or busy one can keep a question waiting for minutes, so each has its own thread, and the answer holds
// what is known so far. A drive silent for longer than OldMs is left out: an old temperature would mislead.
static class Drives
{
    const int OldMs = 30000;
    class One { public IHardware Hw; public string Text; public long At; public readonly AutoResetEvent Ask = new AutoResetEvent(false); }
    static readonly List<One> all = new List<One>();
    static readonly Stopwatch Clock = Stopwatch.StartNew();

    public static void Start()
    {
        new Thread(() =>
        {
            try
            {
                var c = new Computer { IsStorageEnabled = true };
                c.Open();                                    // asks every drive, may take long
                foreach (IHardware hw in c.Hardware)
                {
                    var d = new One { Hw = hw };
                    lock (all) all.Add(d);
                    new Thread(() => Loop(d)) { IsBackground = true }.Start();
                }
            }
            catch (Exception) { }
        }) { IsBackground = true }.Start();
    }

    static void Loop(One d)
    {
        while (true)
        {
            string text = null;
            try { d.Hw.Update(); var b = new StringBuilder(4096); KhetaSensors.Write(b, d.Hw); text = b.ToString(); }
            catch (Exception) { }
            lock (all) { if (text != null) { d.Text = text; d.At = Clock.ElapsedMilliseconds; } }
            d.Ask.WaitOne();
        }
    }

    public static void Write(StringBuilder b)                // what the last round found; asks for the next one
    {
        lock (all)
            foreach (One d in all)
            {
                if (d.Text != null && Clock.ElapsedMilliseconds - d.At < OldMs) b.Append(d.Text);
                d.Ask.Set();
            }
    }
}

static class KhetaSensors
{
    const int Port = 8086;
    const int FreshMs = 900;             // a younger measurement is answered again
    const int IdleMs = 15000;            // nobody asks: measured this rarely
    const int AloneMs = 60000;           // Kheta Tool gone for this long: exit
    static readonly object Gate = new object();
    static readonly Stopwatch Clock = Stopwatch.StartNew();
    static Computer computer;
    static long measured = -FreshMs, asked;
    static byte[] answer;

    static readonly Dictionary<SensorType, string[]> Types = new Dictionary<SensorType, string[]> {
        { SensorType.Voltage, new[] { "Voltages", "voltage", "{0:F3} V" } },
        { SensorType.Current, new[] { "Currents", "current", "{0:F3} A" } },
        { SensorType.Clock, new[] { "Clocks", "clock", "{0:F1} MHz" } },
        { SensorType.Load, new[] { "Load", "load", "{0:F1} %" } },
        { SensorType.Temperature, new[] { "Temperatures", "temperature", "{0:F1} °C" } },
        { SensorType.Fan, new[] { "Fans", "fan", "{0:F0} RPM" } },
        { SensorType.Flow, new[] { "Flows", "flow", "{0:F1} L/h" } },
        { SensorType.Control, new[] { "Controls", "control", "{0:F1} %" } },
        { SensorType.Level, new[] { "Levels", "level", "{0:F1} %" } },
        { SensorType.Power, new[] { "Powers", "power", "{0:F1} W" } },
        { SensorType.Data, new[] { "Data", "data", "{0:F1} GB" } },
        { SensorType.SmallData, new[] { "Data", "data", "{0:F1} MB" } },
        { SensorType.Factor, new[] { "Factors", "factor", "{0:F3}" } },
        { SensorType.Frequency, new[] { "Frequencies", "clock", "{0:F1} Hz" } },
        { SensorType.Throughput, new[] { "Throughput", "throughput", null } },
        { SensorType.TimeSpan, new[] { "Times", "time", null } },
        { SensorType.Timing, new[] { "Timings", "time", "{0:F3} ns" } },
        { SensorType.Energy, new[] { "Capacities", "energy", "{0:F0} mWh" } },
        { SensorType.Noise, new[] { "Noise Levels", "loudspeaker", "{0:F0} dBA" } },
        { SensorType.Conductivity, new[] { "Conductivities", "voltage", "{0:F1} µS/cm" } },
        { SensorType.Humidity, new[] { "Humidity Levels", "humidity", "{0:F0} %" } },
    };

    static string Icon(HardwareType t)
    {
        switch (t)
        {
            case HardwareType.Cpu: return "cpu";
            case HardwareType.GpuNvidia: return "nvidia";
            case HardwareType.GpuAmd: return "amd";
            case HardwareType.GpuIntel: return "intel";
            case HardwareType.Storage: return "hdd";
            case HardwareType.Motherboard: return "mainboard";
            case HardwareType.SuperIO:
            case HardwareType.EmbeddedController: return "chip";
            case HardwareType.Memory: return "ram";
            case HardwareType.Network: return "nic";
            case HardwareType.Cooler: return "fan";
            case HardwareType.Psu: return "power-supply";
            case HardwareType.Battery: return "battery";
            case HardwareType.PowerMonitor: return "powermonitor";
            default: return "computer";
        }
    }

    static string Text(ISensor s, float? v)
    {
        if (!v.HasValue) return "-";
        CultureInfo c = CultureInfo.InvariantCulture;
        if (s.SensorType == SensorType.Throughput)
            return v < 1048576 ? string.Format(c, "{0:F1} KB/s", v / 1024) : string.Format(c, "{0:F1} MB/s", v / 1048576);
        if (s.SensorType == SensorType.TimeSpan)
            return string.Format(c, "{0:g}", TimeSpan.FromSeconds(v.Value));
        string[] t;
        return string.Format(c, Types.TryGetValue(s.SensorType, out t) ? t[2] : "{0}", v);
    }

    static void Quote(StringBuilder b, string s)
    {
        b.Append('"');
        foreach (char ch in s ?? "")
        {
            if (ch == '"' || ch == '\\') b.Append('\\').Append(ch);
            else if (ch < ' ') b.Append("\\u").Append(((int)ch).ToString("x4"));
            else b.Append(ch);
        }
        b.Append('"');
    }

    static void Open(StringBuilder b, string text, string icon)
    {
        b.Append("{\"Text\":"); Quote(b, text);
        b.Append(",\"ImageURL\":\"images_icon/").Append(icon).Append(".png\",\"Children\":[");
    }

    static void Close(StringBuilder b)
    {
        if (b[b.Length - 1] == ',') b.Length--;
        b.Append("]},");
    }

    public static void Write(StringBuilder b, IHardware hw)
    {
        Open(b, hw.Name, Icon(hw.HardwareType));
        foreach (var group in hw.Sensors.GroupBy(s => s.SensorType).OrderBy(g => g.Key))
        {
            string[] t;
            if (!Types.TryGetValue(group.Key, out t)) t = new[] { group.Key.ToString(), "factor", null };
            Open(b, t[0], t[1]);
            foreach (ISensor s in group.Reverse().OrderBy(x => x.Index))
            {
                if (s.ValuesTimeWindow != TimeSpan.Zero) s.ValuesTimeWindow = TimeSpan.Zero;   // no history: less memory
                b.Append("{\"Text\":"); Quote(b, s.Name);
                b.Append(",\"SensorId\":"); Quote(b, s.Identifier.ToString());
                b.Append(",\"Type\":\"").Append(s.SensorType).Append('"');
                b.Append(",\"Min\":"); Quote(b, Text(s, s.Min));
                b.Append(",\"Value\":"); Quote(b, Text(s, s.Value));
                b.Append(",\"Max\":"); Quote(b, Text(s, s.Max));
                b.Append("},");
            }
            Close(b);
        }
        foreach (IHardware sub in hw.SubHardware) Write(b, sub);
        Close(b);
    }

    static void Update(IHardware hw)
    {
        try { hw.Update(); } catch (Exception) { }          // one failing part must not stop the others
        foreach (IHardware sub in hw.SubHardware) Update(sub);
    }

    static byte[] Measure(int maxAge)
    {
        lock (Gate)
        {
            if (answer != null && Clock.ElapsedMilliseconds - measured < maxAge) return answer;
            measured = Clock.ElapsedMilliseconds;
            var b = new StringBuilder(answer == null ? 32768 : answer.Length + 1024);
            Open(b, "Sensor", "computer");
            foreach (IHardware hw in computer.Hardware.OrderBy(h => h.HardwareType)) { Update(hw); Write(b, hw); }
            Drives.Write(b);
            Close(b); b.Length--;
            return answer = Encoding.UTF8.GetBytes(b.ToString());
        }
    }

    static void Serve(TcpClient client)
    {
        try
        {
            using (client)
            {
                client.ReceiveTimeout = client.SendTimeout = 3000;
                NetworkStream net = client.GetStream();
                var buf = new byte[4096];
                int n = 0, got;
                string head = "";
                while (n < buf.Length && (got = net.Read(buf, n, buf.Length - n)) > 0)
                {
                    n += got;
                    head = Encoding.ASCII.GetString(buf, 0, n);
                    if (head.Contains("\r\n\r\n")) break;
                }
                // only this PC's own programs: a web page that points its name at 127.0.0.1 has another Host
                bool fps = head.StartsWith("GET /fps.json ");
                bool ok = (fps || head.StartsWith("GET /data.json ")) &&
                          head.IndexOf("\r\nHost: 127.0.0.1:" + Port + "\r\n", StringComparison.OrdinalIgnoreCase) > 0;
                byte[] body = new byte[0];
                if (ok) { asked = Clock.ElapsedMilliseconds; body = fps ? Encoding.ASCII.GetBytes(Fps.Json()) : Measure(FreshMs); }
                byte[] h = Encoding.ASCII.GetBytes("HTTP/1.1 " + (ok ? "200 OK" : "404 Not Found") +
                    "\r\nContent-Type: application/json; charset=utf-8\r\nContent-Length: " + body.Length +
                    "\r\nConnection: close\r\n\r\n");
                net.Write(h, 0, h.Length);
                net.Write(body, 0, body.Length);
            }
        }
        catch (Exception) { }                                // the asker went away
    }

    static bool ToolRuns()
    {
        Process[] p = Process.GetProcessesByName("Kheta Tool");
        foreach (Process x in p) x.Dispose();
        return p.Length > 0;
    }

    static void Watch()
    {
        long seen = Clock.ElapsedMilliseconds;
        while (true)
        {
            Thread.Sleep(5000);
            long now = Clock.ElapsedMilliseconds;
            if (now - asked < AloneMs || ToolRuns()) seen = now;
            if (now - seen > AloneMs)
            {
                Fps.Stop();
                lock (Gate) { try { computer.Close(); } catch (Exception) { } Environment.Exit(0); }
            }
            Fps.Rest();
            Measure(IdleMs);
        }
    }

    static int Main()
    {
        Process.GetCurrentProcess().PriorityClass = ProcessPriorityClass.BelowNormal;
        var listener = new TcpListener(IPAddress.Loopback, Port);
        listener.ExclusiveAddressUse = true;
        try { listener.Start(); } catch (SocketException) { return 2; }      // already running
        computer = new Computer {
            IsCpuEnabled = true, IsGpuEnabled = true, IsMotherboardEnabled = true, IsMemoryEnabled = true,
            IsControllerEnabled = true, IsPsuEnabled = true, IsBatteryEnabled = true,
            IsPowerMonitorEnabled = true, IsNetworkEnabled = false };
        computer.Open();
        Drives.Start();
        Measure(0);
        new Thread(Watch) { IsBackground = true }.Start();
        while (true)
        {
            TcpClient c = listener.AcceptTcpClient();
            ThreadPool.QueueUserWorkItem(_ => Serve(c));
        }
    }
}
