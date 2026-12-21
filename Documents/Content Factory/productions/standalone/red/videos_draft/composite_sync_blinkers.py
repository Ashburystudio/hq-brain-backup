"""Composite synchronized 90 BPM left-turn blinkers onto Shots 17, 19b, and 20 (Contest Rule 5.4).

Uses normalized (u, v) coordinates (with optional f0->flast linear drift interpolation)
so the script works identically at 480p drafts and scales cleanly to 1080p finals.

Story continuity:
- Shots 17, 19b, and 20 all occur after Hal and June's blinkers lock into 90 BPM unison
  in Shot 13 and before the final green-light release.
- Shot 17 (sunrise wide): BOTH Hal (far/left side, front + subtle far-rear rim) and June
  (near/left camera-facing side, front-left + rear-left) blink in exact 90 BPM unison.
- Shot 19b (June POV facing Hal): Hal's front-left blinker (screen-RIGHT driver corner)
  blinks continuously at 90 BPM.
- Shot 20 (Hal POV facing June): June's front-left blinker (screen-RIGHT driver corner)
  blinks continuously at 90 BPM.
"""

from __future__ import annotations

import json
import math
import subprocess
from dataclasses import dataclass
from pathlib import Path
from typing import List, Tuple

import numpy as np

FFMPEG = (
    r"C:\Program Files\WinGet\Packages\Gyan.FFmpeg_Microsoft.Winget.Source_8wekyb3d8bbwe"
    r"\ffmpeg-9.1-full_build\bin\ffmpeg.EXE"
)
FFPROBE = (
    r"C:\Program Files\WinGet\Packages\Gyan.FFmpeg_Microsoft.Winget.Source_8wekyb3d8bbwe"
    r"\ffmpeg-9.1-full_build\bin\ffprobe.EXE"
)
BASE_DIR = Path(
    r"c:\Users\Bots\Documents\Content Factory\productions\standalone\red\videos_draft"
)


@dataclass
class TrackedLight:
    u0: float
    v0: float
    u1: float
    v1: float
    rx_norm: float
    ry_norm: float
    color: Tuple[float, float, float]
    strength: float
    angle_deg: float = 0.0

    def is_static(self) -> bool:
        return abs(self.u1 - self.u0) < 1e-4 and abs(self.v1 - self.v0) < 1e-4


def probe_video(path: Path) -> Tuple[int, int, float, int]:
    """Return (width, height, fps, nb_frames) for input video."""
    cmd = [
        FFPROBE,
        "-v",
        "error",
        "-select_streams",
        "v:0",
        "-show_entries",
        "stream=width,height,r_frame_rate,nb_frames",
        "-of",
        "json",
        str(path),
    ]
    out = subprocess.check_output(cmd, text=True)
    stream = json.loads(out)["streams"][0]
    num, den = stream["r_frame_rate"].split("/")
    fps = float(num) / float(den)
    nb_frames = int(stream.get("nb_frames") or 97)
    return int(stream["width"]), int(stream["height"]), fps, nb_frames


def pulse_90bpm(t: float, offset_s: float = 0.10, duty: float = 0.44) -> float:
    """Continuous 90 BPM incandescent relay flash curve in [0.0, 1.0]."""
    period = 60.0 / 90.0
    phase = ((t - offset_s) / period) % 1.0
    if phase < 0.06:
        return 0.5 * (1.0 - math.cos(math.pi * phase / 0.06))
    if phase < duty:
        return 1.0
    decay_end = min(0.95, duty + 0.14)
    if phase < decay_end:
        u = (phase - duty) / (decay_end - duty)
        return math.pow(1.0 - u, 1.8)
    return 0.0


def make_ellipse_patch(
    h: int,
    w: int,
    u: float,
    v: float,
    rx_norm: float,
    ry_norm: float,
    angle_deg: float = 0.0,
) -> Tuple[int, int, int, int, np.ndarray]:
    """Compute Gaussian-falloff ROI patch centered at normalized (u, v)."""
    cx = u * w
    cy = v * h
    rx = max(0.8, rx_norm * w)
    ry = max(0.8, ry_norm * h)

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
        rx_c = dx * ca + dy * sa
        ry_c = -dx * sa + dy * ca
    else:
        rx_c = dx
        ry_c = dy

    d2 = (rx_c / rx) ** 2 + (ry_c / ry) ** 2
    patch = np.exp(-0.5 * d2)[..., None]
    return y0, y1, x0, x1, patch


def add_glow(
    canvas: np.ndarray,
    patch: Tuple[int, int, int, int, np.ndarray],
    color_rgb: Tuple[float, float, float],
    strength: float,
) -> None:
    """Apply screen-blend optical glow preserving underlying detail."""
    if strength <= 0.002:
        return
    y0, y1, x0, x1, mask = patch
    col = np.array(color_rgb, dtype=np.float32) * strength
    glow = mask * col
    region = canvas[y0:y1, x0:x1]
    canvas[y0:y1, x0:x1] = 1.0 - (1.0 - region) * np.clip(1.0 - glow, 0.0, 1.0)


def process_shot(shot: str, lights: List[TrackedLight]) -> None:
    inp = BASE_DIR / f"{shot}_base.mp4"
    out = BASE_DIR / f"{shot}.mp4"
    w, h, fps, nb_frames = probe_video(inp)

    static_patches = [
        (
            make_ellipse_patch(h, w, lt.u0, lt.v0, lt.rx_norm, lt.ry_norm, lt.angle_deg)
            if lt.is_static()
            else None
        )
        for lt in lights
    ]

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
    denom = max(1, nb_frames - 1)

    try:
        while True:
            raw = dec.stdout.read(frame_bytes)
            if not raw or len(raw) < frame_bytes:
                break
            t = idx / fps
            alpha = min(1.0, idx / denom)
            amt = pulse_90bpm(t)

            frame = (
                np.frombuffer(raw, dtype=np.uint8)
                .reshape((h, w, 3))
                .astype(np.float32)
                / 255.0
            )

            if amt > 0.002:
                for lt, sp in zip(lights, static_patches):
                    if sp is None:
                        u = lt.u0 + (lt.u1 - lt.u0) * alpha
                        v = lt.v0 + (lt.v1 - lt.v0) * alpha
                        patch = make_ellipse_patch(
                            h, w, u, v, lt.rx_norm, lt.ry_norm, lt.angle_deg
                        )
                    else:
                        patch = sp
                    add_glow(frame, patch, lt.color, lt.strength * amt)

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

    print(f"Shot {shot}: processed {idx} frames ({w}x{h} @ {fps:.2f}fps) -> {out}")


def main() -> None:
    core_col = (1.00, 0.78, 0.30)
    halo_col = (1.00, 0.52, 0.04)
    spill_col = (0.98, 0.48, 0.04)

    # Shot 17: sunrise wide — BOTH cars continuous 90 BPM unison left blinkers
    lights_17 = [
        # Hal far/left front + forward far-side stop-line bounce
        TrackedLight(0.226, 0.535, 0.226, 0.535, 0.016, 0.010, spill_col, 0.20, -8.0),
        TrackedLight(0.226, 0.535, 0.226, 0.535, 0.011, 0.015, halo_col, 0.76),
        TrackedLight(0.226, 0.535, 0.226, 0.535, 0.0040, 0.0065, core_col, 0.96),
        # Hal far/left upper-rear aura (strictly above near-right taillight at 0.085,0.546)
        TrackedLight(0.077, 0.542, 0.077, 0.542, 0.010, 0.007, spill_col, 0.14),
        TrackedLight(0.083, 0.533, 0.083, 0.533, 0.0085, 0.012, halo_col, 0.48),
        TrackedLight(0.083, 0.533, 0.083, 0.533, 0.0032, 0.0052, core_col, 0.55),
        # June near/left front bulb (directly below near headlight at 0.735,0.487)
        TrackedLight(0.728, 0.514, 0.728, 0.514, 0.015, 0.008, spill_col, 0.16, 6.0),
        TrackedLight(0.735, 0.498, 0.735, 0.498, 0.010, 0.015, halo_col, 0.78),
        TrackedLight(0.735, 0.498, 0.735, 0.498, 0.0042, 0.0068, core_col, 0.98),
        # June near/left rear taillight cluster (0.851,0.494)
        TrackedLight(0.852, 0.511, 0.852, 0.511, 0.013, 0.007, spill_col, 0.14, -5.0),
        TrackedLight(0.851, 0.494, 0.851, 0.494, 0.010, 0.015, halo_col, 0.76),
        TrackedLight(0.851, 0.494, 0.851, 0.494, 0.0042, 0.0072, core_col, 0.96),
    ]

    # Shot 19b: June POV looking head-on at Hal -> Hal's front-left = screen-RIGHT corner
    lights_19b = [
        TrackedLight(0.558, 0.564, 0.560, 0.564, 0.010, 0.006, spill_col, 0.16),
        TrackedLight(0.558, 0.551, 0.560, 0.551, 0.0075, 0.012, halo_col, 0.78),
        TrackedLight(0.558, 0.551, 0.560, 0.551, 0.0028, 0.0048, core_col, 0.96),
    ]

    # Shot 20: Hal POV looking head-on at June -> June's front-left = screen-RIGHT corner
    lights_20 = [
        TrackedLight(0.542, 0.506, 0.544, 0.505, 0.014, 0.008, spill_col, 0.16),
        TrackedLight(0.540, 0.484, 0.542, 0.483, 0.010, 0.016, halo_col, 0.80),
        TrackedLight(0.540, 0.484, 0.542, 0.483, 0.0040, 0.0065, core_col, 0.98),
    ]

    for shot_name, cfg in [("17", lights_17), ("19b", lights_19b), ("20", lights_20)]:
        process_shot(shot_name, cfg)


if __name__ == "__main__":
    main()
