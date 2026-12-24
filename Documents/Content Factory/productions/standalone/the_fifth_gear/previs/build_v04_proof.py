"""THE FIFTH GEAR v04 proof: cuts videos_480p/v04 takes to the song's beat grid and mixes sound.
Usage: py previs/build_v04_proof.py <out.mp4>"""
import json, re, subprocess, sys
from pathlib import Path
import numpy as np

P = Path(__file__).resolve().parents[1]
V, SONG, OUT = P / "videos_480p/v04", P / "audio/music__20261219_140800.mp3", Path(sys.argv[1])
FPS, SR, B = 24, 48000, 60 / 132
SONG_IN = 1.99                      # song starts under the end of Cole's line
D = SONG_IN + 8 * B                 # drop
# clip, clip in-point, timeline start, native sound gain
S = [("s01_t1", 1.30, 0.0, 1.0), ("s02_t1", 0.50, SONG_IN + 0.50, 0.0),
     ("s03_t1", 1.15, D, 0.5), ("s03_t2", 0.95, D + B, 0.5),
     ("s04_t1", 0.38, D + 3 * B, 0.9), ("s05_t1", 0.35, D + 6 * B, 0.8),
     ("s06_t1", 0.55, D + 8 * B, 0.5), ("s07_t1", 0.42, D + 11 * B, 0.9), ("s08_t1", 0.55, D + 14 * B, 0.8),
     ("s09_t1", 2.10, D + 16 * B, 0.5), ("s10_t2", 0.40, D + 19 * B, 0.9), ("s11_t2", 0.80, D + 23 * B, 1.0)]
END, SLAM = D + 23 * B + 3.1, D + 24 * B
HITS = [D + 4 * B, D + 13 * B, SLAM]
# song seconds, timeline start, length: count-in, "pop it left", "spin it", "little kiss"
MUSIC = [(0.0, SONG_IN, 8 * B), (24 * B, D, 8 * B), (40 * B, D + 8 * B, 8 * B), (48 * B, D + 16 * B, END - D - 16 * B)]

fr = [round(s[2] * FPS) for s in S] + [round(END * FPS)]
inp, flt = [], []
for i, (c, ss, _, _) in enumerate(S):
    n = fr[i + 1] - fr[i]
    inp += ["-ss", f"{ss:.4f}", "-i", str(V / f"{c}.mp4")]
    extra = ",unsharp=5:5:0.5" if c[:3] in ("s04", "s05", "s07", "s08", "s10") else ""
    if c == "s03_t2": extra = ",scale=1600:-2,crop=1280:720:170:80"   # tighter on the hips
    if c.startswith("s07"): extra += ",eq=gamma=0.86:contrast=1.06"    # match the other hangar shots
    if c.startswith("s11"):         # the take has a locked camera: add the impact jolt
        a = f"if(gte(t,{B:.3f}),exp(-6*(t-{B:.3f})),0)"
        extra = f",scale=1340:-2,crop=1280:720:x='30+28*{a}*sin(70*t)':y='17+16*{a}*cos(83*t)'"
    flt.append(f"[{i}:v]fps={FPS},setpts=PTS-STARTPTS,scale=1280:720:flags=lanczos{extra},setsar=1,trim=end_frame={n},setpts=PTS-STARTPTS,format=yuv420p[v{i}]")
flt.append("".join(f"[v{i}]" for i in range(len(S))) + f"concat=n={len(S)}:v=1[v]")
tmpv, tmpa = OUT.with_suffix(".v.mp4"), OUT.with_suffix(".pre.wav")
subprocess.run(["ffmpeg", "-v", "error", "-y", *inp, "-filter_complex", ";".join(flt), "-map", "[v]", "-c:v", "libx264", "-crf", "17", "-preset", "fast", str(tmpv)], check=True)

def pcm(f, ss, d, af="anull"):
    r = subprocess.run(["ffmpeg", "-v", "error", "-ss", f"{ss:.4f}", "-i", str(f), "-t", f"{d:.4f}", "-vn", "-af", af, "-ar", str(SR), "-ac", "2", "-f", "s16le", "-"], capture_output=True, check=True).stdout
    return np.frombuffer(r, np.int16).reshape(-1, 2) / 32768
N = round(fr[-1] / FPS * SR); mus, fx = np.zeros((N, 2)), np.zeros((N, 2))
def put(buf, x, t, g, fade=0.012):
    k = min(len(x), int(fade * SR)); x = x.copy(); r = np.linspace(0, 1, k)[:, None]; x[:k] *= r; x[-k:] *= r[::-1]
    i = round(t * SR); x = x[:N - i]; buf[i:i + len(x)] += x * g
for ss, t, d in MUSIC: put(mus, pcm(SONG, ss, d + 0.012), t, 1.0)
t = np.arange(N) / SR
# the song's own drums rise under the bare count-in
dr = pcm(P / "audio/stems/htdemucs/music__20261219_140800/drums.wav", 26 * B, 6 * B); put(mus, dr * np.linspace(0.25, 0.8, len(dr))[:, None], SONG_IN + 2 * B, 1.0)
muf = np.zeros((N, 2)); ss, st, d = MUSIC[-1]; put(muf, pcm(SONG, ss, d, "lowpass=f=700"), st, 1.0)
mus = np.where((t < SLAM)[:, None], mus, muf * 0.55)      # the slam knocks the song back to a muffled playback
env = np.where(t < D, 0.72, 0.62)
for h in HITS: env = np.where((t > h - 0.12) & (t < h + 0.10), env * 0.6, env)   # small dip so hits land
env = np.convolve(np.pad(env, 480, mode="edge"), np.ones(961) / 961, "valid") * np.clip((END - t) / 0.35, 0, 1)
for i, (c, s0, st, g) in enumerate(S):
    if g: put(fx, pcm(V / f"{c}.mp4", s0, fr[i + 1] / FPS - st), st, g)
mix = mus * env[:, None] + fx; mix *= 0.89 / max(0.89, np.abs(mix).max())
subprocess.run(["ffmpeg", "-v", "error", "-y", "-f", "s16le", "-ar", str(SR), "-ac", "2", "-i", "-", str(tmpa)], input=(mix * 32767).astype(np.int16).tobytes(), check=True)
ln = "loudnorm=I=-14:TP=-1.5:LRA=11"
m = json.loads(re.search(r"\{[^{}]*input_i[^{}]*\}", subprocess.run(["ffmpeg", "-hide_banner", "-i", str(tmpa), "-af", ln + ":print_format=json", "-f", "null", "-"], capture_output=True, text=True).stderr)[0])
ln += f":measured_I={m['input_i']}:measured_TP={m['input_tp']}:measured_LRA={m['input_lra']}:measured_thresh={m['input_thresh']}:offset={m['target_offset']}:linear=true"
subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", str(tmpv), "-i", str(tmpa), "-c:v", "copy", "-af", ln, "-ar", str(SR), "-c:a", "aac", "-b:a", "256k", "-movflags", "+faststart", str(OUT)], check=True)
tmpv.unlink(); tmpa.unlink()
print("cuts", [round(f / FPS, 2) for f in fr], "slam", round(SLAM, 2))
