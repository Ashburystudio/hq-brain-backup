#!/usr/bin/env python3
"""Labelled contact sheets from images (keyframes for G3, thumbnails for G1).

Usage: contact_sheet.py OUT_PREFIX IMG [IMG ...] [--cols 6] [--rows 5] [--width 480]
Writes OUT_PREFIX-01.png, -02.png ... in input order, each tile labelled with its file stem.
Needs Pillow (pip install pillow).
"""
import argparse, math, os, sys

try:
    from PIL import Image, ImageDraw, ImageFont
except ImportError:
    sys.exit("error: needs Pillow — pip install pillow")


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("out_prefix")
    ap.add_argument("images", nargs="+")
    ap.add_argument("--cols", type=int, default=6)
    ap.add_argument("--rows", type=int, default=5)
    ap.add_argument("--width", type=int, default=480)
    a = ap.parse_args()
    imgs = sorted(a.images) if all(os.path.basename(p)[0] in "S" for p in a.images) else a.images
    per = a.cols * a.rows
    tw = a.width
    th = round(tw * 9 / 16)
    lab = 26
    try:
        font = ImageFont.load_default(size=18)
    except TypeError:
        font = ImageFont.load_default()
    pages = math.ceil(len(imgs) / per)
    for pg in range(pages):
        chunk = imgs[pg * per:(pg + 1) * per]
        rows = math.ceil(len(chunk) / a.cols)
        sheet = Image.new("RGB", (a.cols * (tw + 8) + 8, rows * (th + lab + 8) + 8), (34, 34, 34))
        d = ImageDraw.Draw(sheet)
        for i, p in enumerate(chunk):
            x = 8 + (i % a.cols) * (tw + 8)
            y = 8 + (i // a.cols) * (th + lab + 8)
            try:
                im = Image.open(p).convert("RGB")
                im.thumbnail((tw, th))
                sheet.paste(im, (x + (tw - im.width) // 2, y + (th - im.height) // 2))
            except Exception as e:  # unreadable file: show the gap, don't stop the sheet
                d.rectangle([x, y, x + tw, y + th], outline=(200, 60, 60), width=3)
                d.text((x + 8, y + 8), f"unreadable: {e.__class__.__name__}", fill=(200, 60, 60), font=font)
            d.text((x + 4, y + th + 4), os.path.splitext(os.path.basename(p))[0], fill=(235, 235, 235), font=font)
        out = f"{a.out_prefix}-{pg + 1:02d}.png"
        sheet.save(out)
        print(f"wrote {out} ({len(chunk)} images)")


if __name__ == "__main__":
    main()
