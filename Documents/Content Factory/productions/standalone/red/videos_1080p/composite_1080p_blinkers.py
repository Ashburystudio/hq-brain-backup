"""Composite normalized (u, v) amber left-turn blinkers onto all 6 native 1080p clips."""

from __future__ import annotations

import shutil
import sys
from pathlib import Path

ROOT = Path(r"c:\Users\Bots\Documents\Content Factory\productions\standalone\red")
VD_DRAFT = ROOT / "videos_draft"
V1080 = ROOT / "videos_1080p"

sys.path.insert(0, str(VD_DRAFT))
import composite_all_blinkers as cb
import composite_shot13_blinkers as c13
import composite_sync_blinkers as cs


def main() -> None:
    V1080.mkdir(parents=True, exist_ok=True)
    SALV = ROOT / "videos_salvaged"
    BONUS = ROOT / "videos_bonus"
    bpm90 = lambda t: cb.relay_pulse(t, 90.0, 0.10)
    bpm84 = lambda t: cb.relay_pulse(t, 84.0, 0.25)
    zero = lambda t: 0.0

    # 02 (from clean salvaged 02.mp4 — exact probed Hal Rear-L)
    cb.render_shot(
        "02_clean",
        SALV / "02.mp4",
        V1080 / "02.mp4",
        [cb.BlinkerLamp(0.527, 0.774, 0.0085, 0.0150, "hal", dim_off=True, dim_rx=0.0105, dim_ry=0.0170, spill_u=0.525, spill_v=0.822, spill_rx=0.018, spill_ry=0.011, spill_strength=0.20)],
        bpm90,
        zero,
    )

    # 04 (from clean bonus 04_tumbleweed.mp4 — Hal Front-L + Rear-L side profile)
    cb.render_shot(
        "04_clean",
        BONUS / "04_tumbleweed.mp4",
        V1080 / "04.mp4",
        [
            cb.BlinkerLamp(0.475, 0.684, 0.0055, 0.0090, "hal", dim_off=True, dim_rx=0.0065, dim_ry=0.0105, spill_u=0.476, spill_v=0.712, spill_rx=0.014, spill_ry=0.009, spill_strength=0.18),
            cb.BlinkerLamp(0.056, 0.640, 0.0050, 0.0100, "hal", dim_off=True, dim_rx=0.0060, dim_ry=0.0120, spill_u=0.056, spill_v=0.672, spill_rx=0.012, spill_ry=0.008, spill_strength=0.16),
        ],
        bpm90,
        zero,
    )

    # 06 (from clean salvaged 06.mp4 — exact probed Hal Rear-L)
    cb.render_shot(
        "06_clean",
        SALV / "06.mp4",
        V1080 / "06.mp4",
        [cb.BlinkerLamp(0.536, 0.772, 0.0080, 0.0140, "hal", dim_off=True, dim_rx=0.0100, dim_ry=0.0165, spill_u=0.533, spill_v=0.820, spill_rx=0.017, spill_ry=0.010, spill_strength=0.20)],
        bpm90,
        zero,
    )

    # 08 (1080p, Camera A v4 — verified dead-on)
    cb.render_shot(
        "08_1080p",
        V1080 / "08_base.mp4",
        V1080 / "08.mp4",
        [cb.BlinkerLamp(0.529, 0.750, 0.0055, 0.0108, "hal", dim_off=True, dim_rx=0.0065, dim_ry=0.0125, spill_u=0.525, spill_v=0.778)],
        bpm90,
        zero,
    )

    # 10 (1080p, Camera A v4 — fixed June Front-L u=0.371, v=0.534!)
    cb.render_shot(
        "10_1080p",
        V1080 / "10_base.mp4",
        V1080 / "10.mp4",
        [
            cb.BlinkerLamp(0.529, 0.750, 0.0055, 0.0108, "hal", dim_off=True, dim_rx=0.0065, dim_ry=0.0125, spill_u=0.525, spill_v=0.778),
            cb.BlinkerLamp(0.371, 0.534, 0.0038, 0.0055, "june", dim_off=False, spill_u=0.371, spill_v=0.548, spill_rx=0.010, spill_ry=0.006, spill_strength=0.18),
        ],
        bpm90,
        lambda t: bpm84(t) if t >= 1.20 else 0.0,
    )

    # 12_date (1080p — fixed Hal Rear-L u=0.531,v=0.752 & June Front-L u=0.377,v=0.527!)
    cb.render_shot(
        "12_date_1080p",
        V1080 / "12_date_base.mp4",
        V1080 / "12_date.mp4",
        [
            cb.BlinkerLamp(0.531, 0.752, 0.0065, 0.0110, "hal", dim_off=True, dim_rx=0.0080, dim_ry=0.0125, spill_u=0.529, spill_v=0.798, spill_rx=0.015, spill_ry=0.009),
            cb.BlinkerLamp(0.377, 0.527, 0.0038, 0.0055, "june", dim_off=False, spill_u=0.377, spill_v=0.542, spill_rx=0.010, spill_ry=0.006, spill_strength=0.18),
        ],
        bpm90,
        bpm84,
    )

    # 13 (1080p, Camera A night v4 — fixed June Front-L u=0.373,v=0.532!)
    cb.render_shot(
        "13_1080p",
        V1080 / "13_base.mp4",
        V1080 / "13.mp4",
        [
            cb.BlinkerLamp(0.530, 0.752, 0.0058, 0.0112, "hal", dim_off=True, dim_rx=0.0068, dim_ry=0.0128, spill_u=0.526, spill_v=0.782, spill_rx=0.016, spill_ry=0.010, spill_strength=0.22),
            cb.BlinkerLamp(0.373, 0.532, 0.0040, 0.0058, "june", dim_off=False, spill_u=0.374, spill_v=0.548, spill_rx=0.010, spill_ry=0.006, spill_strength=0.20),
        ],
        lambda t: c13.blinker_envelopes(t)[0],
        lambda t: c13.blinker_envelopes(t)[1],
    )

    # 15 (from clean salvaged 15.mp4 — unison 90 BPM on Hal + June!)
    cb.render_shot(
        "15_clean",
        SALV / "15.mp4",
        V1080 / "15.mp4",
        [
            cb.BlinkerLamp(0.531, 0.780, 0.0075, 0.0135, "hal", dim_off=True, dim_rx=0.0095, dim_ry=0.0160, spill_u=0.528, spill_v=0.822, spill_rx=0.016, spill_ry=0.010, spill_strength=0.20),
            cb.BlinkerLamp(0.382, 0.583, 0.0048, 0.0072, "june", dim_off=True, dim_rx=0.0060, dim_ry=0.0090, spill_u=0.382, spill_v=0.602, spill_rx=0.012, spill_ry=0.007, spill_strength=0.20),
        ],
        bpm90,
        bpm90,
    )

    # 19b & 20 (1080p, stationary cabins v4 — fixed exact Hal & June Front-L!)
    cs.BASE_DIR = V1080
    core_col = (1.00, 0.78, 0.30)
    halo_col = (1.00, 0.52, 0.04)
    spill_col = (0.98, 0.48, 0.04)
    lights_19b = [
        cs.TrackedLight(0.552, 0.542, 0.552, 0.542, 0.0070, 0.0040, spill_col, 0.16),
        cs.TrackedLight(0.552, 0.534, 0.552, 0.534, 0.0045, 0.0075, halo_col, 0.80),
        cs.TrackedLight(0.552, 0.534, 0.552, 0.534, 0.0020, 0.0034, core_col, 0.98),
    ]
    lights_20 = [
        cs.TrackedLight(0.527, 0.472, 0.527, 0.472, 0.0110, 0.0060, spill_col, 0.16),
        cs.TrackedLight(0.527, 0.455, 0.527, 0.455, 0.0070, 0.0110, halo_col, 0.82),
        cs.TrackedLight(0.527, 0.455, 0.527, 0.455, 0.0030, 0.0048, core_col, 0.98),
    ]
    cs.process_shot("19b", lights_19b)
    cs.process_shot("20", lights_20)

    # 25 (1080p, stranger's continuous 90 BPM rear-left blinker all the way to cut!)
    bpm90_25 = lambda t: cb.relay_pulse(t, 90.0, 0.15) if t >= 0.78 else 0.0
    cb.render_shot(
        "25_1080p",
        V1080 / "25_base.mp4",
        V1080 / "25.mp4",
        [cb.BlinkerLamp(0.431, 0.703, 0.0055, 0.0080, "hal", dim_off=True, dim_rx=0.0060, dim_ry=0.0090, spill_u=0.431, spill_v=0.738, spill_rx=0.012, spill_ry=0.007, spill_strength=0.18)],
        bpm90_25,
        zero,
    )


if __name__ == "__main__":
    main()
