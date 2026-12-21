#!/usr/bin/env python3
"""Turn one viral video into what a bot can read: hook frames, scene-change frames, two contact sheets, pacing facts, and a transcript.

Usage (from the Viral Lab folder):
  python ops/viral_extract.py drop/<video> [--slug name]
  python ops/viral_extract.py --self-test

Writes breakdowns/<slug>/: hook/ (a frame every 0.5 s for the first 5 s), scenes/ (one frame per cut, at most 36),
hook-sheet.jpg and scenes-sheet.jpg (via ops/contact_sheet.py), facts.md (with first-5s cut density), and
transcript.txt if faster-whisper is installed (`py -m pip install faster-whisper`). Then moves the video and its
optional note (<name>.txt) to done/. Needs ffmpeg, ffprobe, and Pillow on PATH. Never deletes anything. Exit 0 = ok.
"""
import argparse
import json
import re
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SCENE = 0.3  # ffmpeg scene-change threshold: higher misses soft cuts, lower counts camera moves as cuts


def probe(v):
    r = subprocess.run(
        ["ffprobe", "-v", "error", "-show_entries", "format=duration:stream=codec_type,width,height", "-of", "json", str(v)],
        capture_output=True, text=True
    )
    d = json.loads(r.stdout or "{}")
    vs = [s for s in d.get("streams", []) if s.get("codec_type") == "video"]
    return (
        float(d.get("format", {}).get("duration", 0) or 0),
        vs[0] if vs else {},
        any(s.get("codec_type") == "audio" for s in d.get("streams", []))
    )


def ff(*args):
    return subprocess.run(["ffmpeg", "-v", "info", "-y", *args], capture_output=True, text=True)


def extract(video, out):
    dur, vs, has_audio = probe(video)
    if dur <= 0:
        raise SystemExit("FAIL: could not read the video (is ffmpeg/ffprobe installed?)")
    (out / "hook").mkdir(parents=True, exist_ok=True)
    (out / "scenes").mkdir(exist_ok=True)
    rh = ff("-i", str(video), "-t", "5", "-vf", "fps=2,scale=720:-2", str(out / "hook" / "h%02d.jpg"))
    if rh.returncode != 0:
        raise SystemExit(f"FAIL: ffmpeg hook extraction failed: {rh.stderr}")
    r = ff(
        "-i", str(video), "-vf", f"select='gt(scene,{SCENE})',showinfo,scale=720:-2",
        "-fps_mode", "vfr", "-frames:v", "36", str(out / "scenes" / "s%02d.jpg")
    )
    if r.returncode != 0:
        raise SystemExit(f"FAIL: ffmpeg scene extraction failed: {r.stderr}")
    cuts = [float(t) for t in re.findall(r"pts_time:([\d.]+)", r.stderr)]
    for i, t in enumerate(cuts, 1):
        f = out / "scenes" / f"s{i:02d}.jpg"
        if f.exists():
            f.rename(out / "scenes" / f"s{i:02d}_t{t:06.2f}s.jpg")
    for name in ("hook", "scenes"):
        if any((out / name).iterdir()):
            res = subprocess.run(
                [sys.executable, str(ROOT / "ops" / "contact_sheet.py"), str(out / name), "--out", str(out / f"{name}-sheet.jpg")],
                capture_output=True, text=True
            )
            if res.returncode != 0:
                raise SystemExit(f"FAIL: contact_sheet.py failed on {name}: {res.stderr or res.stdout}")
    w, h = vs.get("width", 0), vs.get("height", 0)
    shots = len(cuts) + 1
    first5_cuts = sum(1 for t in cuts if t <= 5.0)
    first5_window = min(dur, 5.0)
    transcript = "not made: install faster-whisper (`py -m pip install faster-whisper`) to get one"
    try:
        from faster_whisper import WhisperModel
        if has_audio:
            segs, _ = WhisperModel("small", compute_type="int8").transcribe(str(video))
            lines = [f"[{s.start:05.1f}] {s.text.strip()}" for s in segs]
            (out / "transcript.txt").write_text("\n".join(lines) + "\n", encoding="utf-8")
            transcript = f"transcript.txt ({len(lines)} lines)"
        else:
            transcript = "no audio track"
    except ImportError:
        pass
    note = video.with_suffix(".txt")
    (out / "facts.md").write_text(
        f"# Facts: {video.name}\n"
        f"- Length: {dur:.1f} s · frame {w}x{h} ({'vertical' if h > w else 'horizontal' if w > h else 'square'})\n"
        f"- Cuts detected: {len(cuts)} · shots: {shots} · average shot {dur / shots:.1f} s · cuts/sec {len(cuts) / dur:.2f}"
        f" (scene threshold {SCENE}; fast camera moves can count as cuts, soft dissolves can be missed)\n"
        f"- First {first5_window:.1f} s cut density: {first5_cuts} cuts ({first5_cuts / first5_window:.2f} cuts/sec)\n"
        f"- Cut times (s): {', '.join(f'{t:.1f}' for t in cuts) or 'none'}\n"
        f"- Audio: {'yes' if has_audio else 'none'} · transcript: {transcript}\n"
        f"- Robert's note: {note.read_text(encoding='utf-8', errors='replace').strip() if note.exists() else 'none'}\n"
        f"- Read: hook-sheet.jpg (first 5 s, every 0.5 s), then scenes-sheet.jpg. Stills only: motion and sound are judged from these facts, the transcript and the note.\n",
        encoding="utf-8"
    )
    return len(cuts)


def move_done(video):
    done = ROOT / "done"
    done.mkdir(parents=True, exist_ok=True)
    for f in (video, video.with_suffix(".txt")):
        if f.exists():
            dst = done / f.name
            if dst.exists():
                n = 2
                while (done / f"{f.stem}-{n}{f.suffix}").exists():
                    n += 1
                dst = done / f"{f.stem}-{n}{f.suffix}"
            shutil.move(str(f), dst)


def self_test():
    with tempfile.TemporaryDirectory() as tmp:
        v = Path(tmp) / "t.mp4"
        r = ff(
            "-f", "lavfi", "-i", "color=red:s=360x640:d=3",
            "-f", "lavfi", "-i", "color=blue:s=360x640:d=3",
            "-f", "lavfi", "-i", "color=green:s=360x640:d=2",
            "-f", "lavfi", "-i", "sine=d=8",
            "-filter_complex", "[0][1][2]concat=n=3:v=1:a=0[v]",
            "-map", "[v]", "-map", "3", "-shortest", str(v)
        )
        if r.returncode != 0 or not v.exists():
            raise SystemExit(f"FAIL: ffmpeg could not create self-test video: {r.stderr}")
        out = Path(tmp) / "b"
        n = extract(v, out)
        assert n == 2, f"expected 2 cuts, got {n}"
        assert len(list((out / "hook").glob("*.jpg"))) >= 9, "hook frames missing"
        assert (out / "hook-sheet.jpg").is_file(), "hook-sheet.jpg missing"
        assert (out / "scenes-sheet.jpg").is_file(), "scenes-sheet.jpg missing"
        facts = (out / "facts.md").read_text(encoding="utf-8")
        assert "vertical" in facts and "Audio: yes" in facts and "First 5.0 s cut density: 1 cuts" in facts, "facts.md missing expected metrics"
        print("viral_extract self-test: OK (2 cuts, hook + scene sheets, pacing facts)")


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("video", nargs="?", help="Path to dropped video (e.g. drop/clip.mp4)")
    ap.add_argument("--slug", default="", help="Output folder name under breakdowns/")
    ap.add_argument("--self-test", action="store_true", help="Run synthetic video extraction test")
    a = ap.parse_args()
    if a.self_test:
        self_test()
        return
    if not a.video:
        ap.error("pass a video path or --self-test")
    v = Path(a.video)
    if not v.is_absolute():
        v = ROOT / v
    if not v.is_file():
        raise SystemExit(f"FAIL: not found: {v}")
    slug = re.sub(r"[^a-z0-9-]+", "-", (a.slug or v.stem).lower()).strip("-") or "video"
    out = ROOT / "breakdowns" / slug
    n = extract(v, out)
    move_done(v)
    print(f"viral_extract: {n} cuts -> breakdowns/{slug}/ (video moved to done/)")


if __name__ == "__main__":
    main()
