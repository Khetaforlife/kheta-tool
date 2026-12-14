"""Reads a vendor program that Kheta Tool could not read by itself: the user browses to its program / shortcut / folder,
Kheta Tool finds the settings files that belong to it (install folder + the usual data folders, same on Windows and
Linux) and lets the user view and change their values. Every file is backed up once before the first change
(<file>.kheta-bak) and can be restored. Only plain-text settings files are changed (JSON, INI / conf / properties,
YAML-like key: value); XML and others are listed read-only (open in the default editor).
Nothing is run, downloaded or sent anywhere."""
import json
import os
import re
import shutil
import subprocess

from . import plat

EDITABLE = {".json": "json", ".ini": "ini", ".cfg": "ini", ".conf": "ini", ".config": "ini", ".properties": "ini",
            ".yaml": "ini", ".yml": "ini", ".toml": "ini", ".settings": "json"}
READONLY = {".xml"}
SKIP_DIRS = {"node_modules", "locales", "locale", "translations", "cache", "code cache", "gpucache", "logs", "log",
             "crashpad", "temp", "tmp", "__pycache__", "platforms", "imageformats", "styles", "qml", "resources", "plugins"}
MAX_FILES, MAX_BYTES, MAX_ENTRIES = 150, 1_000_000, 500


# --------------------------------------------------------------------------- what the user picked
def resolve(path):
    """-> (program or None, install folder). Accepts a program, a shortcut (.lnk / .url / .desktop) or a folder."""
    path = os.path.normpath(os.path.expanduser((path or "").strip().strip('"')))
    low = path.lower()
    if os.path.isdir(path):
        return None, path
    if low.endswith(".lnk") and plat.IS_WIN:
        try:
            t = subprocess.run(["powershell", "-NoProfile", "-Command",
                                f"(New-Object -ComObject WScript.Shell).CreateShortcut('{path}').TargetPath"],
                               capture_output=True, text=True, timeout=10, creationflags=0x08000000).stdout.strip()
            if t and os.path.exists(t):
                path = t
        except (OSError, subprocess.SubprocessError):
            pass
    elif low.endswith(".desktop"):
        try:
            for line in open(path, encoding="utf-8", errors="replace"):
                if line.startswith("Exec="):
                    exe = line[5:].strip().split(" ")[0].strip('"')
                    exe = shutil.which(exe) or exe
                    if os.path.exists(exe):
                        path = exe
                    break
        except OSError:
            pass
    return path, os.path.dirname(os.path.realpath(path))


def names_of(program, folder):
    """Words that identify the program in data folder names (file name, folder name, company)."""
    words = set()
    for s in (os.path.splitext(os.path.basename(program or ""))[0], os.path.basename(folder.rstrip("/\\")),
              os.path.basename(os.path.dirname(folder.rstrip("/\\")))):
        s = s.strip().lower()
        if len(s) >= 4 and s not in ("program files", "program files (x86)", "bin", "usr", "opt", "local", "programs",
                                     "windows", "system32", "applications"):
            words.add(s)
            words.add(re.sub(r"[\s_\-.]+", "", s))
    return {w for w in words if len(w) >= 4}


def data_roots():
    if plat.IS_WIN:
        env = os.environ
        return [p for p in (env.get("APPDATA"), env.get("LOCALAPPDATA"), env.get("PROGRAMDATA"),
                            os.path.join(os.path.expanduser("~"), "Documents")) if p and os.path.isdir(p)]
    h = os.path.expanduser("~")
    return [p for p in (os.path.join(h, ".config"), os.path.join(h, ".local", "share"), h) if os.path.isdir(p)]


def find_files(program, folder, should_stop=lambda: False):
    """Settings files of the program: the install folder (depth <= 3) and data folders whose name matches it."""
    found, seen = [], set()
    words = names_of(program, folder)

    def add(p):
        rp = os.path.realpath(p)
        ext = os.path.splitext(p)[1].lower()
        if rp in seen or ext not in EDITABLE and ext not in READONLY:
            return
        try:
            if os.path.getsize(p) > MAX_BYTES or os.path.getsize(p) == 0:
                return
        except OSError:
            return
        seen.add(rp); found.append(p)

    def walk(root, depth, limit_depth):
        if depth > limit_depth or len(found) >= MAX_FILES or should_stop():
            return
        try:
            entries = list(os.scandir(root))
        except OSError:
            return
        for e in entries:
            if len(found) >= MAX_FILES:
                return
            try:
                if e.is_file(follow_symlinks=False):
                    add(e.path)
                elif e.is_dir(follow_symlinks=False) and e.name.lower() not in SKIP_DIRS:
                    walk(e.path, depth + 1, limit_depth)
            except OSError:
                continue
    if folder and os.path.isdir(folder) and not _too_broad(folder):
        walk(folder, 0, 3)
    for root in data_roots():
        try:
            subs = [e for e in os.scandir(root) if e.is_dir(follow_symlinks=False)]
        except OSError:
            continue
        for e in subs:
            n = e.name.lower().lstrip(".")
            if any(w in n or w in re.sub(r"[\s_\-.]+", "", n) for w in words):
                walk(e.path, 0, 3)
    return sorted(found, key=lambda p: (EDITABLE.get(os.path.splitext(p)[1].lower()) is None, len(p)))


def _too_broad(folder):
    """Never crawl a whole drive / Program Files / home folder because a shortcut pointed at it."""
    f = os.path.normcase(os.path.realpath(folder)).rstrip("\\/")
    broad = {os.path.normcase(os.path.realpath(p)).rstrip("\\/") for p in
             (os.path.expanduser("~"), os.environ.get("ProgramFiles", ""), os.environ.get("ProgramFiles(x86)", ""),
              os.environ.get("SystemRoot", ""), "/", "/usr", "/usr/bin", "/opt", "/bin", "/usr/local/bin") if p}
    return f in broad or len(f) <= 3


def running(program):
    """True when a process with this program's name is running (it could overwrite changes)."""
    stem = os.path.basename(program or "").lower()
    if not stem:
        return False
    try:
        import psutil
        return any((p.info["name"] or "").lower() == stem for p in psutil.process_iter(["name"]))
    except Exception:  # noqa: BLE001
        return False


# --------------------------------------------------------------------------- reading / writing
def kind_of(path):
    ext = os.path.splitext(path)[1].lower()
    return EDITABLE.get(ext) or ("xml" if ext in READONLY else None)


def _read(path):
    raw = open(path, "rb").read()
    if raw[:2] in (b"\xff\xfe", b"\xfe\xff"):
        encs = ("utf-16",)
    else:   # only a file that already has a BOM gets one back
        encs = ("utf-8-sig" if raw[:3] == b"\xef\xbb\xbf" else "utf-8", "cp1250", "latin-1")
    for enc in encs:
        try:
            return raw.decode(enc), enc
        except (UnicodeDecodeError, UnicodeError):
            continue
    return raw.decode("latin-1", "replace"), "latin-1"


def _flat(obj, prefix, out):
    if len(out) >= MAX_ENTRIES:
        return
    if isinstance(obj, dict):
        for k, v in obj.items():
            _flat(v, prefix + [k], out)
    elif isinstance(obj, list):
        for i, v in enumerate(obj):
            _flat(v, prefix + [i], out)
    else:
        out.append((tuple(prefix), obj))


def _label(path):
    s = ""
    for p in path:
        s += f"[{p}]" if isinstance(p, int) else (("." if s else "") + str(p))
    return s


_LINE = re.compile(r"^(\s*)([^\s#;/\[=:][^=:]*?)(\s*[=:]\s*)(.*?)(\s*)$")


def load(path):
    """-> (kind, entries, note). entries: [(id, label, value-as-text)]; id is what save() needs."""
    kind = kind_of(path)
    text, _enc = _read(path)
    if kind == "json":
        try:
            data = json.loads(text)
        except ValueError as e:
            return kind, [], f"Nem érvényes JSON ({e}) – nem módosítható itt."
        flat = []
        _flat(data, [], flat)
        note = f"Csak az első {MAX_ENTRIES} érték látszik." if len(flat) >= MAX_ENTRIES else ""
        return kind, [(p, _label(p), json.dumps(v, ensure_ascii=False) if v is None or isinstance(v, bool)
                       else str(v)) for p, v in flat], note
    if kind == "ini":
        out, sec = [], ""
        for i, line in enumerate(text.splitlines()):
            s = line.strip()
            if not s or s.startswith(("#", ";", "//")):
                continue
            if s.startswith("[") and s.endswith("]"):
                sec = s[1:-1]; continue
            m = _LINE.match(line)
            if m and len(out) < MAX_ENTRIES:
                out.append((i, (f"[{sec}] " if sec else "") + m.group(2).strip(), m.group(4)))
        return kind, out, ""
    return kind, [], "Ez a fájltípus csak olvasható itt – megnyithatod az alapértelmezett szerkesztőben."


def _convert(old, new):
    """Text typed by the user -> JSON value of the same type as the old one (raises ValueError)."""
    new = new.strip()
    if isinstance(old, bool):
        if new.lower() in ("true", "1", "yes", "igen", "on"):
            return True
        if new.lower() in ("false", "0", "no", "nem", "off"):
            return False
        raise ValueError("igaz/hamis érték kell (true / false)")
    try:
        if isinstance(old, int):
            return int(new)
        if isinstance(old, float):
            return float(new.replace(",", "."))
    except ValueError:
        raise ValueError(f"„{new}” nem szám") from None
    if old is None:
        try:
            return json.loads(new)
        except ValueError:
            return new
    return new


def backup_path(path):
    return path + ".kheta-bak"


def save(path, changes):
    """changes: {id: new text}. Backs the file up once, writes atomically. Raises ValueError (bad value) or OSError."""
    kind = kind_of(path)
    text, enc = _read(path)
    if kind == "json":
        data = json.loads(text)
        for p, newtxt in changes.items():
            cur = data
            for k in p[:-1]:
                cur = cur[k]
            cur[p[-1]] = _convert(cur[p[-1]], newtxt)
        m = re.search(r"\n([ \t]+)\S", text)
        indent = m.group(1) if m else None
        out = json.dumps(data, ensure_ascii=False, indent=indent) if indent is not None or "\n" in text.strip() \
            else json.dumps(data, ensure_ascii=False, separators=(",", ":") if ", " not in text[:300] else None)
        if text.endswith("\n"):
            out += "\n"
    elif kind == "ini":
        lines = text.splitlines(keepends=True)
        for i, newtxt in changes.items():
            body = lines[i].rstrip("\r\n")
            ending = lines[i][len(body):]
            m = _LINE.match(body)
            if not m:
                raise ValueError(f"A(z) {i + 1}. sor már nem olvasható – olvasd be újra a fájlt.")
            if "\n" in newtxt:
                raise ValueError("Az érték nem lehet több soros.")
            lines[i] = f"{m.group(1)}{m.group(2)}{m.group(3)}{newtxt}{ending}"
        out = "".join(lines)
    else:
        raise ValueError("Ez a fájltípus nem módosítható itt.")
    if not os.path.exists(backup_path(path)):
        shutil.copy2(path, backup_path(path))
    tmp = path + ".kheta-tmp"
    with open(tmp, "w", encoding=enc, newline="") as f:
        f.write(out)
    os.replace(tmp, path)


def restore(path):
    if not os.path.exists(backup_path(path)):
        raise OSError("Nincs mentés ehhez a fájlhoz.")
    shutil.copy2(backup_path(path), path)
