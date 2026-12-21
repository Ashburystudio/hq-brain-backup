#!/usr/bin/env python3
"""Reusable labeled contact-sheet, cropped video-strip, and thumbnail preview generator."""

from __future__ import annotations

import argparse
import json
import os
import shutil
import subprocess
import tempfile
from pathlib import Path

from PIL import Image, ImageDraw, ImageFont

FONT_CANDIDATES = [
    r"C:\Windows\Fonts\georgiab.ttf",
    r"C:\Windows\Fonts\arial.ttf",
    r"C:\Windows\Fonts\consola.ttf",
]


def _find_ffmpeg() -> str:
    env = os.environ.get("FFMPEG_BIN")
    if env and Path(env).is_file():
        return env
    found = shutil.which("ffmpeg")
    if found:
        return found
    winget = Path(r"C:\Program Files\WinGet\Packages\Gyan.FFmpeg_Microsoft.Winget.Source_8wekyb3d8bbwe\ffmpeg-9.1-full_build\bin\ffmpeg.EXE")
    if winget.is_file():
        return str(winget)
    raise RuntimeError("FFmpeg binary not found.")


def _font(size: int) -> ImageFont.ImageFont | ImageFont.FreeTypeFont:
    for c in FONT_CANDIDATES:
        if Path(c).is_file():
            return ImageFont.truetype(c, size)
    return ImageFont.load_default()


def _label(draw: ImageDraw.ImageDraw, x: int, y: int, text: str, fnt: ImageFont.ImageFont | ImageFont.FreeTypeFont) -> None:
    box = draw.textbbox((x + 6, y + 4), text, font=fnt)
    draw.rectangle([x + 2, y + 2, box[2] + 8, box[3] + 6], fill=(0, 0, 0))
    draw.text((x + 6, y + 4), text, fill=(255, 230, 80), font=fnt)


def cmd_stills(args: argparse.Namespace) -> None:
    paths = [Path(p).resolve() for p in args.inputs]
    fnt = _font(max(14, int(args.tile_width * 0.024)))
    cols = max(1, args.cols)
    rows = (len(paths) + cols - 1) // cols
    im0 = Image.open(paths[0])
    tw = args.tile_width
    th = int(round(tw * im0.height / im0.width))
    sheet = Image.new("RGB", (cols * tw, rows * th), (16, 16, 18))
    d = ImageDraw.Draw(sheet)
    for idx, p in enumerate(paths):
        r, c = divmod(idx, cols)
        im = Image.open(p).convert("RGB").resize((tw, th), Image.LANCZOS)
        sheet.paste(im, (c * tw, r * th))
        _label(d, c * tw, r * th, f"{idx + 1:02d}. {p.stem}", fnt)
    out = Path(args.out).resolve()
    out.parent.mkdir(parents=True, exist_ok=True)
    sheet.save(out)
    print(json.dumps({"status": "ok", "command": "stills", "out": str(out), "count": len(paths)}))


def cmd_video_strip(args: argparse.Namespace) -> None:
    ffmpeg = _find_ffmpeg()
    vid = Path(args.video).resolve()
    times = [float(t.strip()) for t in args.times.split(",") if t.strip()]
    crop = tuple(float(v.strip()) for v in args.crop.split(",")) if args.crop else None
    fnt = _font(max(14, int(args.tile_width * 0.032)))
    cols = max(1, min(args.cols, len(times)))
    rows = (len(times) + cols - 1) // cols

    frames: list[tuple[float, Image.Image]] = []
    with tempfile.TemporaryDirectory() as td:
        for i, t in enumerate(times):
            png = Path(td) / f"f_{i:02d}.png"
            subprocess.run([ffmpeg, "-y", "-v", "error", "-ss", f"{t:.3f}", "-i", str(vid), "-frames:v", "1", str(png)], check=True)
            im = Image.open(png).convert("RGB")
            if crop:
                W, H = im.size
                im = im.crop((int(crop[0] * W), int(crop[1] * H), int(crop[2] * W), int(crop[3] * H)))
            frames.append((t, im))

    im0 = frames[0][1]
    tw = args.tile_width
    th = int(round(tw * im0.height / im0.width))
    sheet = Image.new("RGB", (cols * tw, rows * th), (16, 16, 18))
    d = ImageDraw.Draw(sheet)
    for idx, (t, im) in enumerate(frames):
        r, c = divmod(idx, cols)
        sheet.paste(im.resize((tw, th), Image.LANCZOS), (c * tw, r * th))
        _label(d, c * tw, r * th, f"{vid.stem} t={t:.2f}s", fnt)

    out = Path(args.out).resolve()
    out.parent.mkdir(parents=True, exist_ok=True)
    sheet.save(out)
    print(json.dumps({"status": "ok", "command": "video-strip", "out": str(out), "count": len(frames)}))


def cmd_thumb_preview(args: argparse.Namespace) -> None:
    paths = [Path(p).resolve() for p in args.inputs]
    n = len(paths)
    lw, lh = 960, 540
    sw, sh = 320, 180
    pad = 16
    sheet = Image.new("RGB", (n * lw + (n + 1) * pad, lh + sh + 110), (16, 16, 20))
    d = ImageDraw.Draw(sheet)
    fnt = _font(20)
    for i, p in enumerate(paths):
        im = Image.open(p).convert("RGB")
        x0 = pad + i * (lw + pad)
        d.text((x0 + 4, 12), f"Option {i + 1}: {p.name}", fill=(255, 225, 130), font=fnt)
        sheet.paste(im.resize((lw, lh), Image.LANCZOS), (x0, 44))
        sx = x0 + (lw - sw) // 2
        d.text((sx, 600), "Mobile Feed Preview (320x180):", fill=(195, 205, 220), font=_font(14))
        sheet.paste(im.resize((sw, sh), Image.LANCZOS), (sx, 622))
    out = Path(args.out).resolve()
    out.parent.mkdir(parents=True, exist_ok=True)
    sheet.save(out)
    print(json.dumps({"status": "ok", "command": "thumb-preview", "out": str(out), "count": n}))


def main() -> None:
    parser = argparse.ArgumentParser(description="Build standardized labeled review sheets.")
    sub = parser.add_subparsers(dest="cmd", required=True)

    p1 = sub.add_parser("stills", help="Labeled contact sheet of still PNGs.")
    p1.add_argument("--inputs", nargs="+", required=True)
    p1.add_argument("--out", required=True)
    p1.add_argument("--cols", type=int, default=2)
    p1.add_argument("--tile-width", type=int, default=960)
    p1.set_defaults(func=cmd_stills)

    p2 = sub.add_parser("video-strip", help="Timestamped (optionally cropped) video strip.")
    p2.add_argument("--video", required=True)
    p2.add_argument("--times", required=True, help="Comma-separated timestamps in seconds.")
    p2.add_argument("--out", required=True)
    p2.add_argument("--cols", type=int, default=4)
    p2.add_argument("--tile-width", type=int, default=480)
    p2.add_argument("--crop", default=None, help="Optional normalized u0,v0,u1,v1 crop.")
    p2.set_defaults(func=cmd_video_strip)

    p3 = sub.add_parser("thumb-preview", help="Large + mobile feed thumbnail comparison.")
    p3.add_argument("--inputs", nargs="+", required=True)
    p3.add_argument("--out", required=True)
    p3.set_defaults(func=cmd_thumb_preview)

    args = parser.parse_args()
    args.func(args)


if __name__ == "__main__":
    main()
