// Kheta Tool's own sensor reader: no window, no tray icon. It reads the PC's sensors through LibreHardwareMonitorLib
// (MPL-2.0, the unmodified library) and answers GET /data.json on 127.0.0.1 with the tree Kheta Tool understands.
//  - measures only when it is asked (at most once a second), rarely in between so that the maximums stay right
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
using System.Text;
using System.Threading;
using LibreHardwareMonitor.Hardware;

[assembly: AssemblyTitle("Kheta Tool sensors")]
[assembly: AssemblyProduct("Kheta Tool")]
[assembly: AssemblyVersion("1.0.0.0")]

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

    static void Write(StringBuilder b, IHardware hw)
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
                bool ok = head.StartsWith("GET /data.json ") &&
                          head.IndexOf("\r\nHost: 127.0.0.1:" + Port + "\r\n", StringComparison.OrdinalIgnoreCase) > 0;
                byte[] body = new byte[0];
                if (ok) { asked = Clock.ElapsedMilliseconds; body = Measure(FreshMs); }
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
                lock (Gate) { try { computer.Close(); } catch (Exception) { } Environment.Exit(0); }
            }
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
            IsStorageEnabled = true, IsControllerEnabled = true, IsPsuEnabled = true, IsBatteryEnabled = true,
            IsPowerMonitorEnabled = true, IsNetworkEnabled = false };
        computer.Open();
        Measure(0);
        new Thread(Watch) { IsBackground = true }.Start();
        while (true)
        {
            TcpClient c = listener.AcceptTcpClient();
            ThreadPool.QueueUserWorkItem(_ => Serve(c));
        }
    }
}
