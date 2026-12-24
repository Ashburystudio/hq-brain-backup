"""THE FIFTH GEAR v05 proof: cuts v05 (and three kept v04) takes to the song's beat grid and mixes sound.
Usage: py previs/build_v05_proof.py <out.mp4>"""
import json, re, subprocess, sys
from pathlib import Path
import numpy as np

P = Path(__file__).resolve().parents[1]
SONG, STEMS, OUT = P / "audio/music__20261219_140800.mp3", P / "audio/stems/htdemucs/music__20261219_140800", Path(sys.argv[1])
FPS, SR, B = 24, 48000, 60 / 132
SONG_IN = 1.99                      # song starts under the end of Cole's line
D = SONG_IN + 8 * B                 # drop
KILL_CLIP, KILL_AT = "v05/s12_t2", 0.98   # take, and the second in it when the blades meet the alien
KILL = D + 28 * B
# id, clip, in-point, timeline start, native sound gain, slow-down, label
S = [("S01", "v05/s01_t1", 0.90, 0.0, 1.0, 1, "Cole: You've got to be kidding me"),
     ("S02", "v05/s02_t1", 0.0, 2.60, 0.0, 1.3, "Hologram counts in"),      # slowed so her lips match the sung count
     ("S03", "v05/s03_t2", 0.95, D, 0.5, 1, "Cole and hologram dance"),
     ("S04", "v04/s04_t1", 0.38, D + 3 * B, 0.9, 1, "Mech hip pop"),
     ("S05", "v05/s05_t1", 0.35, D + 6 * B, 0.8, 1, "Alien skids away"),
     ("S06", "v04/s06_t1", 0.55, D + 8 * B, 0.5, 1, "Cole and hologram spin"),
     ("S07", "v05/s07_t1", 0.17, D + 11 * B, 0.9, 1, "Mech spins and backhands"),
     ("S08", "v04/s08_t1", 0.55, D + 14 * B, 0.8, 1, "Alien flies"),
     ("S09", "v05/s09_t1", 0.25, D + 16 * B, 1.0, 1, "Alien attacks Cole's window"),
     ("S10", "v05/s10_t1", 0.0, D + 20.5 * B, 0.6, 1, "Cole and hologram cross arms"),
     ("S11", "v05/s11_t1", 1.35, D + 24 * B, 1.0, 1, "Mech crosses arms, blades out"),
     ("S12", KILL_CLIP, KILL_AT - 1.5 * B, D + 26.5 * B, 1.0, 1, "Blades cut the alien apart"),
     ("S13", "v05/s13_t1", 0.45, KILL + 0.75, 1.0, 1, "Alien halves on the floor")]
END = KILL + 0.75 + 2.5
HITS = [D + 4 * B, D + 13 * B]
# song seconds, timeline start, length: count-in, "pop it left", "spin it", "watch the monsters go / strike the pose"
MUSIC = [(0.0, SONG_IN, 8 * B), (24 * B, D, 8 * B), (40 * B, D + 8 * B, 8 * B), (52 * B, D + 16 * B, 12 * B - 0.40)]

if __name__ == "__main__":
    fr = [round(s[3] * FPS) for s in S] + [round(END * FPS)]
    inp, flt = [], []
    for i, (sid, c, ss, _, _, slow, _) in enumerate(S):
        n = fr[i + 1] - fr[i]
        inp += ["-ss", f"{ss:.4f}", "-i", str(P / f"videos_480p/{c}.mp4")]
        extra = ",unsharp=5:5:0.5" if sid in ("S04", "S05", "S07", "S08", "S11", "S12", "S13") else ""
        if sid == "S12":        # locked camera in the take: add a push-in feel and the impact jolt
            k = 1.5 * B; a = f"if(gte(t,{k:.3f}),exp(-6*(t-{k:.3f})),0)"
            extra += f",scale=1472:-2,crop=1280:720:x='(iw-ow)/2+44*{a}*sin(70*t)':y='(ih-oh)/2+26*{a}*cos(83*t)'"
        pre = f"setpts={slow}*(PTS-STARTPTS),minterpolate=fps={FPS}:mi_mode=mci" if slow != 1 else f"fps={FPS},setpts=PTS-STARTPTS"
        flt.append(f"[{i}:v]{pre},scale=1280:720:flags=lanczos{extra},setsar=1,trim=end_frame={n},setpts=PTS-STARTPTS,format=yuv420p[v{i}]")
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
    dr = pcm(STEMS / "drums.wav", 26 * B, 6 * B); put(mus, dr * np.linspace(0.25, 0.8, len(dr))[:, None], SONG_IN + 2 * B, 1.0)  # drums rise under the bare count-in
    t = np.arange(N) / SR
    env = np.where(t < D, 0.72, 0.62)
    env = np.where((t > D + 16 * B) & (t < D + 20.5 * B), 0.45, env)     # the window attack sits above the song
    for h in HITS: env = np.where((t > h - 0.12) & (t < h + 0.10), env * 0.6, env)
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
