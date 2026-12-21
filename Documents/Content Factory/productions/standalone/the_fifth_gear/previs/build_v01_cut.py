"""
THE FIFTH GEAR — v01 Rough-Cut Finishing Pass (Post HUD + Native/Demucs Mix + Smash Outro)
Inputs:
  review/cuts/cut_v01_raw.mp4  (rendered by ops/edl_render.py from review/edl.json)
  audio/music__20261219_140800.mp3 (SUGAR-GEAR OVERDRIVE, 132 BPM, 51.00s)
Output:
  review/cuts/cut_v01.mp4      (1280x720, 24fps, H.264, AAC stereo, -14 LUFS)
"""
import json
import os
import subprocess
import sys

PROJ = r"C:\Users\Bots\Documents\Content Factory\productions\standalone\the_fifth_gear"
RAW_MP4 = os.path.join(PROJ, "review", "cuts", "cut_v01_raw.mp4")
SONG_MP3 = os.path.join(PROJ, "audio", "music__20261219_140800.mp3")
OUT_MP4 = os.path.join(PROJ, "review", "cuts", "cut_v01.mp4")
OUT_TMP_V = os.path.join(PROJ, "review", "cuts", "_v01_video_hud.mp4")
OUT_TMP_A = os.path.join(PROJ, "review", "cuts", "_v01_audio_mix.wav")

FONT_HUD = r"C\:/Windows/Fonts/consolab.ttf"
FONT_TITLE = r"C\:/Windows/Fonts/bahnschrift.ttf"

FPS = 24.0
# Segment frame lengths matching review/edl.json
SEGS = [
    ("S1_01", 192), ("S1_02", 192), ("S1_03", 240),
    ("S2_01", 192), ("S2_02", 240), ("S2_03", 144),
    ("S3_01", 174), ("S3_02", 192), ("S3_03", 175),
    ("S3_04a", 108), ("S3_04b", 144),
    ("S4_01", 192), ("S4_02", 192), ("S4_03", 168),
]

t = 0.0
T = {}
for name, nf in SEGS:
    dur = nf / FPS
    T[name] = (t, t + dur, dur)
    t += dur
STORY_END = t
OUTRO_DUR = 7.27  # Exact song outro 43.64 -> 50.91s (4 bars @ 132 BPM)
TOTAL_DUR = STORY_END + OUTRO_DUR

print(f"Story end: {STORY_END:.2f}s | Outro: {OUTRO_DUR:.2f}s | Total: {TOTAL_DUR:.2f}s")
for k, v in T.items():
    print(f"  {k:7s}: {v[0]:6.2f}s -> {v[1]:6.2f}s ({v[2]:.2f}s)")


def esc_dt(s: str) -> str:
    return s.replace("\\", "\\\\").replace(":", "\\:").replace("'", "\\'")


# 1. Build video with crisp post HUD overlays + black smash-cut outro title cards
s2_02_st, s2_02_en, _ = T["S2_02"]
s3_01_st, s3_01_en, _ = T["S3_01"]
s3_02_st, s3_02_en, _ = T["S3_02"]
s3_03_st, s3_03_en, _ = T["S3_03"]
s3_04a_st, s3_04a_en, _ = T["S3_04a"]
s3_04b_st, s3_04b_en, _ = T["S3_04b"]
s4_01_st, s4_01_en, _ = T["S4_01"]
s4_02_st, s4_02_en, _ = T["S4_02"]
s4_03_st, s4_03_en, _ = T["S4_03"]

hud_filters = [
    # Scene 2 Lock Reveal banner right as neon-lime pad & Hologram Haru pop on
    f"drawbox=x=110:y=56:w=1060:h=52:color=0x081008@0.78:t=fill:enable='between(t,{s2_02_st+4.0:.2f},{s2_02_en+1.8:.2f})'",
    f"drawbox=x=110:y=56:w=1060:h=52:color=0x39FF14@0.85:t=2:enable='between(t,{s2_02_st+4.0:.2f},{s2_02_en+1.8:.2f})'",
    f"drawtext=expansion=none:fontfile='{FONT_HUD}':text='{esc_dt('CUSTOM PILOT LOCK BY HARU MIN — BEGIN DANCE SYNCHRONIZATION')}':fontcolor=0x39FF14:fontsize=25:x=(w-text_w)/2:y=71:enable='between(t,{s2_02_st+4.0:.2f},{s2_02_en+1.8:.2f})'",
    # Subtle Scene 3 corner telemetry progressing 0% -> 42% -> 72% -> 91% -> 99.4%
    f"drawbox=x=32:y=28:w=310:h=42:color=0x050806@0.70:t=fill:enable='between(t,{s3_01_st:.2f},{s3_04b_en:.2f})'",
    f"drawbox=x=32:y=28:w=310:h=42:color=0x39FF14@0.75:t=2:enable='between(t,{s3_01_st:.2f},{s3_04b_en:.2f})'",
    f"drawtext=expansion=none:fontfile='{FONT_HUD}':text='{esc_dt('SYNC: 18% -> 42%')}':fontcolor=0x39FF14:fontsize=22:x=48:y=39:enable='between(t,{s3_01_st:.2f},{s3_01_en:.2f})'",
    f"drawtext=expansion=none:fontfile='{FONT_HUD}':text='{esc_dt('SYNC: 42% — ONLINE')}':fontcolor=0x39FF14:fontsize=22:x=48:y=39:enable='between(t,{s3_02_st:.2f},{s3_02_en:.2f})'",
    f"drawtext=expansion=none:fontfile='{FONT_HUD}':text='{esc_dt('SYNC: 72% -> 91%')}':fontcolor=0xFF4FB8:fontsize=22:x=48:y=39:enable='between(t,{s3_03_st:.2f},{s3_03_en:.2f})'",
    f"drawtext=expansion=none:fontfile='{FONT_HUD}':text='{esc_dt('SYNC: 99.4% — LOCK')}':fontcolor=0x00F0FF:fontsize=22:x=48:y=39:enable='between(t,{s3_04a_st:.2f},{s3_04a_en:.2f})'",
    f"drawtext=expansion=none:fontfile='{FONT_HUD}':text='{esc_dt('BLADES LIVE — 99.4%')}':fontcolor=0x00F0FF:fontsize=22:x=48:y=39:enable='between(t,{s3_04b_st:.2f},{s3_04b_en:.2f})'",
    # Scene 4 aftermath HUD confirmation
    f"drawbox=x=380:y=46:w=520:h=46:color=0x080410@0.72:t=fill:enable='between(t,{s4_01_st+1.0:.2f},{s4_01_en-0.5:.2f})'",
    f"drawbox=x=380:y=46:w=520:h=46:color=0xFF4FB8@0.85:t=2:enable='between(t,{s4_01_st+1.0:.2f},{s4_01_en-0.5:.2f})'",
    f"drawtext=expansion=none:fontfile='{FONT_HUD}':text='{esc_dt('NEURAL SYNC: 99.4% — PERFECT RHYTHM')}':fontcolor=0xFF7AD0:fontsize=22:x=(w-text_w)/2:y=59:enable='between(t,{s4_01_st+1.0:.2f},{s4_01_en-0.5:.2f})'",
]

outro_t1_en = 3.60
vf_story = ",".join(hud_filters) + ",fps=24,setsar=1,format=yuv420p"
vf_outro = (
    f"color=c=black:s=1280x720:r=24:d={OUTRO_DUR:.4f},setsar=1,"
    f"drawtext=expansion=none:fontfile='{FONT_TITLE}':text='THE FIFTH GEAR':fontcolor=0xF5F7FA:fontsize=88:x=(w-text_w)/2:y=(h-text_h)/2-6:enable='between(t,0,{outro_t1_en:.2f})',"
    f"drawtext=expansion=none:fontfile='{FONT_TITLE}':text='THE FIFTH GEAR':fontcolor=0xFF4FB8@0.45:fontsize=88:x=(w-text_w)/2+4:y=(h-text_h)/2-4:enable='between(t,0,{outro_t1_en:.2f})',"
    f"drawtext=expansion=none:fontfile='{FONT_HUD}':text='by primeandpeculiar':fontcolor=0x39FF14:fontsize=40:x=(w-text_w)/2:y=(h-text_h)/2:enable='between(t,{outro_t1_en:.2f},{OUTRO_DUR:.2f})',"
    f"format=yuv420p"
)

cmd_v = [
    "ffmpeg", "-y", "-i", RAW_MP4,
    "-filter_complex",
    f"[0:v]{vf_story}[vs];{vf_outro}[vo];[vs][vo]concat=n=2:v=1:a=0[vout]",
    "-map", "[vout]",
    "-c:v", "libx264", "-preset", "fast", "-crf", "18", "-pix_fmt", "yuv420p",
    OUT_TMP_V,
]
print("Rendering HUD + smash outro video...")
subprocess.run(cmd_v, check=True)

# 2. Build layered audio mix:
#    - Native Seedance 2.6 audio track (full story, padded silent for outro)
#    - High-speed song Chorus+Post-Chorus (0:03.64 -> 0:32.73 = 29.09s) placed across Scene 3,
#      starting right on S3_01 start, ducked -6dB during Hologram Haru OS line (S3_03 0-3s),
#      with crisp 0.4s -12dB vacuum drop at end of S3_04a right before S3_04b blades X-slash!
#    - Distant slow-to-fast Breakdown (0:32.73 -> 0:43.64 = 10.91s) placed across end of S4_02 + S4_03
#      with low-pass filter rising smoothly in volume into the smash cut!
#    - 100% full-blast Outro (0:43.64 -> 0:50.91 = 7.27s) right on STORY_END!

s3_dur = s3_04b_en - s3_01_st
vac_st = s3_04a_en - 0.42
vac_en = s3_04a_en - 0.02
s3_os_st = s3_03_st
s3_os_en = s3_03_st + 3.2
s4_brk_dur = 10.91
s4_brk_st = STORY_END - s4_brk_dur

# Delay values in ms
ms_s3 = int(round(s3_01_st * 1000))
ms_s4_brk = int(round(s4_brk_st * 1000))
ms_outro = int(round(STORY_END * 1000))

# Build volume envelope for Scene 3 music bed (in segment-local time t3)
os_l_st = max(0.0, s3_os_st - s3_01_st)
os_l_en = max(0.0, s3_os_en - s3_01_st)
vac_l_st = max(0.0, vac_st - s3_01_st)
vac_l_en = max(0.0, vac_en - s3_01_st)

# Scene 3 native song segment is 29.09s (03.64 -> 32.73). Stretch mildly? No!
# Keep exact 132 BPM pitch/tempo: place 29.09s across Scene 3 starting right at S3_01 + ~0.2s or
# start 2.0s earlier at end of S2_03? Better: exact 29.09s covers S3_01 (7.25s) + S3_02 (8.0s) + S3_03 (7.29s) + S3_04a (4.5s) + first 2.05s of S3_04b;
# plus punch 0:43.64->0:47.60 (4.0s impact drop!) starting RIGHT after the 0.4s vacuum drop on S3_04b X-slash?
# Cleanest zero-artifact cut: play 0:03.64->0:32.73 (29.09s) covering S3_01..S3_04b directly, ending right on the X-slash impact boom!
s3_song_dur = 29.09
s3_offset = max(s3_01_st, s3_04b_en - s3_song_dur - 1.5)  # peaks/stops right on alien crash in S3_04b
ms_s3_adj = int(round(s3_offset * 1000))
# Recompute local vacuum & OS windows relative to s3_offset
os_l_st = max(0.0, s3_os_st - s3_offset)
os_l_en = max(0.0, s3_os_en - s3_offset)
vac_l_st = max(0.0, vac_st - s3_offset)
vac_l_en = max(0.0, vac_en - s3_offset)

# Breakdown volume ramp expression: rises softly from 0.14 (distant speakers) -> 0.58 at smash cut!
brk_vol = f"0.14+0.44*min(1,t/{s4_brk_dur:.2f})"

filter_a = (
    # Native story audio (padded with silence during black outro)
    f"[0:a]aresample=48000,aformat=channel_layouts=stereo,apad=whole_dur={TOTAL_DUR:.4f},atrim=0:{TOTAL_DUR:.4f},volume=1.05[nat];"
    # High-speed Scene 3 chorus+post-chorus (ducked under OS line, 0.4s vacuum drop right before X-slash)
    f"[1:a]aresample=48000,aformat=channel_layouts=stereo,atrim=start=3.64:end=32.73,asetpts=PTS-STARTPTS,"
    f"volume='if(between(t,{vac_l_st:.2f},{vac_l_en:.2f}),0.08,if(between(t,{os_l_st:.2f},{os_l_en:.2f}),0.38,0.72))':eval=frame,"
    f"afade=t=in:st=0:d=0.12,afade=t=out:st={s3_song_dur-0.45:.2f}:d=0.45,"
    f"adelay={ms_s3_adj}|{ms_s3_adj},apad=whole_dur={TOTAL_DUR:.4f},atrim=0:{TOTAL_DUR:.4f}[m_s3];"
    # Scene 4 distant slow-to-fast breakdown creeping up under Cole's smirk & Haru's whisper
    f"[1:a]aresample=48000,aformat=channel_layouts=stereo,atrim=start=32.73:end=43.64,asetpts=PTS-STARTPTS,"
    f"lowpass=f=2200,volume='{brk_vol}':eval=frame,"
    f"afade=t=in:st=0:d=1.2,"
    f"adelay={ms_s4_brk}|{ms_s4_brk},apad=whole_dur={TOTAL_DUR:.4f},atrim=0:{TOTAL_DUR:.4f}[m_s4];"
    # Full-blast smash-cut outro (4 bars @ 132 BPM -> hard crisp stop)
    f"[1:a]aresample=48000,aformat=channel_layouts=stereo,atrim=start=43.64:end=50.91,asetpts=PTS-STARTPTS,"
    f"volume=0.95,afade=t=out:st={OUTRO_DUR-0.08:.2f}:d=0.08,"
    f"adelay={ms_outro}|{ms_outro},apad=whole_dur={TOTAL_DUR:.4f},atrim=0:{TOTAL_DUR:.4f}[m_out];"
    # Sum all tracks + loudnorm to -14 LUFS / <= -1.0 dBTP
    f"[nat][m_s3][m_s4][m_out]amix=inputs=4:duration=first:dropout_transition=0:normalize=0,"
    f"loudnorm=I=-14:TP=-1.0:LRA=9[aout]"
)

cmd_a = [
    "ffmpeg", "-y", "-i", RAW_MP4, "-i", SONG_MP3,
    "-filter_complex", filter_a,
    "-map", "[aout]",
    "-ar", "48000", "-ac", "2", "-c:a", "pcm_s16le",
    OUT_TMP_A,
]
print("Mixing native Seedance audio + Demucs/master song cues + vacuum drop + outro...")
subprocess.run(cmd_a, check=True)

# 3. Mux final cut_v01.mp4
cmd_mux = [
    "ffmpeg", "-y", "-i", OUT_TMP_V, "-i", OUT_TMP_A,
    "-map", "0:v:0", "-map", "1:a:0",
    "-c:v", "copy", "-c:a", "aac", "-b:a", "192k", "-movflags", "+faststart",
    "-shortest", OUT_MP4,
]
subprocess.run(cmd_mux, check=True)
os.remove(OUT_TMP_V)
os.remove(OUT_TMP_A)
print("CUT_V01_DONE:", OUT_MP4)
