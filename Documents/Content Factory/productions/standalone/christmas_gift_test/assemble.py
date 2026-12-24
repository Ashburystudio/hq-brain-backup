# Builds the film from clips/ + audio/. Usage: py assemble.py out.mp4
import subprocess, sys, pathlib
from concurrent.futures import ThreadPoolExecutor
R = pathlib.Path(__file__).parent; T = R / 'build'; T.mkdir(exist_ok=True)
FPS = 24
# clip, seconds on screen, clip seconds used, zoom start, zoom end, focus x, focus y, dissolve into next
S = [
 ('shot01', 5.6, 5.0, 1.00, 1.05, .65, .50, .6),
 ('shot02', 5.2, 5.0, 1.00, 1.00, .50, .50, 0),
 ('shot03', 3.1, 3.1, 1.35, 1.42, .50, .25, 0),
 ('shot04', 5.6, 5.6, 1.00, 1.05, .55, .45, 0),
 ('shot05', 5.3, 5.0, 1.10, 1.16, .55, .40, .6),
 ('shot06', 6.4, 5.0, 1.00, 1.00, .50, .50, 0),
 ('shot07', 6.5, 5.0, 1.00, 1.00, .50, .50, .4),
 ('shot08', 7.8, 7.8, 1.00, 1.05, .45, .60, .4),
 ('shot09', 4.1, 3.65, 1.00, 1.00, .50, .50, .4),
 ('shot10', 5.0, 5.0, 1.00, 1.00, .50, .50, .6),
 ('shot11', 6.6, 6.6, 1.00, 1.06, .50, .45, .5),
 ('shot12', 3.6, 3.6, 1.00, 1.03, .50, .40, .8),
 ('shot01', 4.6, 4.6, 1.00, 1.00, .50, .50, 0),
]
SKIP = {'shot03': 1.9}  # start late so it ends on Kaye's smile
WARP = {'shot07': (2.8, 4.5)}  # clip second 2.8 plays at scene second 4.5: a longer pout, then the laugh lands on "And..."
# narration: start inside its scene; line 6 runs over the cut so "big baby" lands on the pout
VO = [.6, .3, .3, .3, .2, .0, 1.5, .1, .3, .3, .4, .9]
def run(*a): subprocess.run(['ffmpeg', '-v', 'error', '-y', *map(str, a)], check=True)
starts, t = [], 0
for s in S: starts.append(t); t += s[1]
total = t
def seg(i):
    c, d, use, z0, z1, fx, fy, x = S[i]; n = round((d + x) * FPS) + 6  # spare frames: xfade stops the film if a clip is one frame short
    a, b = WARP.get(c, (0, 0))
    pts = f"if(lt(T,{a}),T*{b/a},{b}+(T-{a})*{(d+x-b)/(use-a)})/TB" if a else f"(PTS-STARTPTS)*{d/use}"
    f = f"setpts='{pts}',framerate={FPS},tpad=stop_mode=clone:stop_duration=2"
    if z1 > 1: f += f",scale=3840:-2,zoompan=z='{z0}+{z1-z0}*on/{n}':x='(iw-iw/zoom)*{fx}':y='(ih-ih/zoom)*{fy}':d=1:s=1920x1080:fps={FPS}"
    run('-ss', SKIP.get(c, 0), '-threads', 2, '-i', R/f'clips/{c}.mp4', '-an', '-vf', f + ',setsar=1,format=yuv420p', '-frames:v', n, '-c:v', 'libx264', '-crf', 14, '-preset', 'veryfast', '-threads', 2, T/f'{i}.mp4')
with ThreadPoolExecutor(4) as e: list(e.map(seg, range(len(S))))
inp, fc, last = [], [], '0:v'
for i in range(len(S)): inp += ['-i', T/f'{i}.mp4']
for i in range(1, len(S)):
    x = S[i-1][7] or 1/FPS   # one frame = a hard cut
    fc.append(f"[{last}][{i}:v]xfade=transition=fade:duration={x:.4f}:offset={starts[i]-(0 if S[i-1][7] else x):.4f}[x{i}]"); last = f'x{i}'
F = "fontfile='C\\:/Windows/Fonts/%s':fontcolor=0xFFF1CF:shadowcolor=black@0.55:shadowx=3:shadowy=3"
def txt(font, s, size, x, y, a, b):
    return f"drawtext={F%font}:text='{s}':fontsize={size}:x={x}:y={y}:alpha='clip(min((t-{a})/0.8,({b}-t)/0.6),0,1)'"
e = starts[-1]
fc.append(f"[{last}]" + ','.join([
 txt('palai.ttf', 'Robert & Kaye', 120, '(w-tw)/2', 110, .7, 5.4), txt('palai.ttf', 'Our Christmas Story', 60, '(w-tw)/2', 260, 1.3, 5.4),
 txt('palai.ttf', 'Merry Christmas', 140, '(w-tw)/2', 130, e+.7, total+9),
 f"fade=in:st=0:d=0.8,fade=out:st={total-1:.2f}:d=1,format=yuv420p[v]"]))
k = len(S)
for i, o in enumerate(VO):
    inp += ['-i', R/f'audio/vo{i+1:02}.mp3']; ms = round((starts[i]+o)*1000)
    fc.append(f"[{k+i}:a]aformat=sample_rates=48000:channel_layouts=stereo,adelay={ms}:all=1[n{i}]")
inp += ['-i', R/'audio/music.mp3']
fc.append(''.join(f'[n{i}]' for i in range(12)) + f"amix=12:normalize=0,loudnorm=I=-17:TP=-2,aresample=48000,apad,atrim=0:{total},asplit[vo][key]")
fc.append(f"[{k+12}:a]aformat=sample_rates=48000:channel_layouts=stereo,adelay=1700:all=1,volume=-5dB,apad,atrim=0:{total}[m]")
fc.append("[m][key]sidechaincompress=threshold=0.03:ratio=5:attack=60:release=600[md]")
fc.append(f"[vo][md]amix=2:normalize=0,alimiter=limit=0.84,afade=out:st={total-1.2:.2f}:d=1.2[a]")
run(*inp, '-filter_complex', ';'.join(fc), '-map', '[v]', '-map', '[a]', '-t', total, '-c:v', 'libx264', '-crf', 17, '-preset', 'medium', '-c:a', 'aac', '-b:a', '256k', '-movflags', '+faststart', sys.argv[1])
v = float(subprocess.run(['ffprobe', '-v', 'error', '-select_streams', 'v', '-show_entries', 'stream=duration', '-of', 'csv=p=0', sys.argv[1]], capture_output=True, text=True).stdout)
assert abs(v - total) < .1, f'picture is {v}s, expected {total}s'
print('total', total, 'starts', [round(s, 2) for s in starts])
