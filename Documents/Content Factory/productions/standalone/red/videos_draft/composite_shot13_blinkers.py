"""Composite exact left-turn amber blinkers onto Shot 13 clean base (Contest Rule 5.4).

Uses normalized (u, v) frame coordinates so the script works at 480p drafts and
scales identically to 1080p finals.

Geometry (elevated camera looking west):
- Hal (left blue car, facing east ->): LEFT side is the FAR side away from camera.
  * hal_front_left: far-side front fender corner + forward stop-line amber spill.
  * hal_rear_left:  subtle far-side upper-rear aura peeking past roof/trunk + asphalt spill.
  * Near/camera-facing RIGHT side receives zero flash.
- June (right cream wagon, facing west <-): LEFT side is the NEAR camera-facing side.
  * june_front_left: near front-left amber bulb beneath headlight + asphalt bounce.
  * june_rear_left:  near rear-left amber/red taillight cluster + asphalt bounce.

Timing:
- 0.00s - 1.85s: Out-of-sync relay rhythms (Hal ~0.78s period, June ~0.54s period).
- 1.85s - 4.04s: Both locked in exact simultaneous 90 BPM unison (0.6667s period).
"""

from __future__ import annotations

import argparse
import json
import math
import subprocess
from pathlib import Path
from typing import Tuple

import numpy as np

FFMPEG = (
    r"C:\Program Files\WinGet\Packages\Gyan.FFmpeg_Microsoft.Winget.Source_8wekyb3d8bbwe"
    r"\ffmpeg-9.1-full_build\bin\ffmpeg.EXE"
)
FFPROBE = (
    r"C:\Program Files\WinGet\Packages\Gyan.FFmpeg_Microsoft.Winget.Source_8wekyb3d8bbwe"
    r"\ffmpeg-9.1-full_build\bin\ffprobe.EXE"
)


def probe_video(path: Path) -> Tuple[int, int, float]:
    """Return (width, height, fps) for input video."""
    cmd = [
        FFPROBE,
        "-v",
        "error",
        "-select_streams",
        "v:0",
        "-show_entries",
        "stream=width,height,r_frame_rate",
        "-of",
        "json",
        str(path),
    ]
    out = subprocess.check_output(cmd, text=True)
    stream = json.loads(out)["streams"][0]
    num, den = stream["r_frame_rate"].split("/")
    fps = float(num) / float(den)
    return int(stream["width"]), int(stream["height"]), fps


def _pulse_shape(phase_01: float, duty: float = 0.42) -> float:
    """Incandescent relay flash curve: fast rise, warm plateau, smooth filament decay."""
    if phase_01 < 0.06:
        return 0.5 * (1.0 - math.cos(math.pi * phase_01 / 0.06))
    if phase_01 < duty:
        return 1.0
    decay_end = min(0.95, duty + 0.14)
    if phase_01 < decay_end:
        u = (phase_01 - duty) / (decay_end - duty)
        return math.pow(1.0 - u, 1.8)
    return 0.0


def blinker_envelopes(t: float) -> Tuple[float, float]:
    """Return (hal_intensity, june_intensity) in [0.0, 1.0] at timestamp t (seconds)."""
    sync_start = 1.85
    if t < sync_start:
        # Phase A: Independent asynchronous relays
        hal_phase = ((t - 0.08) / 0.78) % 1.0
        june_phase = ((t - 0.28) / 0.54) % 1.0
        hal = _pulse_shape(hal_phase, duty=0.40)
        june = _pulse_shape(june_phase, duty=0.40)
        # Clean mute window right before the lock-in beat at 1.90s
        if t > 1.72:
            fade = max(0.0, 1.0 - (t - 1.72) / 0.13)
            hal *= fade
            june *= fade
        return hal, june

    # Phase B: Exact 90 BPM simultaneous lock (period = 60 / 90 = 0.666667s)
    period = 60.0 / 90.0
    sync_phase = ((t - 1.90) / period) % 1.0
    if t < 1.90:
        return 0.0, 0.0
    val = _pulse_shape(sync_phase, duty=0.44)
    return val, val


def make_ellipse_layer(
    h: int,
    w: int,
    u: float,
    v: float,
    rx_norm: float,
    ry_norm: float,
    angle_deg: float = 0.0,
) -> np.ndarray:
    """Create radial exponential-Gaussian falloff mask centered at (u*w, v*h)."""
    cx = u * w
    cy = v * h
    rx = max(1.0, rx_norm * w)
    ry = max(1.0, ry_norm * h)

    # Bounding ROI for fast computation
    pad_x = int(math.ceil(rx * 4.2))
    pad_y = int(math.ceil(ry * 4.2))
    x0 = max(0, int(cx) - pad_x)
    x1 = min(w, int(cx) + pad_x + 1)
    y0 = max(0, int(cy) - pad_y)
    y1 = min(h, int(cy) + pad_y + 1)

    yy, xx = np.mgrid[y0:y1, x0:x1].astype(np.float32)
    dx = xx - cx
    dy = yy - cy
    if angle_deg != 0.0:
        rad = math.radians(angle_deg)
        ca, sa = math.cos(rad), math.sin(rad)
        rx_coord = dx * ca + dy * sa
        ry_coord = -dx * sa + dy * ca
    else:
        rx_coord = dx
        ry_coord = dy

    d2 = (rx_coord / rx) ** 2 + (ry_coord / ry) ** 2
    patch = np.exp(-0.5 * d2)
    return (y0, y1, x0, x1, patch[..., None])


def add_glow(
    canvas: np.ndarray,
    patch_info: Tuple[int, int, int, int, np.ndarray],
    color_rgb: Tuple[float, float, float],
    strength: float,
) -> None:
    """Add physically believable screen-blend optical glow in [0, 1] linear-ish space."""
    if strength <= 0.002:
        return
    y0, y1, x0, x1, mask = patch_info
    col = np.array(color_rgb, dtype=np.float32) * strength
    glow = mask * col
    region = canvas[y0:y1, x0:x1]
    # Screen blend preserves highlights without harsh RGB clipping
    canvas[y0:y1, x0:x1] = 1.0 - (1.0 - region) * np.clip(1.0 - glow, 0.0, 1.0)


def process_video(inp: Path, out: Path) -> None:
    w, h, fps = probe_video(inp)

    # Precompute all optical light patches in normalized (u, v) coordinates
    # Color palette: warm incandescent amber filament + deep amber halo + ground scatter
    filament_col = (1.00, 0.78, 0.34)
    amber_halo = (1.00, 0.54, 0.06)
    ground_amber = (0.98, 0.48, 0.04)

    # --- HAL (left blue car, facing east ->, LEFT = FAR side away from camera) ---
    # Exact 13_base.mp4 f0 coords: near-right headlight=(0.210,0.542), near-right pod=(0.209,0.556)
    # Far-left headlight=(0.224,0.526); far-left front corner blinker peeking past far nose:
    hal_fl_core = make_ellipse_layer(h, w, 0.227, 0.536, 0.0040, 0.0065)
    hal_fl_halo = make_ellipse_layer(h, w, 0.228, 0.536, 0.011, 0.016)
    # Forward far-side stop-line/asphalt amber bounce (ahead/north of far-left bumper)
    hal_fl_spill = make_ellipse_layer(h, w, 0.241, 0.544, 0.018, 0.011, angle_deg=-8.0)
    # Subtle far-side upper-rear aura (strictly above near-right taillight 0.085,0.546)
    hal_rl_halo = make_ellipse_layer(h, w, 0.083, 0.531, 0.006, 0.009)
    hal_rl_spill = make_ellipse_layer(h, w, 0.077, 0.540, 0.009, 0.007)

    # --- JUNE (right cream wagon, facing west <-, LEFT = NEAR camera-facing side) ---
    # Exact 13_base.mp4 f0 coords: front-left amber bulb directly below headlight=(0.736, 0.498)
    june_fl_core = make_ellipse_layer(h, w, 0.736, 0.498, 0.0042, 0.0068)
    june_fl_halo = make_ellipse_layer(h, w, 0.736, 0.498, 0.010, 0.015)
    june_fl_spill = make_ellipse_layer(h, w, 0.728, 0.514, 0.016, 0.009, angle_deg=6.0)
    # Camera-facing rear-left signal inside taillight cluster=(0.851, 0.494)
    june_rl_core = make_ellipse_layer(h, w, 0.851, 0.494, 0.0042, 0.0072)
    june_rl_halo = make_ellipse_layer(h, w, 0.851, 0.494, 0.010, 0.015)
    june_rl_spill = make_ellipse_layer(h, w, 0.852, 0.511, 0.014, 0.008, angle_deg=-5.0)

    dec_cmd = [
        FFMPEG,
        "-v",
        "error",
        "-i",
        str(inp),
        "-f",
        "rawvideo",
        "-pix_fmt",
        "rgb24",
        "-",
    ]
    enc_cmd = [
        FFMPEG,
        "-y",
        "-v",
        "error",
        "-f",
        "rawvideo",
        "-pix_fmt",
        "rgb24",
        "-s",
        f"{w}x{h}",
        "-r",
        f"{fps}",
        "-i",
        "-",
        "-c:v",
        "libx264",
        "-crf",
        "15",
        "-preset",
        "medium",
        "-pix_fmt",
        "yuv420p",
        str(out),
    ]

    dec = subprocess.Popen(dec_cmd, stdout=subprocess.PIPE)
    enc = subprocess.Popen(enc_cmd, stdin=subprocess.PIPE)
    frame_bytes = w * h * 3
    idx = 0

    try:
        while True:
            raw = dec.stdout.read(frame_bytes)
            if not raw or len(raw) < frame_bytes:
                break
            t = idx / fps
            hal_amt, june_amt = blinker_envelopes(t)

            frame = (
                np.frombuffer(raw, dtype=np.uint8)
                .reshape((h, w, 3))
                .astype(np.float32)
                / 255.0
            )

            if hal_amt > 0.002:
                add_glow(frame, hal_fl_spill, ground_amber, 0.28 * hal_amt)
                add_glow(frame, hal_fl_halo, amber_halo, 0.78 * hal_amt)
                add_glow(frame, hal_fl_core, filament_col, 0.96 * hal_amt)
                add_glow(frame, hal_rl_spill, ground_amber, 0.14 * hal_amt)
                add_glow(frame, hal_rl_halo, amber_halo, 0.28 * hal_amt)

            if june_amt > 0.002:
                # Front-left (camera-facing)
                add_glow(frame, june_fl_spill, ground_amber, 0.22 * june_amt)
                add_glow(frame, june_fl_halo, amber_halo, 0.80 * june_amt)
                add_glow(frame, june_fl_core, filament_col, 0.98 * june_amt)
                # Rear-left (camera-facing) — strictly locked to June's envelope
                add_glow(frame, june_rl_spill, ground_amber, 0.18 * june_amt)
                add_glow(frame, june_rl_halo, amber_halo, 0.78 * june_amt)
                add_glow(frame, june_rl_core, filament_col, 0.96 * june_amt)

            out_u8 = np.clip(frame * 255.0 + 0.5, 0, 255).astype(np.uint8)
            enc.stdin.write(out_u8.tobytes())
            idx += 1
    finally:
        if dec.stdout:
            dec.stdout.close()
        if enc.stdin:
            enc.stdin.close()
        dec.wait()
        enc.wait()

    print(f"Processed {idx} frames ({w}x{h} @ {fps:.2f}fps) -> {out}")


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument(
        "--input",
        default=r"c:\Users\Bots\Documents\Content Factory\productions\standalone\red\videos_draft\13_base.mp4",
    )
    parser.add_argument(
        "--output",
        default=r"c:\Users\Bots\Documents\Content Factory\productions\standalone\red\videos_draft\13.mp4",
    )
    args = parser.parse_args()
    process_video(Path(args.input), Path(args.output))


if __name__ == "__main__":
    main()
