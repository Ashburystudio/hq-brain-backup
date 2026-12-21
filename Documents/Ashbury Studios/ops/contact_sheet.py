#!/usr/bin/env python3
"""Make one small contact sheet from many takes, so a bot reviews them in ONE image instead of many.

Usage (from the Ashbury Studios folder):
  python ops/contact_sheet.py <folder or files...> [--out sheet.jpg] [--cols 4] [--width 1600]

Images are scaled down; for videos it grabs the middle frame (needs ffmpeg on PATH). Each tile is numbered,
and a legend (number -> file) is printed and saved next to the sheet as <sheet>.txt.
Why: every full-size image a vision model reads costs tokens; one 1600-px sheet of 12 takes costs about as
much as one or two full frames. Review the sheet first, then open only the 1–2 takes worth a closer look.
Needs Pillow (installed in the Bots account). Writes only the sheet and its legend. Exit 0 = ok.
"""
import argparse
import subprocess
import sys
import tempfile
from pathlib import Path

IMG = {".png", ".jpg", ".jpeg", ".webp"}
VID = {".mp4", ".mov", ".m4v", ".webm"}


def middle_frame(video, tmp):
    try:
        dur = float(subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of",
                                    "default=nw=1:nk=1", str(video)], capture_output=True, text=True).stdout or 0)
    except ValueError:
        dur = 0
    out = Path(tmp) / (video.stem + "-mid.jpg")
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-ss", f"{dur / 2:.2f}", "-i", str(video), "-frames:v", "1",
                    str(out)], capture_output=True)
    return out if out.is_file() else None


def main():
    try:
        from PIL import Image, ImageDraw
    except ImportError:
        sys.exit("ERROR Pillow is not installed: py -m pip install --user pillow")
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("inputs", nargs="+")
    ap.add_argument("--out", default="")
    ap.add_argument("--cols", type=int, default=4)
    ap.add_argument("--width", type=int, default=1600)
    a = ap.parse_args()

    files = []
    for i in a.inputs:
        p = Path(i)
        if p.is_dir():
            files += sorted(f for f in p.iterdir() if f.suffix.lower() in IMG | VID and not f.stem.startswith("contact-sheet"))
        elif p.suffix.lower() in IMG | VID and p.is_file():
            files.append(p)
    if not files:
        sys.exit("ERROR no images or videos found")
    out = Path(a.out) if a.out else (Path(a.inputs[0]) if Path(a.inputs[0]).is_dir() else Path(a.inputs[0]).parent) / "contact-sheet.jpg"

    cols = max(1, min(a.cols, len(files)))
    tile_w = a.width // cols
    tiles, legend = [], []
    with tempfile.TemporaryDirectory() as tmp:
        for n, f in enumerate(files, 1):
            src = f if f.suffix.lower() in IMG else middle_frame(f, tmp)
            if not src:
                legend.append(f"{n:>2}  {f.name}  (could not read a frame)")
                continue
            im = Image.open(src).convert("RGB")
            im.thumbnail((tile_w, int(tile_w * 1.2)))  # cap tall verticals
            d = ImageDraw.Draw(im)
            d.rectangle([0, 0, 34, 22], fill=(0, 0, 0))
            d.text((6, 5), str(n), fill=(228, 230, 223))
            tiles.append(im)
            legend.append(f"{n:>2}  {f.name}")
    if not tiles:
        sys.exit("ERROR no frames could be read")
    rows = [tiles[i:i + cols] for i in range(0, len(tiles), cols)]
    heights = [max(t.height for t in r) for r in rows]
    sheet = Image.new("RGB", (tile_w * cols, sum(heights)), (0, 0, 0))
    y = 0
    for r, h in zip(rows, heights):
        for j, t in enumerate(r):
            sheet.paste(t, (j * tile_w, y))
        y += h
    sheet.save(out, quality=82)
    legend_txt = "\n".join(legend)
    out.with_suffix(".txt").write_text(legend_txt + "\n", encoding="utf-8")
    print(legend_txt)
    print(f"contact_sheet: {len(tiles)} tiles -> {out} ({sheet.width}x{sheet.height})")


if __name__ == "__main__":
    main()
