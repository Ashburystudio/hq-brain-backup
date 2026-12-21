#!/usr/bin/env python3
"""Review sheets for a finished cut: every 12th frame per shot, and both frames at every cut.
Usage: py ops/lean/check_cut.py <video> --cuts 120,240 [--step 6]   (frame numbers assemble.py prints)
Sheets are JPGs; frames go to a temp folder that is removed, so nothing piles up on disk.
Writes <video>-shot1.jpg ... and <video>-cuts.jpg next to the video. Reads the video only."""
import argparse, subprocess, sys, tempfile
from pathlib import Path
from PIL import Image, ImageDraw

W, H, COLS, PAGE = 360, 640, 4, 12  # 12 tiles a page stay legible after a model downsizes the image

def grab(video, wanted, folder):
    expr = "+".join(f"eq(n,{n})" for n in wanted)
    vf = f"select='{expr}',setpts=N/(FRAME_RATE*TB),scale={W}:{H}:force_original_aspect_ratio=decrease,pad={W}:{H}:(ow-iw)/2:(oh-ih)/2"
    r = subprocess.run(["ffmpeg", "-hide_banner", "-loglevel", "error", "-i", str(video), "-vf", vf,
                        str(Path(folder) / "%05d.png")])  # setpts packs the picks back to back so no frame is duplicated or dropped
    files = sorted(Path(folder).glob("*.png"))
    if r.returncode or len(files) != len(wanted):
        sys.exit("STOP: could not read the frames. Check the cut numbers and FFmpeg.")
    return {n: Image.open(f).convert("RGB") for n, f in zip(wanted, files)}

def sheet(items, cols, out):
    rows = (len(items) + cols - 1) // cols
    s = Image.new("RGB", (cols * (W + 8), rows * (H + 8)), (255, 0, 0))
    for i, (img, label) in enumerate(items):
        t = img.copy()
        d = ImageDraw.Draw(t)
        d.rectangle([0, 0, 110, 18], fill=(0, 0, 0))
        d.text((5, 4), label, fill=(255, 255, 255))
        s.paste(t, (i % cols * (W + 8), i // cols * (H + 8)))
    s.save(out, quality=90)
    print("sheet", out)

def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("video")
    p.add_argument("--cuts", default="")
    p.add_argument("--step", type=int, default=12, help="every Nth frame on the shot sheets; 6 for a final check")
    a = p.parse_args()
    video = Path(a.video).resolve()
    def probe(*q):
        return subprocess.run(["ffprobe", "-v", "error", *q, "-of", "csv=p=0", str(video)], capture_output=True, text=True).stdout.strip()
    packets = probe("-select_streams", "v:0", "-count_packets", "-show_entries", "stream=nb_read_packets")
    total = int(packets.rstrip(",") or 0)
    if not total:
        sys.exit("STOP: no video frames found.")
    cuts = [int(x) for x in a.cuts.split(",") if x.strip()]
    if cuts != sorted(set(cuts)) or any(not 0 < c < total for c in cuts):
        sys.exit(f"STOP: cuts must rise and sit between 1 and {total - 1}.")
    edges = [0, *cuts, total]
    shots = [sorted({*range(s, e, max(1, a.step)), e - 1}) for s, e in zip(edges, edges[1:])]
    pairs = [n for c in cuts for n in (c - 1, c)]
    with tempfile.TemporaryDirectory() as tmp:
        frames = grab(video, sorted({n for shot in shots for n in shot} | set(pairs)), tmp)
        stem = str(video.with_suffix(""))
        for i, shot in enumerate(shots, 1):
            pages = [shot[k:k + PAGE] for k in range(0, len(shot), PAGE)]
            for j, page in enumerate(pages, 1):
                sheet([(frames[n], f"shot {i}  f{n}") for n in page], COLS, f"{stem}-shot{i}-p{j}.jpg")
        if pairs:
            sheet([(frames[n], f"f{n}") for n in pairs], 4, f"{stem}-cuts.jpg")
    audio = probe("-select_streams", "a", "-show_entries", "stream=codec_name")
    print(f"frames {total}  audio: {audio or 'NONE - do not deliver'}")

if __name__ == "__main__":
    main()
