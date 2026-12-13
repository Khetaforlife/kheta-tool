"""Small HTTPS helpers (download with SHA-256 check) shared by the updater and the add-on installers."""
import hashlib
import json
import os
import urllib.request

UA = {"User-Agent": "Kheta-Tool"}


class DownloadError(RuntimeError):
    pass


def get_json(url, timeout=15):
    req = urllib.request.Request(url, headers={**UA, "Accept": "application/vnd.github+json"})
    with urllib.request.urlopen(req, timeout=timeout) as r:
        return json.loads(r.read().decode("utf-8"))


def fetch(url, dest, sha256=None, progress=None, timeout=30):
    """Downloads url to dest. With sha256 the file is checked and deleted if it does not match."""
    req = urllib.request.Request(url, headers=UA)
    h = hashlib.sha256()
    part = dest + ".part"
    with urllib.request.urlopen(req, timeout=timeout) as r, open(part, "wb") as f:
        total = int(r.headers.get("Content-Length") or 0); done = 0
        while True:
            chunk = r.read(65536)
            if not chunk:
                break
            f.write(chunk); h.update(chunk); done += len(chunk)
            if progress and total:
                progress(done / total)
    if sha256 and h.hexdigest().lower() != sha256.lower():
        os.remove(part)
        raise DownloadError("A letöltött fájl ellenőrzőkódja nem egyezik, ezért töröltem.")
    os.replace(part, dest)
    return dest
