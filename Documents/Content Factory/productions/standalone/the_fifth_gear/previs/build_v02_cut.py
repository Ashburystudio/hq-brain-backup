"""
THE FIFTH GEAR — v02 Rough-Cut Finishing Pass (480p Chained + Full 132 BPM Song + Fixed HUD + Review Board Registration)
Inputs:
  review/cuts/cut_v02_raw.mp4      (rendered by ops/edl_render.py from review/edl.json)
  audio/music__20261219_140800.mp3 (SUGAR-GEAR OVERDRIVE, 132 BPM, 51.00s)
Output:
  review/cuts/cut_v02.mp4          (848x480, 24fps, H.264, AAC stereo 48kHz, 2-pass -14.0 LUFS / -1.0 dBTP)
  review/cuts/cut_v02.manifest.json
  review/notes.json                (registers v02 directly at top so Review Board plays full-song cut!)
"""
import datetime as dt
import json
import os
import re
import subprocess
from pathlib import Path

PROJ = Path(r"C:\Users\Bots\Documents\Content Factory\productions\standalone\the_fifth_gear")
RAW_MP4 = PROJ / "review" / "cuts" / "cut_v02_raw.mp4"
RAW_MANIFEST = PROJ / "review" / "cuts" / "cut_v02_raw.manifest.json"
SONG_MP3 = PROJ / "audio" / "music__20261219_140800.mp3"
OUT_MP4 = PROJ / "review" / "cuts" / "cut_v02.mp4"
OUT_MANIFEST = PROJ / "review" / "cuts" / "cut_v02.manifest.json"
NOTES_JSON = PROJ / "review" / "notes.json"
OUT_TMP_V = PROJ / "review" / "cuts" / "_v02_video_hud.mp4"
OUT_TMP_A_PRE = PROJ / "review" / "cuts" / "_v02_audio_pre.wav"
OUT_TMP_A = PROJ / "review" / "cuts" / "_v02_audio_norm.wav"

FONT_HUD = r"C\:/Windows/Fonts/consolab.ttf"
FONT_TITLE = r"C\:/Windows/Fonts/bahnschrift.ttf"

FPS = 24.0
W, H = 848, 480
SEGS = [
    ("B1", 240), ("B2", 192),
    ("B3", 216), ("B4", 216),
    ("B5", 192), ("B6", 216), ("B7", 192), ("B8", 178),
    ("B9a", 192), ("B9b", 216),
]

t = 0.0
T = {}
for name, nf in SEGS:
    dur = nf / FPS
    T[name] = (t, t + dur, dur)
    t += dur
STORY_END = t
STORY_FRAMES = sum(nf for _, nf in SEGS)
OUTRO_DUR = 7.27  # 4 bars @ 132 BPM (43.64 -> 50.91s)
OUTRO_FRAMES = int(round(OUTRO_DUR * FPS))
TOTAL_DUR = STORY_END + OUTRO_DUR

print(f"Story end: {STORY_END:.2f}s ({STORY_FRAMES}f) | Outro: {OUTRO_DUR:.2f}s ({OUTRO_FRAMES}f) | Total: {TOTAL_DUR:.2f}s")
for k, v in T.items():
    print(f"  {k:4s}: {v[0]:6.2f}s -> {v[1]:6.2f}s ({v[2]:.2f}s)")


def esc_dt(s: str) -> str:
    return s.replace("\\", "\\\\").replace(":", "\\:").replace("'", "\\'")


b4_st, b4_en, _ = T["B4"]
b5_st, b5_en, _ = T["B5"]
b6_st, b6_en, _ = T["B6"]
b7_st, b7_en, _ = T["B7"]
b8_st, b8_en, _ = T["B8"]
b9a_st, b9a_en, _ = T["B9a"]
b9b_st, b9b_en, _ = T["B9b"]

# 1. Fixed HUD placement for 848x480 — sits HIGH at y=10 with dark opaque scrim (never touches Cole's brow!)
hud_filters = [
    f"drawbox=x=44:y=10:w=760:h=28:color=0x050A06@0.86:t=fill:enable='between(t,{b4_st+3.8:.2f},{b4_en:.2f})'",
    f"drawbox=x=44:y=10:w=760:h=28:color=0x39FF14@0.90:t=2:enable='between(t,{b4_st+3.8:.2f},{b4_en:.2f})'",
    f"drawtext=expansion=none:fontfile='{FONT_HUD}':text='{esc_dt('CUSTOM PILOT LOCK BY HARU MIN — BEGIN DANCE SYNCHRONIZATION')}':fontcolor=0x39FF14:fontsize=16:x=(w-text_w)/2:y=17:enable='between(t,{b4_st+3.8:.2f},{b4_en:.2f})'",

    f"drawbox=x=18:y=12:w=236:h=28:color=0x050806@0.82:t=fill:enable='between(t,{b5_st:.2f},{b8_en:.2f})'",
    f"drawbox=x=18:y=12:w=236:h=28:color=0x39FF14@0.85:t=2:enable='between(t,{b5_st:.2f},{b8_en:.2f})'",
    f"drawtext=expansion=none:fontfile='{FONT_HUD}':text='{esc_dt('SYNC: 18% -> 42%')}':fontcolor=0x39FF14:fontsize=15:x=28:y=19:enable='between(t,{b5_st:.2f},{b5_en:.2f})'",
    f"drawtext=expansion=none:fontfile='{FONT_HUD}':text='{esc_dt('SYNC: 42% -> 68%')}':fontcolor=0x39FF14:fontsize=15:x=28:y=19:enable='between(t,{b6_st:.2f},{b6_en:.2f})'",
    f"drawtext=expansion=none:fontfile='{FONT_HUD}':text='{esc_dt('SYNC: 78% -> 95%')}':fontcolor=0xFF4FB8:fontsize=15:x=28:y=19:enable='between(t,{b7_st:.2f},{b7_en:.2f})'",
    f"drawtext=expansion=none:fontfile='{FONT_HUD}':text='{esc_dt('99.4% — BLADES LIVE')}':fontcolor=0x00F0FF:fontsize=15:x=28:y=19:enable='between(t,{b8_st:.2f},{b8_en:.2f})'",

    f"drawbox=x=234:y=12:w=380:h=28:color=0x080410@0.84:t=fill:enable='between(t,{b9a_st+0.6:.2f},{b9a_en-0.4:.2f})'",
    f"drawbox=x=234:y=12:w=380:h=28:color=0xFF4FB8@0.90:t=2:enable='between(t,{b9a_st+0.6:.2f},{b9a_en-0.4:.2f})'",
    f"drawtext=expansion=none:fontfile='{FONT_HUD}':text='{esc_dt('NEURAL SYNC: 99.4% — PERFECT RHYTHM')}':fontcolor=0xFF7AD0:fontsize=15:x=(w-text_w)/2:y=19:enable='between(t,{b9a_st+0.6:.2f},{b9a_en-0.4:.2f})'",
]

outro_t1_en = 3.60
vf_story = f"scale={W}:{H},setsar=1," + ",".join(hud_filters) + ",fps=24,format=yuv420p"
vf_outro = (
    f"color=c=black:s={W}x{H}:r=24:d={OUTRO_DUR:.4f},setsar=1,"
    f"drawtext=expansion=none:fontfile='{FONT_TITLE}':text='THE FIFTH GEAR':fontcolor=0xF5F7FA:fontsize=62:x=(w-text_w)/2:y=(h-text_h)/2-4:enable='between(t,0,{outro_t1_en:.2f})',"
    f"drawtext=expansion=none:fontfile='{FONT_TITLE}':text='THE FIFTH GEAR':fontcolor=0xFF4FB8@0.48:fontsize=62:x=(w-text_w)/2+3:y=(h-text_h)/2-2:enable='between(t,0,{outro_t1_en:.2f})',"
    f"drawtext=expansion=none:fontfile='{FONT_HUD}':text='by primeandpeculiar':fontcolor=0x39FF14:fontsize=28:x=(w-text_w)/2:y=(h-text_h)/2:enable='between(t,{outro_t1_en:.2f},{OUTRO_DUR:.2f})',"
    f"format=yuv420p"
)

cmd_v = [
    "ffmpeg", "-y", "-i", str(RAW_MP4),
    "-filter_complex", f"[0:v]{vf_story}[vs];{vf_outro}[vo];[vs][vo]concat=n=2:v=1:a=0[vout]",
    "-map", "[vout]",
    "-c:v", "libx264", "-preset", "fast", "-crf", "18", "-pix_fmt", "yuv420p",
    str(OUT_TMP_V),
]
print("Rendering HUD + smash outro video (848x480)...")
subprocess.run(cmd_v, check=True)

# 2. Sample-accurate stereo 48kHz PCM mixer (zero FFmpeg adelay/NaN quirks!)
#    - Native Kling 4.5 audio across story (0 -> 85.42s)
#    - High-speed Chorus+Post-Chorus (0:03.64 -> 0:32.73 = 29.09s) slamming in 1.5s into B5,
#      with crisp 0.4s vacuum drop (8% volume) right before B8's X-slash (~5.15s into B8)
#    - Distant low-pass slow-to-fast Breakdown (0:32.73 -> 0:43.64 = 10.91s) rising smoothly
#      from 0.16 -> 0.58 across end of B9a + B9b under Haru's whisper & Cole's 'Uhh... no.'
#    - 100% full-blast Smash Outro (0:43.64 -> 0:50.91 = 7.27s) right on STORY_END!
import array, math

SR = 48000
CH = 2
total_frames_a = int(round(TOTAL_DUR * SR))

def decode_pcm(src: Path, ss: float = 0.0, dur: float | None = None, af: str | None = None) -> array.array:
    cmd = ["ffmpeg", "-v", "error"]
    if ss > 0:
        cmd += ["-ss", f"{ss:.4f}"]
    cmd += ["-i", str(src)]
    if dur is not None:
        cmd += ["-t", f"{dur:.4f}"]
    if af:
        cmd += ["-af", af]
    cmd += ["-vn", "-ar", str(SR), "-ac", str(CH), "-f", "s16le", "-"]
    raw = subprocess.run(cmd, capture_output=True, check=True).stdout
    arr = array.array("h")
    arr.frombytes(raw)
    return arr

def mix_into(buf: list[float], clip: array.array, start_s: float, gain_fn):
    s0 = int(round(start_s * SR))
    n = len(clip) // CH
    for i in range(n):
        idx = s0 + i
        if idx < 0 or idx >= total_frames_a:
            continue
        g = gain_fn(i / SR, n / SR)
        buf[idx * 2] += (clip[i * 2] / 32768.0) * g
        buf[idx * 2 + 1] += (clip[i * 2 + 1] / 32768.0) * g

print("Decoding native + SUGAR-GEAR OVERDRIVE song segments to 48kHz PCM...")
buf = [0.0] * (total_frames_a * CH)

nat = decode_pcm(RAW_MP4, 0.0, STORY_END)
mix_into(buf, nat, 0.0, lambda tt, d: 1.08)

s3_offset = b5_st + 1.50
s3_song_dur = 29.09
vac_st = (b8_st + 5.15) - s3_offset
vac_en = (b8_st + 5.55) - s3_offset
m_s3 = decode_pcm(SONG_MP3, 3.64, s3_song_dur)
def g_s3(tt, d):
    g = 0.08 if vac_st <= tt <= vac_en else 0.74
    if tt < 0.10:
        g *= tt / 0.10
    if tt > d - 0.45:
        g *= max(0.0, (d - tt) / 0.45)
    return g
mix_into(buf, m_s3, s3_offset, g_s3)

s4_brk_dur = 10.91
s4_brk_st = STORY_END - s4_brk_dur
m_s4 = decode_pcm(SONG_MP3, 32.73, s4_brk_dur, af="lowpass=f=2200")
def g_s4(tt, d):
    g = 0.16 + 0.44 * min(1.0, tt / max(d, 0.01))
    if tt < 1.2:
        g *= tt / 1.2
    return g
mix_into(buf, m_s4, s4_brk_st, g_s4)

m_out = decode_pcm(SONG_MP3, 43.64, OUTRO_DUR)
def g_out(tt, d):
    g = 0.98
    if tt > d - 0.12:
        g *= max(0.0, (d - tt) / 0.12)
    return g
mix_into(buf, m_out, STORY_END, g_out)

# Write 32-bit float -> 16-bit clamped PCM via WAV header using FFmpeg stdin
peak = max((abs(x) for x in buf), default=1.0)
scale_pre = 0.95 / peak if peak > 0.95 else 1.0
out_pcm = array.array("h", (max(-32767, min(32767, int(x * scale_pre * 32767.0))) for x in buf))
import wave
with wave.open(str(OUT_TMP_A_PRE), "wb") as wf:
    wf.setnchannels(CH)
    wf.setsampwidth(2)
    wf.setframerate(SR)
    wf.writeframes(out_pcm.tobytes())
print(f"Pre-mix WAV written: peak={peak:.3f}, pre_scale={scale_pre:.3f}, s3_len={len(m_s3)//2/SR:.2f}s, s4_len={len(m_s4)//2/SR:.2f}s, out_len={len(m_out)//2/SR:.2f}s")

# 2-pass loudnorm to exact -14.0 LUFS / -1.0 dBTP
print("Running loudnorm pass 1 (measure)...")
p1 = subprocess.run([
    "ffmpeg", "-hide_banner", "-i", str(OUT_TMP_A_PRE),
    "-af", "loudnorm=I=-14.0:TP=-1.0:LRA=9.0:print_format=json",
    "-f", "null", "-",
], capture_output=True, text=True, check=True)
m = re.search(r"\{[^{}]*input_i[^{}]*\}", p1.stderr, re.S)
stats = json.loads(m.group(0))
print("Pass 1 measured:", stats["input_i"], "LUFS | TP:", stats["input_tp"])

ln_filter = (
    f"loudnorm=I=-14.0:TP=-1.0:LRA=9.0:"
    f"measured_I={stats['input_i']}:measured_TP={stats['input_tp']}:"
    f"measured_LRA={stats['input_lra']}:measured_thresh={stats['input_thresh']}:"
    f"offset={stats['target_offset']}:linear=true"
)
print("Running loudnorm pass 2 (apply)...")
subprocess.run([
    "ffmpeg", "-y", "-i", str(OUT_TMP_A_PRE),
    "-af", ln_filter, "-ar", "48000", "-ac", "2", "-c:a", "pcm_s16le", str(OUT_TMP_A),
], check=True)

# 3. Mux final cut_v02.mp4
subprocess.run([
    "ffmpeg", "-y", "-i", str(OUT_TMP_V), "-i", str(OUT_TMP_A),
    "-map", "0:v:0", "-map", "1:a:0",
    "-c:v", "copy", "-c:a", "aac", "-b:a", "192k", "-movflags", "+faststart",
    "-shortest", str(OUT_MP4),
], check=True)

for tmp in (OUT_TMP_V, OUT_TMP_A_PRE, OUT_TMP_A):
    if tmp.exists():
        tmp.unlink()

# 4. Write cut_v02.manifest.json & register v02 directly in review/notes.json!
raw_man = json.loads(RAW_MANIFEST.read_text(encoding="utf-8"))
segs = list(raw_man.get("segments", []))
segs.append({
    "id": "OUTRO",
    "label": "Smash-Cut Outro",
    "source_take": "audio/music__20261219_140800.mp3",
    "source_start_frame": 0,
    "source_end_frame": OUTRO_FRAMES,
    "timeline_start_frame": STORY_FRAMES,
    "timeline_end_frame": STORY_FRAMES + OUTRO_FRAMES,
})
v02_man = {
    "cut_id": "v02",
    "title": "THE FIFTH GEAR",
    "fps": FPS,
    "total_frames": STORY_FRAMES + OUTRO_FRAMES,
    "total_duration_s": round(TOTAL_DUR, 4),
    "segments": segs,
}
OUT_MANIFEST.write_text(json.dumps(v02_man, indent=2) + "\n", encoding="utf-8")

notes = json.loads(NOTES_JSON.read_text(encoding="utf-8")) if NOTES_JSON.exists() else {"title": "THE FIFTH GEAR", "cuts": {}, "comments": []}
# Keep comments history intact; replace v01_raw / v02_raw visibility so v02 (full song + HUD + outro) is top active cut!
notes["cuts"].pop("v02_raw", None)
notes["cuts"]["v02"] = {
    "cut_id": "v02",
    "created_at": dt.datetime.now(dt.timezone.utc).replace(microsecond=0).isoformat(),
    "video": "cut_v02.mp4",
    "manifest": "cut_v02.manifest.json",
    "fps": FPS,
    "total_frames": STORY_FRAMES + OUTRO_FRAMES,
    "total_duration_s": round(TOTAL_DUR, 4),
    "note": "Full v02 480p chained rebuild (frame-composer 16-tile storyboard, Kling 4.5 Preview start->end chaining, sealed cracked glass, wrist-mounted dual blades + heavy purple blood, 'Uhh... no.' ending, FULL 132 BPM SUGAR-GEAR OVERDRIVE song synced w/ vacuum drop & slow-to-fast breakdown, fixed top HUD, 2-pass -14 LUFS).",
    "unchecked": "Director ear check required (ElevenLabs STT key returned 401 missing_permissions): spoken dialogue clarity/emotion/voices in B1, B2, B4, B9a, B9b ('Uhh... no.'), 132 BPM beat sync during B5-B8, 0.4s vacuum drop before X-slash, Scene 4 breakdown swell into smash outro, and continuous playback smoothness.",
    "verdict": "",
}
NOTES_JSON.write_text(json.dumps(notes, indent=2) + "\n", encoding="utf-8")
print("CUT_V02_AND_BOARD_REGISTERED:", OUT_MP4)
