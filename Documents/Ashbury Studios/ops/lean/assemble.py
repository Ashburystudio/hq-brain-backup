#!/usr/bin/env python3
"""Build a short from cut.json. Usage: py ops/lean/assemble.py films/<film>/cut.json
Paths in cut.json are relative to its folder. Never overwrites an existing output.
A clip can be a still (.png/.jpg/.webp): it holds for out-in seconds (the timed rough).
Output is H.264 CRF 18 capped at 16 Mbps, so a 30 s short stays under about 60 MB."""
import json, subprocess, sys

STILLS = (".png", ".jpg", ".jpeg", ".webp")
from pathlib import Path

def main(cfg_path):
    cfg_path = Path(cfg_path).resolve()
    base = cfg_path.parent
    c = json.loads(cfg_path.read_text(encoding="utf-8-sig"))
    fps = c.get("fps", 24)
    w, h = c.get("size", [1080, 1920])
    out = base / c["out"]
    if out.exists():
        sys.exit(f"STOP: {out} exists. Give the new version a new name.")
    clips, sounds = c["clips"], c.get("audio", [])
    cmd, parts, total = ["ffmpeg", "-hide_banner", "-loglevel", "error", "-n"], [], 0.0
    for item in clips + sounds:
        f = base / item["file"]
        if not f.is_file():
            sys.exit(f"STOP: missing file {f}")
        if item in clips and f.suffix.lower() in STILLS:
            cmd += ["-loop", "1", "-framerate", str(fps), "-t", str(float(item["out"]) - float(item.get("in", 0)) + 1)]
        cmd += ["-i", str(f)]
    for i, k in enumerate(clips):
        a, b = float(k.get("in", 0)), float(k["out"])
        if k["file"].lower().endswith(STILLS):
            a, b = 0.0, b - a  # a still has no timeline of its own
        have = (b + 1) if k["file"].lower().endswith(STILLS) else float(subprocess.run(["ffprobe", "-v", "error", "-select_streams", "v:0", "-show_entries", "stream=duration",
                     "-of", "csv=p=0", str(base / k["file"])], capture_output=True, text=True).stdout.strip().rstrip(",") or 0)
        if not 0 <= a < b <= have + 0.05:
            sys.exit(f"STOP: {k['file']} is {have:.2f} s long; in={a} out={b} does not fit.")
        n = round((b - a) * fps)
        total += n / fps
        extra = f",{k['filter']}" if k.get("filter") else ""
        parts.append(f"[{i}:v]trim=start={a},setpts=PTS-STARTPTS,fps={fps},tpad=stop_mode=clone:stop_duration=1,"
                     f"trim=end_frame={n},scale={w}:{h}:force_original_aspect_ratio=increase,crop={w}:{h},setsar=1{extra}[v{i}]")
    chain = "".join(f"[v{i}]" for i in range(len(clips))) + f"concat=n={len(clips)}:v=1:a=0"
    if c.get("grade"):
        chain += "," + c["grade"]
    if c.get("grain"):
        chain += f",noise=c0s={int(c['grain'])}:c0f=t"
    if c.get("fade_out"):
        d = float(c["fade_out"])
        chain += f",fade=t=out:st={total - d:.4f}:d={d}"
    parts.append(chain + ",format=yuv420p[v]")
    if sounds:
        for j, s in enumerate(sounds):
            ms = round(float(s.get("at", 0)) * 1000)
            parts.append(f"[{len(clips) + j}:a]aresample=48000,aformat=channel_layouts=stereo,"
                         f"volume={float(s.get('gain_db', 0))}dB,adelay={ms}:all=1[a{j}]")
        mix = "".join(f"[a{j}]" for j in range(len(sounds)))
        fade = float(c.get("fade_out", 0))
        tail = f"afade=t=out:st={total - fade:.4f}:d={fade}," if fade else ""
        parts.append(f"{mix}amix=inputs={len(sounds)}:duration=longest:normalize=0,apad,atrim=0:{total:.4f},"
                     f"loudnorm=I=-14:TP=-1.5:LRA=11,aresample=48000,aformat=sample_fmts=fltp:channel_layouts=stereo,{tail}atrim=0:{total:.4f}[a]")
    out.parent.mkdir(parents=True, exist_ok=True)
    cmd += ["-filter_complex", ";".join(parts), "-map", "[v]"]
    cmd += ["-map", "[a]", "-c:a", "aac", "-b:a", "192k"] if sounds else ["-an"]
    cmd += ["-c:v", "libx264", "-profile:v", "high", "-crf", "18", "-maxrate", "16M", "-bufsize", "32M", "-r", str(fps), "-movflags", "+faststart", str(out)]
    if subprocess.run(cmd).returncode:
        sys.exit("STOP: FFmpeg failed (message above).")
    frames, cuts = 0, []
    for k in clips:
        if frames:
            cuts.append(frames)
        frames += round((float(k["out"]) - float(k.get("in", 0))) * fps)
    print(f"OK {out}  {frames} frames  {total:.2f} s  cuts at {','.join(map(str, cuts)) or 'none'}  audio: {'yes' if sounds else 'NO'}")

if __name__ == "__main__":
    if len(sys.argv) != 2:
        sys.exit(__doc__)
    main(sys.argv[1])
