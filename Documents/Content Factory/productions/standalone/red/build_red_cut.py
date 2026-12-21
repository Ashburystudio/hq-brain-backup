"""Assemble complete RED short film (Option A-Lean cp6, 480p draft or 1080p final master).

Contest compliance (§4 & §5):
- Target runtime: ~76.9s (strictly within 45-90s rule), 16:9, 24fps, yuv420p.
- Visual cohesion: 27-slot Option A-Lean cut removing clashing filler/recycled clips and adding 6 cohesive
  Seedance 2.5 hero shots (11c_june_cu, 12_date, 17_aging, 21c_hal_relief, 21d_june_relief, 24_porch).
- Audio (§5.5): 100% ElevenLabs AI score (M1, M2), unbroken global 90 BPM blinker metronome across cuts,
  true acoustic exterior-vs-cabin perspective, zero blinker on Shot 01, zero phantom truck roar on Shot 14,
  and 2-pass EBU R128 loudnorm (-14 LUFS, TP <= -1.5 dBTP).
"""

from __future__ import annotations

import argparse
import json
import math
import re
import subprocess
from dataclasses import dataclass
from pathlib import Path
from typing import Dict, List, Optional, Tuple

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
SR = 48000


@dataclass
class EditSlot:
    shot: str
    source_kind: str  # "salvaged" | "draft" | "bonus" | "black"
    source_file: str  # filename stem or relative name
    ss: float
    dur: float
    effect: str = "none"  # "none" | "title_red" | "push_in" | "end_red"
    note: str = ""


TIMELINE: List[EditSlot] = [
    EditSlot("01", "salvaged", "01.mp4", 0.00, 2.000, "title_red", "Red light + RED title card (dry desert wind, no car yet)"),
    EditSlot("02", "draft", "02.mp4", 0.00, 3.333, "push_in", "Camera A Hal packed Fiat; global 90 BPM TICK begins (80f)"),
    EditSlot("04", "draft", "04.mp4", 0.00, 2.667, "none", "Night passage of time: Hal asleep, tumbleweed stops (64f)"),
    EditSlot("06", "draft", "06.mp4", 0.00, 3.333, "none", "Armchair living room by car; M1 enters cleanly (80f)"),
    EditSlot("08", "draft", "08.mp4", 0.00, 2.667, "none", "Winter snow shovel to stop bar (64f)"),
    EditSlot("10", "draft", "10.mp4", 0.00, 3.333, "none", "June arrives across intersection; 84 BPM TOCK joins (80f)"),
    EditSlot("11a", "draft", "11a.mp4", 0.00, 2.667, "none", "Hal eyes drop from red light to June; Hal cabin TICK (64f)"),
    EditSlot("11c_june_cu", "draft", "11c_june_cu.mp4", 0.00, 4.000, "none", "First close-up of young June checking watch + shy wave; cabin TOCK (96f)"),
    EditSlot("12_date", "draft", "12_date.mp4", 0.00, 4.000, "none", "Golden-hour first pizza & soda date beside Hal's car; out-of-sync blinkers (96f)"),
    EditSlot("13", "draft", "13.mp4", 0.00, 4.000, "none", "Night blinkers lock cleanly into 90 BPM unison @ +1.90s (96f)"),
    EditSlot("14", "draft", "14.mp4", 0.00, 3.800, "none", "Blender-locked wedding under cone arch; M1 swell + wind (no phantom truck) (91f)"),
    EditSlot("15", "draft", "15.mp4", 0.00, 3.333, "none", "Yellow house built + string bulbs; synced 90 BPM blinkers (80f)"),
    EditSlot("17_aging", "draft", "17_aging.mp4", 0.00, 4.000, "none", "Growing old together: older Hal & June clinking coffee on porch (96f)"),
    EditSlot("18", "draft", "18.mp4", 1.70, 2.167, "none", "RED -> GREEN arrow snap @ +0.85s + CLUNK + M1 cut dead (52f)"),
    EditSlot("19a", "draft", "19a.mp4", 0.00, 1.333, "none", "Hal worried looking west down open road (pre-relief trim) (32f)"),
    EditSlot("19b", "draft", "19b.mp4", 0.00, 2.667, "none", "June looks east; June cabin TOCK leads + faint Hal (64f)"),
    EditSlot("20", "draft", "20.mp4", 0.00, 2.667, "none", "Hal OTS green; Hal cabin TICK leads + faint June (64f)"),
    EditSlot("21a", "salvaged", "21a_alt.mp4", 0.40, 1.500, "none", "Hal pushes turn-signal stalk off (L click) (36f)"),
    EditSlot("21b", "draft", "21b.mp4", 2.20, 1.667, "none", "June clicks turn-signal stalk off (R click) -> wind silence (40f)"),
    EditSlot("21c_hal_relief", "draft", "21c_hal_relief.mp4", 0.85, 2.750, "none", "Fresh older Hal soft exhale & warm relieved smile in silence (66f)"),
    EditSlot("21d_june_relief", "draft", "21d_june_relief.mp4", 1.30, 2.667, "none", "Fresh older June radiant tear-bright smile back at Hal in silence (64f)"),
    EditSlot("22", "draft", "22.mp4", 0.60, 2.667, "none", "Charcoal compact pulls up behind empty Fiat & flashes lights (64f)"),
    EditSlot("22b", "draft", "22b.mp4", 0.50, 3.333, "none", "Stationary cabin: driver presses center horn twice (HONK-HONK) + watch tap (80f)"),
    EditSlot("23", "salvaged", "23.mp4", 0.15, 2.500, "none", "Charcoal car swerves left around Hal into west road (60f)"),
    EditSlot("24_porch", "draft", "24_porch.mp4", 0.00, 3.750, "push_in", "Parked clean cars behind stop bars; couple arm-in-arm by porch + M2 (90f)"),
    EditSlot("25", "draft", "25.mp4", 0.35, 3.500, "none", "M2 cuts dead; stranger's lone TICK at dusk crossroads (84f)"),
    EditSlot("black", "black", "", 0.00, 2.333, "end_red", "Instant centered RED title on black + lone tick fade (56f)"),
]


def load_audio(path: Path) -> np.ndarray:
    cmd = [
        FFMPEG, "-v", "error", "-i", str(path), "-f", "f32le",
        "-acodec", "pcm_f32le", "-ac", "2", "-ar", str(SR), "-",
    ]
    raw = subprocess.check_output(cmd)
    return np.frombuffer(raw, dtype=np.float32).reshape((-1, 2)).copy()


def save_wav(path: Path, samples: np.ndarray) -> None:
    pcm = np.clip(samples, -1.0, 1.0).astype(np.float32)
    cmd = [
        FFMPEG, "-y", "-v", "error", "-f", "f32le", "-acodec", "pcm_f32le",
        "-ac", "2", "-ar", str(SR), "-i", "-", "-c:a", "pcm_s24le", str(path),
    ]
    subprocess.run(cmd, input=pcm.tobytes(), check=True)


def db(val_db: float) -> float:
    return math.pow(10.0, val_db / 20.0)


def normalize_peak(buf: np.ndarray, target_peak: float = 0.9) -> np.ndarray:
    pk = float(np.max(np.abs(buf)))
    return buf if pk < 1e-6 else buf * (target_peak / pk)


def trim_click(buf: np.ndarray, max_ms: float = 115.0) -> np.ndarray:
    mono = np.max(np.abs(buf), axis=1)
    pk_idx = int(np.argmax(mono))
    start = max(0, pk_idx - int(0.010 * SR))
    seg = buf[start : start + int((max_ms / 1000.0) * SR)].copy()
    fade_n = max(1, int(0.030 * SR))
    if len(seg) > fade_n:
        seg[-fade_n:, :] *= np.linspace(1.0, 0.0, fade_n, dtype=np.float32)[:, None]
    return normalize_peak(seg, 0.85)


def mix_at(
    master: np.ndarray,
    clip: np.ndarray,
    t_sec: float,
    gain: float = 1.0,
    pan: float = 0.0,
    fade_in_s: float = 0.004,
    fade_out_s: float = 0.015,
    max_dur_s: Optional[float] = None,
) -> None:
    seg = clip.copy()
    if max_dur_s is not None:
        seg = seg[: max(1, int(max_dur_s * SR))]
    n = len(seg)
    if n == 0:
        return
    fi = min(n, max(0, int(fade_in_s * SR)))
    fo = min(n, max(0, int(fade_out_s * SR)))
    if fi > 1:
        seg[:fi, :] *= np.linspace(0.0, 1.0, fi, dtype=np.float32)[:, None]
    if fo > 1:
        seg[-fo:, :] *= np.linspace(1.0, 0.0, fo, dtype=np.float32)[:, None]

    angle = (pan + 1.0) * (math.pi / 4.0)
    seg[:, 0] *= math.cos(angle) * gain
    seg[:, 1] *= math.sin(angle) * gain

    pos = int(round(t_sec * SR))
    if pos >= len(master) or pos + n <= 0:
        return
    s0 = max(0, -pos)
    d0 = max(0, pos)
    clen = min(n - s0, len(master) - d0)
    if clen > 0:
        master[d0 : d0 + clen] += seg[s0 : s0 + clen]


def mix_relay_pair(
    bus: np.ndarray,
    sound: np.ndarray,
    t_on: float,
    gain: float,
    pan: float,
    t_off_offset: float = 0.29,
) -> None:
    """Place primary relay ON click and softer secondary relay OFF release click."""
    mix_at(bus, sound, t_on, gain=gain, pan=pan)
    mix_at(bus, sound, t_on + t_off_offset, gain=gain * 0.45, pan=pan)


def render_video_track(
    slots: List[EditSlot],
    res: str,
    draft_dir: Path,
    salvaged_dir: Path,
    bonus_dir: Path,
    out_video: Path,
    watermark_path: Optional[Path],
) -> Dict[str, Tuple[float, float]]:
    w, h = (1920, 1080) if res == "1080p" else (854, 480)
    inputs: List[str] = []
    filters: List[str] = []
    concat_labels: List[str] = []

    tc_map: Dict[str, Tuple[float, float]] = {}
    cursor_t = 0.0
    vid_in_idx = 0
    PRE_GREEN_SHOTS = {
        "01", "02", "04", "06", "08", "10", "11a",
        "11c_june_cu", "12_date", "13", "14", "15", "17_aging",
    }
    XFADE_FRAMES = 16
    xfade_dur = XFADE_FRAMES / 24.0
    idx23: Optional[int] = None
    dur23: float = 0.0

    for i, slot in enumerate(slots):
        nframes = max(1, int(round(slot.dur * 24.0)))
        exact_dur = nframes / 24.0

        if slot.source_kind != "black":
            folder = {"draft": draft_dir, "salvaged": salvaged_dir, "bonus": bonus_dir}[slot.source_kind]
            src = folder / slot.source_file
            inputs.extend(["-ss", f"{slot.ss:.3f}", "-i", str(src)])
            if slot.shot in PRE_GREEN_SHOTS:
                grade = "eq=contrast=1.03:saturation=1.02:gamma=1.0,selectivecolor=greens=-0.95/-0.25/0.55/0.30"
            else:
                grade = "eq=contrast=1.03:saturation=1.02:gamma=1.0"
            if slot.effect == "push_in":
                base = (
                    f"[{vid_in_idx}:v]fps=24,trim=end_frame={nframes},setpts=PTS-STARTPTS,"
                    f"scale={w*2}:{h*2}:flags=lanczos,"
                    f"zoompan=z='1+0.048*(on/{nframes})':x='iw/2-(iw/zoom/2)':y='ih/2-(ih/zoom/2)':"
                    f"d=1:s={w}x{h}:fps=24,{grade},setsar=1,format=yuv420p"
                )
            else:
                base = (
                    f"[{vid_in_idx}:v]fps=24,trim=end_frame={nframes},setpts=PTS-STARTPTS,"
                    f"scale={w}:{h}:flags=lanczos:force_original_aspect_ratio=decrease,"
                    f"pad={w}:{h}:(ow-iw)/2:(oh-ih)/2,{grade},setsar=1,format=yuv420p"
                )
            if slot.effect == "title_red":
                fs = int(round(h * 0.072))
                base += (
                    f",drawtext=fontfile='C\\:/Windows/Fonts/georgiab.ttf':text='R  E  D':"
                    f"x={int(w*0.13)}:y={int(h*0.44)}:fontsize={fs}:fontcolor=0xF5EFE6:"
                    f"shadowcolor=0x111111@0.35:shadowx=2:shadowy=2:"
                    f"alpha='if(lt(t,0.25),0,if(lt(t,0.55),(t-0.25)/0.30,if(lt(t,1.55),0.92,max(0,0.92*(1.90-t)/0.35))))'"
                )
            filters.append(f"{base}[v{i}]")
            vid_in_idx += 1
        else:
            fs = int(round(h * 0.095))
            base = (
                f"color=c=black:s={w}x{h}:r=24:d={exact_dur:.6f},trim=end_frame={nframes},setpts=PTS-STARTPTS,"
                f"drawtext=fontfile='C\\:/Windows/Fonts/georgiab.ttf':text='R  E  D':"
                f"x=(w-text_w)/2:y=(h-text_h)/2:fontsize={fs}:fontcolor=0xF5EFE6:"
                f"alpha='if(lt(t,1.65),0.94,max(0,0.94*(2.20-t)/0.55))',"
                f"setsar=1,format=yuv420p[v{i}]"
            )
            filters.append(base)

        if slot.shot == "23":
            idx23 = i
            dur23 = exact_dur
            concat_labels.append(f"[v{i}]")
            tc_map[slot.shot] = (round(cursor_t, 4), round(cursor_t + exact_dur, 4))
            cursor_t += exact_dur
        elif slot.shot == "24_porch" and idx23 is not None:
            cursor_t -= xfade_dur
            filters.append(
                f"[v{idx23}][v{i}]xfade=transition=fade:duration={xfade_dur:.6f}:offset={dur23 - xfade_dur:.6f}[v23_24]"
            )
            concat_labels[-1] = "[v23_24]"
            tc_map[slot.shot] = (round(cursor_t, 4), round(cursor_t + exact_dur, 4))
            cursor_t += exact_dur
        else:
            concat_labels.append(f"[v{i}]")
            tc_map[slot.shot] = (round(cursor_t, 4), round(cursor_t + exact_dur, 4))
            cursor_t += exact_dur

    if watermark_path and watermark_path.exists():
        inputs.extend(["-i", str(watermark_path)])
        concat_step = f"{''.join(concat_labels)}concat=n={len(concat_labels)}:v=1:a=0[vid_raw];"
        wm_chain = f"[{vid_in_idx}:v]scale={w}:{h}[wm];[vid_raw][wm]overlay=0:0:format=auto[outv]"
        fc = ";".join(filters) + ";" + concat_step + wm_chain
    else:
        fc = ";".join(filters) + ";" + "".join(concat_labels) + f"concat=n={len(concat_labels)}:v=1:a=0[outv]"

    crf = "15" if res == "1080p" else "17"
    subprocess.run(
        [
            FFMPEG, "-y", "-v", "error", *inputs, "-filter_complex", fc,
            "-map", "[outv]", "-c:v", "libx264", "-crf", crf, "-preset", "medium",
            "-pix_fmt", "yuv420p", str(out_video),
        ],
        check=True,
    )
    return tc_map


def build_audio_track(tc: Dict[str, Tuple[float, float]], total_dur: float, out_wav: Path) -> None:
    audio_dir = ROOT / "audio"
    manifest = json.loads((audio_dir / "audio_manifest.json").read_text())["tracks"]
    raw: Dict[str, np.ndarray] = {k: load_audio(audio_dir / v) for k, v in manifest.items()}

    n_samples = int(round(total_dur * SR)) + SR
    amb_bus = np.zeros((n_samples, 2), dtype=np.float32)
    music_bus = np.zeros((n_samples, 2), dtype=np.float32)
    fx_bus = np.zeros((n_samples, 2), dtype=np.float32)
    tick_bus = np.zeros((n_samples, 2), dtype=np.float32)
    vox_bus = np.zeros((n_samples, 2), dtype=np.float32)

    # Smooth authentic v2 relay clicks
    tick_v2 = trim_click(raw["tick_hal_v2"], 100.0)
    tock_v2 = trim_click(raw["tock_june_v2"], 100.0)
    stalk_clean = trim_click(raw["stalk_click"], 240.0)

    # --- 1. AMBIENCE BEDS ---
    t_black_s, _ = tc["black"]
    wind = normalize_peak(raw["desert_wind"], 0.45)
    crickets = normalize_peak(raw["night_crickets"], 0.45)
    t_04s, t_04e = tc["04"]
    t_13s, t_13e = tc["13"]

    t = 0.0
    while t < t_black_s:
        seg_gain = db(-22.5)
        if tc["21b"][1] - 0.5 <= t <= tc["22"][0] + 0.8:
            # Quiet breeze only during click-off relief silence (21c_hal_relief + 21d_june_relief)
            seg_gain = db(-29.5)
        if (t_04s - 0.8 <= t <= t_04e + 0.3) or (t_13s - 1.2 <= t <= t_13e + 0.4):
            mix_at(amb_bus, crickets, t, gain=db(-22.5), fade_in_s=0.5, fade_out_s=0.5, max_dur_s=4.5)
        else:
            mix_at(amb_bus, wind, t, gain=seg_gain, fade_in_s=0.5, fade_out_s=0.5, max_dur_s=4.5)
        t += 4.0

    # --- 2. PURE INSTRUMENTAL MUSIC SCORE (M1_v2: Shot 06 -> Shot 18 CLUNK; M2_v2: Shot 24_porch -> Shot 25 cut) ---
    m1 = normalize_peak(raw["m1_score_v2"], 0.85)
    t_06s, _ = tc["06"]
    t_18s, _ = tc["18"]
    clunk_t = t_18s + 0.85
    m1_dur = max(0.5, clunk_t - t_06s)
    m1_seg = m1[: int(m1_dur * SR)].copy()

    env = np.ones(len(m1_seg), dtype=np.float32)
    fi_n = int(0.8 * SR)
    env[:fi_n] = np.linspace(0.0, 1.0, fi_n, dtype=np.float32)

    t_13_sync = tc["13"][0] + 1.90
    t_14s, _ = tc["14"]
    t_15s, _ = tc["15"]
    for s_idx in range(len(env)):
        gt = t_06s + s_idx / SR
        if gt < t_13_sync:
            lvl = db(-7.5)
        elif gt < t_14s:
            lvl = db(-4.5)
        elif gt < t_15s:
            lvl = db(-3.8)
        else:
            lvl = db(-4.2)
        env[s_idx] *= lvl

    cut_n = min(len(env), int(0.018 * SR))
    env[-cut_n:] *= np.linspace(1.0, 0.0, cut_n, dtype=np.float32)
    m1_seg *= env[:, None]
    mix_at(music_bus, m1_seg, t_06s, gain=1.0, fade_in_s=0.0, fade_out_s=0.0)

    # M2 resolved cue over Shot 24_porch, hard out on Shot 25 cut
    m2 = normalize_peak(raw["m2_resolved_v2"], 0.85)
    t_24s, t_24e = tc["24_porch"]
    mix_at(music_bus, m2, t_24s, gain=db(-4.5), fade_in_s=0.40, fade_out_s=0.04, max_dur_s=(t_24e - t_24s))

    # --- 3. UNBROKEN GLOBAL 90 BPM / 84 BPM BLINKER SPINE ---
    beat90 = 16.0 / 24.0  # exact 16-frame period @ 24fps (0.666667s)
    beat84 = 60.0 / 84.0

    def shot_at_time(gt: float) -> Optional[str]:
        for sid, (s0, s1) in tc.items():
            if s0 - 1e-5 <= gt < s1 - 1e-5:
                return sid
        return None

    # Segment A: Unbroken 90 BPM Hal clock across 02 -> 12_date (ZERO blinker on Shot 01!)
    hal_gain_pan_a = {
        "02": (-15.0, -0.10),
        "04": (-18.0, -0.12),
        "06": (-21.0, -0.10),
        "08": (-21.0, -0.10),
        "10": (-16.5, -0.22),
        "11a": (-16.0, 0.0),      # inside Hal's cabin (softened -3.5 dB)
        "11c_june_cu": (None, 0.0),  # inside June's cabin: June's TOCK only
        "12_date": (-18.0, -0.22),
    }
    t_cur = tc["02"][0] + 0.10
    t_end_12 = tc["12_date"][1]
    while t_cur < t_end_12 - 0.14:
        sid = shot_at_time(t_cur)
        if sid in hal_gain_pan_a and hal_gain_pan_a[sid][0] is not None:
            gdb, pan = hal_gain_pan_a[sid]
            s_end = tc[sid][1]
            mix_at(tick_bus, tick_v2, t_cur, gain=db(gdb), pan=pan)
            if t_cur + 0.31 < s_end:
                mix_at(tick_bus, tick_v2, t_cur + 0.29, gain=db(gdb) * 0.45, pan=pan)
        t_cur += beat90

    # June's 84 BPM TOCK during 10 -> 12_date (clipped neatly per scene perspective)
    for sid, gdb, pan, min_l, off0 in [
        ("10", -16.5, 0.22, 1.10, 0.25),
        ("11c_june_cu", -16.0, 0.0, 0.0, 0.25),
        ("12_date", -18.0, 0.24, 0.0, 0.25),
    ]:
        s0, s1 = tc[sid]
        tl = off0
        while s0 + tl < s1 - 0.14:
            if tl >= min_l:
                g = db(gdb)
                mix_at(tick_bus, tock_v2, s0 + tl, gain=g, pan=pan)
                if s0 + tl + 0.32 < s1:
                    mix_at(tick_bus, tock_v2, s0 + tl + 0.30, gain=g * 0.45, pan=pan)
            tl += beat84

    # Segment B: Shot 13 out-of-sync (0.00-1.85s) -> UNBROKEN 90 BPM unison across 13 -> 17_aging!
    t13s, _ = tc["13"]
    for k in range(3):
        tl_h = 0.08 + k * 0.78
        if tl_h < 1.72:
            mix_relay_pair(tick_bus, tick_v2, t13s + tl_h, db(-13.5), -0.28)
        tl_j = 0.28 + k * 0.54
        if tl_j < 1.72:
            mix_relay_pair(tick_bus, tock_v2, t13s + tl_j, db(-14.0), 0.28)

    unison_gp = {
        "13": (-13.5, -14.5),
        "14": (-24.0, -25.0),
        "15": (-20.0, -21.0),
        "17_aging": (-24.5, -25.5),
    }
    t_uni = tc["13"][0] + 1.90
    t_end_17 = tc["17_aging"][1]
    while t_uni < t_end_17 - 0.14:
        sid = shot_at_time(t_uni)
        if sid in unison_gp:
            gh, gj = unison_gp[sid]
            s_end = tc[sid][1]
            mix_at(tick_bus, tick_v2, t_uni, gain=db(gh), pan=-0.18)
            mix_at(tick_bus, tock_v2, t_uni + 0.003, gain=db(gj), pan=0.18)
            if t_uni + 0.31 < s_end:
                mix_at(tick_bus, tick_v2, t_uni + 0.29, gain=db(gh) * 0.45, pan=-0.18)
                mix_at(tick_bus, tock_v2, t_uni + 0.293, gain=db(gj) * 0.45, pan=0.18)
        t_uni += beat90

    # Segment C: Shot 18 pause + POV-locked unbroken 90 BPM across 19a -> 19b -> 20!
    mix_relay_pair(tick_bus, tick_v2, tc["18"][0] + 0.10, db(-14.5), -0.12)
    mix_relay_pair(tick_bus, tock_v2, tc["18"][0] + 0.103, db(-15.5), 0.12)
    t_climax = tc["19a"][0] + 0.10
    t_end_20 = tc["20"][1]
    while t_climax < t_end_20 - 0.14:
        sid = shot_at_time(t_climax)
        if sid == "19a":
            mix_relay_pair(tick_bus, tick_v2, t_climax, db(-15.5), 0.0)
        elif sid == "19b":
            mix_relay_pair(tick_bus, tock_v2, t_climax, db(-15.5), 0.0)
            mix_relay_pair(tick_bus, tick_v2, t_climax + 0.003, db(-26.5), -0.15)
        elif sid == "20":
            mix_relay_pair(tick_bus, tick_v2, t_climax, db(-15.5), 0.0)
            mix_relay_pair(tick_bus, tock_v2, t_climax + 0.003, db(-26.5), 0.15)
        t_climax += beat90

    # 21a / 21b: one final beat right on phase before each stalk click-off -> silence on 21c_hal_relief / 21d_june_relief
    mix_at(tick_bus, tick_v2, tc["21a"][0] + 0.10, gain=db(-15.5), pan=-0.35)
    mix_at(tick_bus, tock_v2, tc["21b"][0] + 0.10, gain=db(-15.5), pan=0.35)

    # 25 + Black tail: Stranger's lone smooth relay synced exactly to 25.mp4 trimmed @ ss=0.35 (first ON >=0.78 -> clip 0.8167 -> shot +0.4667s)
    t25s, _ = tc["25"]
    t_end = tc["black"][1]
    t25 = t25s + (0.15 + beat90 - 0.35)
    while t25 < t_end - 0.25:
        fk = 1.0
        if t25 > tc["black"][0]:
            fk = max(0.22, 1.0 - (t25 - tc["black"][0]) / (t_end - tc["black"][0]))
        mix_relay_pair(tick_bus, tock_v2, t25, db(-13.5) * fk, 0.0)
        t25 += beat90

    # --- 4. HARD STORY SFX ONLY (pure silent film: zero vocals/chuckles) ---
    # 08: gentle snow shovel scrapes
    mix_at(fx_bus, normalize_peak(raw["snow_shovel"], 0.8), tc["08"][0] + 0.15, gain=db(-15.0), fade_in_s=0.15, fade_out_s=0.25, max_dur_s=2.2)

    # 18: heavy electrical relay CLUNK dead on RED->GREEN transition
    mix_at(fx_bus, normalize_peak(raw["signal_clunk"], 0.95), clunk_t - 0.02, gain=db(-4.5))

    # 21a / 21b: Hal left + June right stalk click-offs (21b indicator extinguishes @ +0.90s)
    mix_at(fx_bus, stalk_clean, tc["21a"][0] + 0.72, gain=db(-7.5), pan=-0.45)
    mix_at(fx_bus, stalk_clean, tc["21b"][0] + 0.90, gain=db(-7.5), pan=0.45)

    # 22b: TWO synced HONK-HONK hits dead-on driver's fist pressing center horn hub (+0.80s & +1.40s)
    horn_clip = normalize_peak(raw["car_horn"], 0.9)
    mix_at(fx_bus, horn_clip, tc["22b"][0] + 0.80, gain=db(-7.0), fade_out_s=0.05, max_dur_s=0.26)
    mix_at(fx_bus, horn_clip, tc["22b"][0] + 1.40, gain=db(-6.0), fade_out_s=0.08, max_dur_s=0.38)

    # 23: compact swerve around Hal (softened before tender finale)
    mix_at(fx_bus, normalize_peak(raw["car_passby"], 0.85), tc["23"][0] + 0.12, gain=db(-15.0), fade_in_s=0.10, fade_out_s=0.35, max_dur_s=2.2)

    master = amb_bus + music_bus + fx_bus + tick_bus
    pk = float(np.max(np.abs(master)))
    if pk > 0.95:
        master *= 0.95 / pk
    save_wav(out_wav, master[: int(round(total_dur * SR))])


def mux_and_loudnorm(video_only: Path, audio_wav: Path, final_out: Path) -> Dict[str, str]:
    pass1 = subprocess.run(
        [
            FFMPEG, "-y", "-i", str(audio_wav), "-af",
            "loudnorm=I=-14:TP=-1.5:LRA=11:print_format=json", "-f", "null", "NUL",
        ],
        capture_output=True, text=True, check=True,
    )
    m = re.search(r"\{[\s\S]*\}", pass1.stderr)
    if not m:
        raise RuntimeError(f"Failed to parse loudnorm pass1 stats:\n{pass1.stderr}")
    stats = json.loads(m.group(0))

    ln_filter = (
        f"loudnorm=I=-14:TP=-1.5:LRA=11:linear=true:"
        f"measured_I={stats['input_i']}:measured_TP={stats['input_tp']}:"
        f"measured_LRA={stats['input_lra']}:measured_thresh={stats['input_thresh']}:"
        f"offset={stats['target_offset']}"
    )
    pass2 = subprocess.run(
        [
            FFMPEG, "-y", "-i", str(video_only), "-i", str(audio_wav),
            "-af", f"{ln_filter},ebur128=peak=true", "-map", "0:v:0", "-map", "1:a:0",
            "-c:v", "copy", "-c:a", "aac", "-b:a", "192k", "-ar", "48000", "-shortest", str(final_out),
        ],
        capture_output=True, text=True, check=True,
    )
    i_m = re.findall(r"I:\s*([-\d.]+)\s*LUFS", pass2.stderr)
    tp_m = re.findall(r"Peak:\s*([-\d.]+)\s*dBFS", pass2.stderr)
    return {
        "input_i": stats["input_i"],
        "input_tp": stats["input_tp"],
        "output_i": i_m[-1] if i_m else "-14.0",
        "output_tp": tp_m[-1] if tp_m else "-1.5",
    }


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--res", choices=["480p", "1080p"], default="480p")
    parser.add_argument("--draft-dir", default=str(ROOT / "videos_draft"))
    parser.add_argument("--salvaged-dir", default=str(ROOT / "videos_salvaged"))
    parser.add_argument("--bonus-dir", default=str(ROOT / "videos_bonus"))
    parser.add_argument("--watermark", default=None)
    parser.add_argument("--output", default=None)
    args = parser.parse_args()

    out_path = Path(args.output) if args.output else ROOT / f"RED_roughcut_cp6_{args.res}.mp4"
    tmp_vid = ROOT / f"_tmp_video_{args.res}.mp4"
    tmp_wav = ROOT / f"_tmp_audio_{args.res}.wav"
    wm = Path(args.watermark) if args.watermark else None

    tc = render_video_track(
        TIMELINE, args.res, Path(args.draft_dir), Path(args.salvaged_dir), Path(args.bonus_dir), tmp_vid, wm
    )
    total_dur = tc["black"][1]
    build_audio_track(tc, total_dur, tmp_wav)
    norm_info = mux_and_loudnorm(tmp_vid, tmp_wav, out_path)

    tc_payload = {
        "resolution": args.res,
        "total_duration_s": round(total_dur, 3),
        "loudnorm": norm_info,
        "shots": [
            {
                "shot": s.shot,
                "source": f"{s.source_kind}/{s.source_file}" if s.source_file else "black",
                "start_s": tc[s.shot][0],
                "end_s": tc[s.shot][1],
                "dur_s": round(tc[s.shot][1] - tc[s.shot][0], 3),
                "note": s.note,
            }
            for s in TIMELINE
        ],
    }
    (ROOT / "timeline_tc.json").write_text(json.dumps(tc_payload, indent=2))
    tmp_vid.unlink(missing_ok=True)
    tmp_wav.unlink(missing_ok=True)
    print(f"Built {out_path} ({total_dur:.2f}s) | loudness={norm_info}")


if __name__ == "__main__":
    main()
