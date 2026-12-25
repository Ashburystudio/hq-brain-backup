"""THE FIFTH GEAR v08 proof: the song plays once, uncut; every shot is placed on its lyrics and hits, and mixes sound.
Usage: py previs/build_v08_proof.py <out.mp4>"""
import json, re, subprocess, sys
from pathlib import Path
import numpy as np
from PIL import Image, ImageDraw, ImageFont

P = Path(__file__).resolve().parents[1]
SONG, STEMS, OUT = P / "audio/music__20261219_140800.mp3", P / "audio/stems/htdemucs/music__20261219_140800", Path(sys.argv[1]).resolve()
FPS, SR, B = 24, 48000, 60 / 132
F1, F2 = (ImageFont.truetype("C:/Windows/Fonts/bahnschrift.ttf", n) for n in (28, 38))
T1, SONG_IN = 1.50, 3.60            # Cole's line starts; Haru's count-in starts
KILL_CLIP, KILL_AT = "v06/s12_t1", 0.52   # take, and the second in it when the blades meet the alien
KILL_BEAT = 73                      # last drum hit before the song drops into its quiet breakdown
def at(b): return SONG_IN + .03 + b * B   # timeline second of a song beat
KILL = at(KILL_BEAT)
# id, clip, in-point, timeline start, native sound gain, crop (zoom, centre x, centre y), label
S = [("S00", "v06/s00_t1", 0.30, 0.0, 1.0, (1.2, 1, .8), "Alien wrecks the hangar"),
     ("S01", "v06/s01_t1", 0.0, T1, 1.0, (1, .5, .5), "Cole: You've got to be kidding me"),
     # picture of each word is laid on the song's own sung word, at normal speed
     ("S02a", "v06/s02_t1", 0.0, SONG_IN + .26, 0.0, (1, .5, .5), "Haru: Ready?"),
     ("S02b", "v06/s02_t1", 0.62, SONG_IN + 1.10, 0.0, (1.15, .5, .35), "Haru: Five"),
     ("S02c", "v06/s02_t1", 1.78, SONG_IN + 2.24, 0.0, (1.35, .48, .3), "Haru: Six"),
     ("S02d", "v06/s02_t1", 2.68, SONG_IN + 2.70, 0.0, (1.6, .46, .25), "Haru: Seven"),
     ("S02e", "v06/s02_t1", 3.54, SONG_IN + 3.16, 0.0, (1, .5, .5), "Haru: Eight"),
     ("S03a", "v06/s03_t2", 1.00, at(8), 0.4, (1.3, .2, .45), "Bling-bling heartbeat: wiggle"),
     ("S04m", "v06/s04a_t2", 0.0, at(14.5), 0.6, (1.9, .72, .28), "BOOM: mech wakes up"),
     ("S04a", "v06/s04a_t2", 1.14, at(17), 0.6, (1.2, .75, .3), "Sugar-sugar pilot: all three dance"),
     ("S00b", "v06/s00_t1", 1.80, at(22.5), 0.9, (1.2, 1, .8), "Sweep the room: alien rampage"),
     ("S04p", "v08/s04_t1", 0.05, at(25), 0.6, (1, .5, .5), "Pop it left"),
     ("S04r", "v08/s04_t1", 1.55, at(27), 0.6, (1, .5, .5), "Pop it right"),
     ("S04b", "v06/s04_t1", 1.83 - .5 * B, at(28.5), 1.0, (1.5, 1, .55), "Sparkle: mech's hip hits the alien"),
     ("S05", "v05/s05_t1", 0.35, at(30), 0.8, (1, .5, .5), "In the night: alien skids away"),
     ("S05s", "v08/s05_t2", 1.00, at(32), 0.4, (1, .5, .5), "Shimmy like a superstar"),
     ("S03b", "v06/s03_t1", 2.86, at(37.5), 0.4, (1.4, .15, .25), "Shine so bright: flower pose"),
     ("S06", "v04/s06_t1", 0.35, at(40), 0.5, (1, .5, .5), "Spin it like a cutie"),
     ("S07", "v06/s07_t1", 1.67 - 3 * B, at(43), 0.9, (1.22, 1, .6), "Oh-oh: mech's backhand lands"),
     ("S07k", "v08/s07_t1", 0.0, at(47.75), 0.4, (1, .5, .5), "Give a little kiss"),
     ("S07f", "v08/s07_t1", 2.30, at(51.5), 0.4, (1.7, .2, .2), "Cole dies inside"),
     ("S08", "v08/s08_t1", 0.0, at(53), 1.0, (1, .5, .5), "Watch the monsters go: crash"),
     ("S08b", "v08/s08b_t1", 1.05, at(54.75), 1.0, (1, .5, .5), "Alien charges and leaps to the control room"),
     ("S09", "v08/s09_t1", 0.10, at(56.75), 1.0, (1, .5, .5), "Alien slams the glass"),
     ("S09f", "v08/s09_t1", 3.42, at(58.25), 1.0, (1, .5, .5), "Its face at the glass"),
     ("S10", "v08/s10_t1", 1.38 - 1.75 * B, at(59.25), 1.0, (1, .5, .5), "Strike the pose... X lands on One"),
     ("S10b", "v08/s10b_t1", 0.25, at(62), 1.0, (1, .5, .5), "Two: full sync 99.4%"),
     ("S10c", "v08/s10b_t1", 3.2, at(63.25), 1.0, (1, .5, .5), "Cole locked in, eyes"),
     ("S11", "v05/s11_t1", 1.60, at(64), 1.0, (1, .5, .5), "Three: blades out"),
     ("S11b", "v06/s11b_t1", 0.55, at(65.5), 1.0, (1, .5, .5), "Fifth Gear magic: alien leaps"),
     ("S12a", "v07/s12a_t1", 0.60, at(70), 1.0, (1.1, .6, .3), "Dance with me: Cole slashes"),
     ("S12", KILL_CLIP, KILL_AT - 1 * B, at(72), 1.0, (1.15, .85, .7), "Mech makes the same slash"),
     ("S13", "v07/s13_t1", 0.45, KILL + 1.10, 1.0, (1, .5, .5), "Alien halves on the floor")]
END = KILL + 1.10 + 2.0
SOFT = {"S00", "S00b", "S05", "S07", "S08", "S08b", "S10", "S11", "S11b", "S12", "S13"}      # 480p drafts
RED_HANGAR = {"S00", "S00b", "S05", "S07", "S11", "S11b", "S12"}         # v07 and v08 takes are already lit red
RED_BAY = {"S02a", "S02b", "S02c", "S02d", "S02e", "S03a", "S04m", "S04a", "S04b", "S03b", "S06"}
METER = [(at(17), at(22.5), 0, 42), (at(40), at(47.5), 42, 78), (at(59.25), at(62), 78, 90), (at(62), at(64), 90, 99.4)]
HW, HH = 440, 92


def red_cube(path, k_dark, k_bright, n=33, SAT0=.16):
    """3D LUT: pushes neutral greys to emergency red; green bay, cyan blades, purple blood, skin and Haru keep their colour."""
    g = np.linspace(0, 1, n); b, gr, r = np.meshgrid(g, g, g, indexing="ij"); a = np.stack([r, gr, b], -1).reshape(-1, 3)
    hi, lo, y = a.max(1), a.min(1), a.mean(1); sat = (hi - lo) / (hi + 1e-3)
    neutral = np.clip(1 - (sat - SAT0) / .16, 0, 1) * np.clip(1 - (np.minimum(a[:, 0], a[:, 2]) - a[:, 1] - .03) / .06, 0, 1)
    u = np.clip((y - .35) / .3, 0, 1); m = (neutral * (k_dark + (k_bright - k_dark) * u * u * (3 - 2 * u)))[:, None]
    red = np.stack([np.minimum(1, y * 1.45 + .03 * np.minimum(1, y * 10)), y * .16, y * .15], 1)
    Path(path).write_text(f"LUT_3D_SIZE {n}\n" + "\n".join("%.5f %.5f %.5f" % tuple(v) for v in a * (1 - m) + red * m))


def meter_frame(t):
    im = Image.new("RGBA", (HW, HH), (0, 0, 0, 0))
    for a, b, p0, p1 in METER:
        if not a <= t < b: continue
        u = min(1, (t - a) / (b - a) / (.35 if p1 > 99 else .8)); p = p0 + (p1 - p0) * u; full = p1 > 99 and u >= 1
        c = (120, 255, 150) if full else (255, 90, 190); d = ImageDraw.Draw(im)
        d.rectangle((0, 0, HW - 1, HH - 1), fill=(8, 8, 14, 165), outline=c + (255,), width=2)
        if full and t - a < 1.0 and int(t * 12) % 2: d.rectangle((0, 0, HW - 1, HH - 1), fill=c + (90,))
        d.text((16, 12), "SYNC LOCKED" if full else "NEURAL SYNC", font=F1, fill=(255, 255, 255, 255))
        d.text((HW - 16, 8), f"{p:.1f}%" if p1 > 99 else f"{p:.0f}%", font=F2, fill=c + (255,), anchor="ra")
        d.rectangle((16, 60, HW - 17, 76), outline=(255, 255, 255, 120)); d.rectangle((18, 62, 18 + (HW - 37) * p / 100, 74), fill=c + (255,))
    return im.tobytes()


if __name__ == "__main__":
    cubes = {"h": OUT.with_name("_red_h.cube"), "b": OUT.with_name("_red_b.cube")}
    red_cube(cubes["h"], .80, .12); red_cube(cubes["b"], .22, .0)
    fr = [round(s[3] * FPS) for s in S] + [round(END * FPS)]
    inp, flt = [], []
    for i, (sid, c, ss, _, _, (zm, cx, cy), _) in enumerate(S):
        n = fr[i + 1] - fr[i]
        inp += ["-ss", f"{ss:.4f}", "-i", str(P / f"videos_480p/{c}.mp4")]
        extra = ",unsharp=5:5:0.5" if sid in SOFT else ""
        jolt = ""
        red = f",lut3d=file={cubes['h' if sid in RED_HANGAR else 'b'].name}" if sid in RED_HANGAR | RED_BAY else ""
        if sid == "S12":        # impact jolt when the blades land
            a = f"if(gte(t,{B:.3f}),exp(-6*(t-{B:.3f})),0)"; jolt = f"+44*{a}*sin(70*t)"
        w, h = round(640 * zm) * 2, round(360 * zm) * 2
        crop = f",crop=1280:720:x='(iw-ow)*{cx}{jolt}':y='(ih-oh)*{cy}'" if zm > 1 else ""
        flt.append(f"[{i}:v]fps={FPS},setpts=PTS-STARTPTS,scale={w}:{h}:flags=lanczos{crop}{extra}{red},setsar=1,trim=end_frame={n},setpts=PTS-STARTPTS,format=yuv420p[v{i}]")
    flt.append("".join(f"[v{i}]" for i in range(len(S))) + f"concat=n={len(S)}:v=1[c];[c][{len(S)}:v]overlay=40:H-h-36:format=auto,format=yuv420p[v]")
    tmpv, tmpa = OUT.with_suffix(".v.mp4"), OUT.with_suffix(".pre.wav")
    inp += ["-f", "rawvideo", "-pix_fmt", "rgba", "-s", f"{HW}x{HH}", "-r", str(FPS), "-i", "-"]
    subprocess.run(["ffmpeg", "-v", "error", "-y", *inp, "-filter_complex", ";".join(flt), "-map", "[v]", "-c:v", "libx264", "-crf", "17", "-preset", "fast", str(tmpv)],
                   input=b"".join(meter_frame(i / FPS) for i in range(fr[-1])), cwd=OUT.parent, check=True)
    for c in cubes.values(): c.unlink()

    def pcm(f, ss, d):
        r = subprocess.run(["ffmpeg", "-v", "error", "-ss", f"{ss:.4f}", "-i", str(f), "-t", f"{d:.4f}", "-vn", "-ar", str(SR), "-ac", "2", "-f", "s16le", "-"], capture_output=True, check=True).stdout
        return np.frombuffer(r, np.int16).reshape(-1, 2) / 32768
    N = round(fr[-1] / FPS * SR); mus, fx = np.zeros((N, 2)), np.zeros((N, 2))
    def put(buf, x, t, g, fade=0.012):
        k = min(len(x), int(fade * SR)); x = x.copy(); r = np.linspace(0, 1, k)[:, None]; x[:k] *= r; x[-k:] *= r[::-1]
        i = round(t * SR); x = x[:N - i]; buf[i:i + len(x)] += x * g
    song = pcm(SONG, 0, END - SONG_IN); put(mus, song, SONG_IN, 1.0, 0.001)      # one piece, never spliced
    t = np.arange(N) / SR
    env = np.interp(t, [0, at(7.5), at(8), at(54), at(55), at(57), at(58), at(73), at(74.5)], [.70, .70, .62, .62, .52, .52, .62, .62, .40])
    for i, (_, c, s0, st, g, _, _) in enumerate(S):
        if g: put(fx, pcm(P / f"videos_480p/{c}.mp4", s0, fr[i + 1] / FPS - st), st, g)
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
