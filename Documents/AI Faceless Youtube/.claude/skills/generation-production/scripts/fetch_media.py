#!/usr/bin/env python3
"""Download a Higgsfield result URL to a file and check that it is real media.

Works the same on Windows, macOS and Linux (standard library only; Pillow optional).

Usage:
    python fetch_media.py <url> <output-path>
    python fetch_media.py --list pairs.txt      # one "<url> <output-path>" per line

Exit code 0 = every file saved and verified. Anything else = at least one failed:
the bad file is deleted (never left as a placeholder) and the reason is printed.
"""
import os
import sys
import time
import urllib.request

MIN_BYTES = 1024  # a real keyframe or clip is far bigger than this


def kind_of(head: bytes) -> str:
    if head.startswith(b"\x89PNG\r\n\x1a\n"):
        return "png"
    if head.startswith(b"\xff\xd8\xff"):
        return "jpg"
    if head[:4] == b"RIFF" and head[8:12] == b"WEBP":
        return "webp"
    if head[4:8] == b"ftyp":
        return "mp4"
    if head[:4] == b"\x1a\x45\xdf\xa3":
        return "webm"
    if head[:3] == b"ID3" or head[:2] in (b"\xff\xfb", b"\xff\xf3", b"\xff\xf2"):
        return "mp3"
    if head[:4] == b"RIFF" and head[8:12] == b"WAVE":
        return "wav"
    return "unknown"


SAME = {"jpeg": "jpg", "jpg": "jpg", "png": "png", "webp": "webp", "mp4": "mp4",
        "mov": "mp4", "webm": "webm", "mp3": "mp3", "wav": "wav"}


def fetch(url: str, out: str, tries: int = 3) -> bool:
    os.makedirs(os.path.dirname(os.path.abspath(out)), exist_ok=True)
    tmp = out + ".part"
    last = ""
    for attempt in range(1, tries + 1):
        try:
            req = urllib.request.Request(url, headers={"User-Agent": "fetch_media/1.0"})
            with urllib.request.urlopen(req, timeout=120) as r, open(tmp, "wb") as f:
                while True:
                    chunk = r.read(1 << 16)
                    if not chunk:
                        break
                    f.write(chunk)
            break
        except Exception as e:  # network, HTTP error, timeout
            last = f"{type(e).__name__}: {e}"
            time.sleep(2 * attempt)
    else:
        _drop(tmp)
        print(f"FAIL  {out}  download failed after {tries} tries ({last})")
        return False

    size = os.path.getsize(tmp)
    with open(tmp, "rb") as f:
        got = kind_of(f.read(16))
    if size < MIN_BYTES or got == "unknown":
        _drop(tmp)
        print(f"FAIL  {out}  not a media file ({size} bytes, type {got}); URL may be expired or wrong")
        return False

    want = SAME.get(os.path.splitext(out)[1].lower().lstrip("."), "")
    if want and want != got and want in ("png", "jpg", "webp") and got in ("png", "jpg", "webp"):
        try:  # convert image format to match the required file name
            from PIL import Image
            with Image.open(tmp) as im:
                if want == "jpg":
                    im = im.convert("RGB")
                im.save(out)
            _drop(tmp)
            print(f"OK    {out}  ({got} converted to {want})")
            return True
        except ImportError:
            alt = os.path.splitext(out)[0] + "." + got
            os.replace(tmp, alt)
            print(f"OK    {alt}  (server sent {got}; install Pillow to save as .{want})")
            return True
    os.replace(tmp, out)
    print(f"OK    {out}  ({size // 1024} KB, {got})")
    return True


def _drop(path: str) -> None:
    try:
        os.remove(path)
    except OSError:
        pass


def main(argv):
    if len(argv) == 3 and argv[1] == "--list":
        pairs = []
        with open(argv[2], encoding="utf-8") as f:
            for line in f:
                line = line.strip()
                if line and not line.startswith("#"):
                    url, _, out = line.partition(" ")
                    pairs.append((url, out.strip()))
    elif len(argv) == 3:
        pairs = [(argv[1], argv[2])]
    else:
        print(__doc__)
        return 2
    ok = all([fetch(u, o) for u, o in pairs])
    return 0 if ok else 1


if __name__ == "__main__":
    sys.exit(main(sys.argv))
