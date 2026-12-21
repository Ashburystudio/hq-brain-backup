"""Universal normalized OFF-dim + ON-bloom left-turn blinker compositor (Contest Rule §5.4).

Guarantees every exterior vehicle turn signal genuinely cycles DARK/OFF -> BRIGHT/ON
on exact 90 BPM / 84 BPM beats, including legacy clips that baked static orange bulbs.
Normalized (u, v) coordinates work identically on 480p drafts and 1080p finals.
"""

from __future__ import annotations

import json
import math
import subprocess
from dataclasses import dataclass
from pathlib import Path
from typing import Callable, List, Optional, Tuple

import numpy as np

FFMPEG = (
    r"C:\Program Files\WinGet\Packages\Gyan.FFmpeg_Microsoft.Winget.Source_8wekyb3d8bbwe"
    r"\ffmpeg-9.1-full_build\bin\ffmpeg.EXE"
)
FFPROBE = (
    r"C:\Program Files\WinGet\Packages\Gyan.FFmpeg_Microsoft.Winget.Source_8wekyb3d8bbwe"
    r"\ffmpeg-9.1-full_build\bin\ffprobe.EXE"
)
ROOT = Path(r"c:\Users\Bots\Documents\Content Factory\productions\standalone\red")


@dataclass
class BlinkerLamp:
    u: float
    v: float
    rx_norm: float
    ry_norm: float
    channel: str  # "hal" or "june"
    dim_off: bool = False  # darken baked-lit static bulb when OFF
    dim_rx: float = 0.0055
    dim_ry: float = 0.0110
    spill_u: Optional[float] = None
    spill_v: Optional[float] = None
    spill_rx: float = 0.014
    spill_ry: float = 0.009
    spill_strength: float = 0.16
    core_strength: float = 0.96
    halo_strength: float = 0.78
    halo_scale: float = 2.4


def probe_video(path: Path) -> Tuple[int, int, float]:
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
    stream = json.loads(subprocess.check_output(cmd, text=True))["streams"][0]
    n, d = stream["r_frame_rate"].split("/")
    return int(stream["width"]), int(stream["height"]), float(n) / float(d)


def relay_pulse(t: float, bpm: float, offset_s: float = 0.10, duty: float = 0.44) -> float:
    period = 60.0 / bpm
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


def make_patch(
    h: int, w: int, u: float, v: float, rx_norm: float, ry_norm: float
) -> Tuple[int, int, int, int, np.ndarray]:
    cx, cy = u * w, v * h
    rx, ry = max(0.8, rx_norm * w), max(0.8, ry_norm * h)
    px = int(math.ceil(rx * 4.2))
    py = int(math.ceil(ry * 4.2))
    x0, x1 = max(0, int(cx) - px), min(w, int(cx) + px + 1)
    y0, y1 = max(0, int(cy) - py), min(h, int(cy) + py + 1)
    yy, xx = np.mgrid[y0:y1, x0:x1].astype(np.float32)
    d2 = ((xx - cx) / rx) ** 2 + ((yy - cy) / ry) ** 2
    return y0, y1, x0, x1, np.exp(-0.5 * d2)[..., None]


def apply_dim(
    canvas: np.ndarray,
    patch: Tuple[int, int, int, int, np.ndarray],
    dim_amt: float,
    dark_factor: float = 0.52,
) -> None:
    """Darken a baked static lit orange bulb to unlit smoked-amber glass when OFF."""
    if dim_amt <= 0.01:
        return
    y0, y1, x0, x1, mask = patch
    atten = 1.0 - dark_factor * dim_amt * mask
    canvas[y0:y1, x0:x1] *= np.clip(atten, 0.18, 1.0)


def apply_glow(
    canvas: np.ndarray,
    patch: Tuple[int, int, int, int, np.ndarray],
    col: Tuple[float, float, float],
    strength: float,
) -> None:
    if strength <= 0.002:
        return
    y0, y1, x0, x1, mask = patch
    glow = mask * (np.array(col, dtype=np.float32) * strength)
    reg = canvas[y0:y1, x0:x1]
    canvas[y0:y1, x0:x1] = 1.0 - (1.0 - reg) * np.clip(1.0 - glow, 0.0, 1.0)


def render_shot(
    shot_name: str,
    inp: Path,
    out: Path,
    lamps: List[BlinkerLamp],
    hal_fn: Callable[[float], float],
    june_fn: Callable[[float], float],
) -> None:
    w, h, fps = probe_video(inp)
    core_col = (1.00, 0.78, 0.30)
    halo_col = (1.00, 0.52, 0.04)
    spill_col = (0.98, 0.48, 0.04)

    prepared = []
    for lp in lamps:
        p_core = make_patch(h, w, lp.u, lp.v, lp.rx_norm, lp.ry_norm)
        p_halo = make_patch(h, w, lp.u, lp.v, lp.rx_norm * lp.halo_scale, lp.ry_norm * lp.halo_scale)
        p_dim = make_patch(h, w, lp.u, lp.v, lp.dim_rx, lp.dim_ry) if lp.dim_off else None
        p_spill = (
            make_patch(h, w, lp.spill_u, lp.spill_v, lp.spill_rx, lp.spill_ry)
            if lp.spill_u is not None and lp.spill_v is not None
            else None
        )
        prepared.append((lp, p_core, p_halo, p_dim, p_spill))

    dec = subprocess.Popen(
        [FFMPEG, "-v", "error", "-i", str(inp), "-f", "rawvideo", "-pix_fmt", "rgb24", "-"],
        stdout=subprocess.PIPE,
    )
    enc = subprocess.Popen(
        [
            FFMPEG, "-y", "-v", "error", "-f", "rawvideo", "-pix_fmt", "rgb24",
            "-s", f"{w}x{h}", "-r", f"{fps}", "-i", "-", "-c:v", "libx264",
            "-crf", "15", "-preset", "medium", "-pix_fmt", "yuv420p", str(out),
        ],
        stdin=subprocess.PIPE,
    )
    frame_bytes = w * h * 3
    idx = 0
    try:
        while True:
            raw = dec.stdout.read(frame_bytes)
            if not raw or len(raw) < frame_bytes:
                break
            t = idx / fps
            hv, jv = hal_fn(t), june_fn(t)
            frame = np.frombuffer(raw, dtype=np.uint8).reshape((h, w, 3)).astype(np.float32) / 255.0

            for lp, p_core, p_halo, p_dim, p_spill in prepared:
                amt = hv if lp.channel == "hal" else jv
                if p_dim is not None and amt < 0.99:
                    apply_dim(frame, p_dim, 1.0 - amt)
                if amt > 0.002:
                    if p_spill is not None:
                        apply_glow(frame, p_spill, spill_col, lp.spill_strength * amt)
                    apply_glow(frame, p_halo, halo_col, lp.halo_strength * amt)
                    apply_glow(frame, p_core, core_col, lp.core_strength * amt)

            enc.stdin.write(np.clip(frame * 255.0 + 0.5, 0, 255).astype(np.uint8).tobytes())
            idx += 1
    finally:
        if dec.stdout:
            dec.stdout.close()
        if enc.stdin:
            enc.stdin.close()
        dec.wait()
        enc.wait()
    print(f"Shot {shot_name}: {idx} frames ({w}x{h}) -> {out.name}")


def main() -> None:
    draft = ROOT / "videos_draft"
    salv = ROOT / "videos_salvaged"
    bonus = ROOT / "videos_bonus"

    bpm90 = lambda t: relay_pulse(t, 90.0, 0.10)
    bpm84 = lambda t: relay_pulse(t, 84.0, 0.25)
    zero = lambda t: 0.0

    # 02: Camera A Hal packed car (rear-left baked orange -> OFF-dim + ON-bloom @ 90 BPM)
    render_shot(
        "02",
        salv / "02.mp4",
        draft / "02.mp4",
        [BlinkerLamp(0.535, 0.785, 0.0055, 0.0110, "hal", dim_off=True, dim_rx=0.006, dim_ry=0.013, spill_u=0.534, spill_v=0.822)],
        bpm90,
        zero,
    )

    # 03: Through Hal windshield facing car -> front-left screen-RIGHT pod (active after truck clears @ 0.72s)
    render_shot(
        "03",
        draft / "03_base.mp4",
        draft / "03.mp4",
        [BlinkerLamp(0.671, 0.768, 0.011, 0.013, "hal", spill_u=0.671, spill_v=0.822, spill_rx=0.022, spill_ry=0.012, spill_strength=0.18)],
        lambda t: bpm90(t) if t >= 0.72 else 0.0,
        zero,
    )

    # 04: Night side view -> Hal far-left front corner @ 90 BPM
    render_shot(
        "04",
        bonus / "04_tumbleweed.mp4",
        draft / "04.mp4",
        [BlinkerLamp(0.495, 0.658, 0.0050, 0.0080, "hal", spill_u=0.508, spill_v=0.672, spill_strength=0.22)],
        bpm90,
        zero,
    )

    # 06: Camera A armchair living room -> Hal rear-left baked orange @ 90 BPM
    render_shot(
        "06",
        salv / "06.mp4",
        draft / "06.mp4",
        [BlinkerLamp(0.535, 0.785, 0.0055, 0.0110, "hal", dim_off=True, dim_rx=0.006, dim_ry=0.013, spill_u=0.534, spill_v=0.822)],
        bpm90,
        zero,
    )

    # 08: Snow Camera A -> Hal rear-left taillight housing (u=0.618, v=0.725) @ 90 BPM
    render_shot(
        "08",
        draft / "08_base.mp4",
        draft / "08.mp4",
        [BlinkerLamp(0.618, 0.725, 0.0052, 0.0105, "hal", dim_off=True, dim_rx=0.006, dim_ry=0.012, spill_u=0.614, spill_v=0.752)],
        bpm90,
        zero,
    )

    # 10: June arrives Camera A -> Hal rear-left (0.617, 0.725) @ 90 BPM; June front-left (0.368, 0.528) @ 84 BPM
    render_shot(
        "10",
        draft / "10_base.mp4",
        draft / "10.mp4",
        [
            BlinkerLamp(0.617, 0.725, 0.0052, 0.0105, "hal", dim_off=True, dim_rx=0.006, dim_ry=0.012, spill_u=0.614, spill_v=0.752),
            BlinkerLamp(0.368, 0.528, 0.0038, 0.0060, "june", dim_off=False, spill_u=0.368, spill_v=0.542, spill_rx=0.010, spill_ry=0.006),
        ],
        bpm90,
        lambda t: bpm84(t) if t >= 1.10 else 0.0,
    )

    # 11b: Hal OTS at June -> June front-left screen-RIGHT baked amber (0.549, 0.471) @ 84 BPM
    render_shot(
        "11b",
        draft / "11b_base.mp4",
        draft / "11b.mp4",
        [BlinkerLamp(0.549, 0.471, 0.0040, 0.0065, "june", dim_off=True, dim_rx=0.0042, dim_ry=0.0065, spill_u=0.549, spill_v=0.490, spill_rx=0.011, spill_ry=0.007)],
        zero,
        bpm84,
    )

    # 12: First date Camera E -> Hal far-left @ 90 BPM; June near front-left + rear-left @ 84 BPM (out of sync!)
    render_shot(
        "12",
        draft / "12_base.mp4",
        draft / "12.mp4",
        [
            BlinkerLamp(0.226, 0.533, 0.0040, 0.0065, "hal", spill_u=0.240, spill_v=0.544, spill_strength=0.18),
            BlinkerLamp(0.084, 0.532, 0.0030, 0.0050, "hal", halo_strength=0.42, core_strength=0.50),
            BlinkerLamp(0.736, 0.498, 0.0042, 0.0068, "june", spill_u=0.728, spill_v=0.514, spill_strength=0.16),
            BlinkerLamp(0.851, 0.493, 0.0042, 0.0070, "june", spill_u=0.852, spill_v=0.510, spill_strength=0.14),
        ],
        bpm90,
        bpm84,
    )

    # 15: House rises Camera A -> BOTH Hal rear-left (0.538, 0.784) + June front-left (0.378, 0.583) @ 90 BPM unison
    render_shot(
        "15",
        salv / "15.mp4",
        draft / "15.mp4",
        [
            BlinkerLamp(0.538, 0.784, 0.0055, 0.0110, "hal", dim_off=True, dim_rx=0.006, dim_ry=0.013, spill_u=0.536, spill_v=0.820),
            BlinkerLamp(0.378, 0.583, 0.0048, 0.0078, "june", dim_off=True, dim_rx=0.0050, dim_ry=0.0078, spill_u=0.378, spill_v=0.606, spill_rx=0.012, spill_ry=0.007),
        ],
        bpm90,
        bpm90,
    )


if __name__ == "__main__":
    main()
