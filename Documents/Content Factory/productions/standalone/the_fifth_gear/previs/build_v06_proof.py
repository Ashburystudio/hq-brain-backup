"""THE FIFTH GEAR v06 proof: cuts v06 (and kept v05/v04) takes to the song's beat grid and mixes sound.
Usage: py previs/build_v06_proof.py <out.mp4>"""
import json, re, subprocess, sys
from pathlib import Path
import numpy as np

P = Path(__file__).resolve().parents[1]
SONG, STEMS, OUT = P / "audio/music__20261219_140800.mp3", P / "audio/stems/htdemucs/music__20261219_140800", Path(sys.argv[1])
FPS, SR, B = 24, 48000, 60 / 132
T1, SONG_IN = 1.50, 3.60            # Cole's line starts; Haru's count-in starts
D = SONG_IN + 6 * B                 # drop
KILL_CLIP, KILL_AT = "v06/s12_t1", 0.52   # take, and the second in it when the blades meet the alien
KILL = D + 36 * B
# id, clip, in-point, timeline start, native sound gain, crop (zoom, centre x, centre y), label
S = [("S00", "v06/s00_t1", 0.30, 0.0, 1.0, (1.2, 1, .8), "Alien wrecks the hangar"),
     ("S01", "v06/s01_t1", 0.0, T1, 1.0, (1, .5, .5), "Cole: You've got to be kidding me"),
     # her own voice at normal speed; words sit 2 beats apart in the take, cut to one per beat with a punch-in each time
     ("S02a", "v06/s02_t1", 0.10, SONG_IN, 1.0, (1, .5, .5), "Haru: Ready?"),
     ("S02b", "v06/s02_t1", 0.86, SONG_IN + 2 * B, 1.0, (1.15, .5, .35), "Haru: Five"),
     ("S02c", "v06/s02_t1", 1.76, SONG_IN + 3 * B, 1.0, (1.35, .48, .3), "Haru: Six"),
     ("S02d", "v06/s02_t1", 2.66, SONG_IN + 4 * B, 1.0, (1.6, .46, .25), "Haru: Seven"),
     ("S02e", "v06/s02_t1", 3.56, SONG_IN + 5 * B, 1.0, (1, .5, .5), "Haru: Eight"),
     ("S03a", "v06/s03_t2", 1.30, D, 0.5, (1.5, .15, .45), "Penguin-hands hip wiggle"),
     ("S04a", "v06/s04a_t2", 2.55, D + 3 * B, 0.7, (1.2, .75, .3), "Cole, Haru and mech dance together"),
     ("S04b", "v06/s04_t1", 1.45, D + 6 * B, 1.0, (1.5, 1, .55), "Mech's hip hits the alien"),
     ("S05", "v05/s05_t1", 0.35, D + 8 * B, 0.8, (1, .5, .5), "Alien skids away"),
     ("S03b", "v06/s03_t1", 3.05, D + 10 * B, 0.4, (1, .5, .5), "Flower pose"),
     ("S06", "v04/s06_t1", 0.55, D + 12 * B, 0.5, (1, .5, .5), "Cole and Haru spin"),
     ("S07", "v06/s07_t1", 0.95, D + 14 * B, 0.9, (1.22, 1, .6), "Mech spins and backhands"),
     ("S08", "v06/s08_t1", 0.40, D + 17 * B, 0.9, (1.1, .5, .6), "Alien crashes down"),
     ("S08b", "v06/s08b_t1", 0.45, D + 19.5 * B, 1.0, (1, .5, .5), "Alien spots Cole and climbs"),
     ("S09", "v05/s09_t1", 0.25, D + 24 * B, 1.0, (1, .5, .5), "Alien attacks Cole's window"),
     ("S10", "v05/s10_t1", 0.35, D + 27.5 * B, 0.6, (1, .5, .5), "Cole and Haru cross arms"),
     ("S11", "v05/s11_t1", 1.35, D + 30.5 * B, 1.0, (1, .5, .5), "Mech crosses arms, blades out"),
     ("S11b", "v06/s11b_t1", 0.85, D + 32.5 * B, 1.0, (1, .5, .5), "Alien leaps off the window at the mech"),
     ("S12", KILL_CLIP, KILL_AT - 1 * B, D + 35 * B, 1.0, (1.15, .85, .7), "Blades cut the alien apart"),
     ("S13", "v05/s13_t1", 0.45, KILL + 1.10, 1.0, (1, .5, .5), "Alien halves on the floor")]
END = KILL + 1.10 + 2.0
SOFT = {"S00", "S05", "S07", "S08", "S08b", "S11", "S11b", "S12", "S13"}      # 480p drafts
# song seconds, timeline start, length: "pop it left...", "spin it", "watch the monsters go / strike the pose"
MUSIC = [(24 * B, D, 12 * B), (40 * B, D + 12 * B, 8 * B), (52 * B, D + 20 * B, 16 * B - 0.40)]

if __name__ == "__main__":
    fr = [round(s[3] * FPS) for s in S] + [round(END * FPS)]
    inp, flt = [], []
    for i, (sid, c, ss, _, _, (zm, cx, cy), _) in enumerate(S):
        n = fr[i + 1] - fr[i]
        inp += ["-ss", f"{ss:.4f}", "-i", str(P / f"videos_480p/{c}.mp4")]
        extra = ",unsharp=5:5:0.5" if sid in SOFT else ""
        jolt = ""
        if sid == "S12":        # impact jolt when the blades land
            a = f"if(gte(t,{B:.3f}),exp(-6*(t-{B:.3f})),0)"; jolt = f"+44*{a}*sin(70*t)"
        w, h = round(640 * zm) * 2, round(360 * zm) * 2
        crop = f",crop=1280:720:x='(iw-ow)*{cx}{jolt}':y='(ih-oh)*{cy}'" if zm > 1 else ""
        flt.append(f"[{i}:v]fps={FPS},setpts=PTS-STARTPTS,scale={w}:{h}:flags=lanczos{crop}{extra},setsar=1,trim=end_frame={n},setpts=PTS-STARTPTS,format=yuv420p[v{i}]")
    flt.append("".join(f"[v{i}]" for i in range(len(S))) + f"concat=n={len(S)}:v=1[v]")
    tmpv, tmpa = OUT.with_suffix(".v.mp4"), OUT.with_suffix(".pre.wav")
    subprocess.run(["ffmpeg", "-v", "error", "-y", *inp, "-filter_complex", ";".join(flt), "-map", "[v]", "-c:v", "libx264", "-crf", "17", "-preset", "fast", str(tmpv)], check=True)

    def pcm(f, ss, d):
        r = subprocess.run(["ffmpeg", "-v", "error", "-ss", f"{ss:.4f}", "-i", str(f), "-t", f"{d:.4f}", "-vn", "-ar", str(SR), "-ac", "2", "-f", "s16le", "-"], capture_output=True, check=True).stdout
        return np.frombuffer(r, np.int16).reshape(-1, 2) / 32768
    N = round(fr[-1] / FPS * SR); mus, fx = np.zeros((N, 2)), np.zeros((N, 2))
    def put(buf, x, t, g, fade=0.012):
        k = min(len(x), int(fade * SR)); x = x.copy(); r = np.linspace(0, 1, k)[:, None]; x[:k] *= r; x[-k:] *= r[::-1]
        i = round(t * SR); x = x[:N - i]; buf[i:i + len(x)] += x * g
    for ss, t, d in MUSIC: put(mus, pcm(SONG, ss, d + 0.012), t, 1.0)
    for st in ("drums", "bass", "other"): put(mus, pcm(STEMS / f"{st}.wav", 2 * B, 6 * B), SONG_IN, 0.8)       # sung count removed: Haru counts herself
    dr = pcm(STEMS / "drums.wav", 26 * B, 6 * B); put(mus, dr * np.linspace(0.25, 0.8, len(dr))[:, None], SONG_IN, 0.8)
    t = np.arange(N) / SR
    env = np.where(t < D, 0.5, 0.62)
    env = np.where((t > D + 20 * B) & (t < D + 27.5 * B), 0.45, env)     # the window attack sits above the song
    env = np.convolve(np.pad(env, 480, mode="edge"), np.ones(961) / 961, "valid")
    for i, (_, c, s0, st, g, _, _) in enumerate(S):
        if g: put(fx, pcm(P / f"videos_480p/{c}.mp4", s0, fr[i + 1] / FPS - st), st, g)
    fx *= np.where((t > KILL - 0.40) & (t < KILL - 0.03), 0.12, 1.0)[:, None]     # everything sucks out just before the cut lands
    boom = np.sin(2 * np.pi * np.cumsum(38 + 45 * np.exp(-12 * np.arange(int(0.9 * SR)) / SR)) / SR) * np.exp(-4.5 * np.arange(int(0.9 * SR)) / SR)
    put(fx, np.stack([boom, boom], 1), KILL, 0.7, 0.002)
    mix = (mus * env[:, None] + fx) * np.clip((END - t) / 0.35, 0, 1)[:, None]; mix *= 0.89 / max(0.89, np.abs(mix).max())
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-f", "s16le", "-ar", str(SR), "-ac", "2", "-i", "-", str(tmpa)], input=(mix * 32767).astype(np.int16).tobytes(), check=True)
    ln = "loudnorm=I=-14:TP=-1.5:LRA=11"
    m = json.loads(re.search(r"\{[^{}]*input_i[^{}]*\}", subprocess.run(["ffmpeg", "-hide_banner", "-i", str(tmpa), "-af", ln + ":print_format=json", "-f", "null", "-"], capture_output=True, text=True).stderr)[0])
    ln += f":measured_I={m['input_i']}:measured_TP={m['input_tp']}:measured_LRA={m['input_lra']}:measured_thresh={m['input_thresh']}:offset={m['target_offset']}:linear=true"
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", str(tmpv), "-i", str(tmpa), "-c:v", "copy", "-af", ln, "-ar", str(SR), "-c:a", "aac", "-b:a", "256k", "-movflags", "+faststart", str(OUT)], check=True)
    tmpv.unlink(); tmpa.unlink()
    print("cuts", [round(f / FPS, 2) for f in fr], "kill", round(KILL, 2))
