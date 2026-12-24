# Builds one order's film from its folder: py build.py <film folder> <out.mp4>
# A scene without a clip shows its painting (stills/shotNN.png) with a slow camera move.
# Needs film.json, clips/shotNN.mp4, audio/voNN.mp3, audio/lengths.json (voice_check.py), audio/music.mp3.
# Scene lengths come from the measured voice lines, so nothing is timed by hand. Based on christmas_gift_test/assemble.py.
import subprocess, sys, pathlib, json
from concurrent.futures import ThreadPoolExecutor
from PIL import Image
R = pathlib.Path(sys.argv[1]); out = sys.argv[2]; T = R/'build'; T.mkdir(exist_ok=True)
J = json.loads((R/'film.json').read_text(encoding='utf-8')); V = json.loads((R/'audio/lengths.json').read_text()); FPS = 24
def run(*a): subprocess.run(['ffmpeg', '-v', 'error', '-y', *map(str, a)], check=True)
def dur(f): return float(subprocess.run(['ffprobe', '-v', 'error', '-show_entries', 'format=duration', '-of', 'csv=p=0', str(f)], capture_output=True, text=True, check=True).stdout)
N = len(V); S = []; t = 0
for i in range(N):
    o = J['shots'].get(str(i+1), {}); lead = o.get('lead', .25); d = round((lead + V[i]['end'] + o.get('tail', .3)) * FPS) / FPS
    S.append({'t': t, 'd': d, 'lead': lead, 'x': o.get('dissolve', 0), 'z': o.get('zoom', [1, 1.04 if (R/f'clips/shot{i+1:02}.mp4').exists() else 1.14, .5, .45]), 'skip': o.get('skip', 0)}); t += d
total = t
def seg(i):
    s = S[i]; f = R/f'clips/shot{i+1:02}.mp4'; need = s['d'] + s['x']; still = not f.exists(); have = need if still else dur(f) - s['skip'] - .05
    k = max(1, need/have); assert k < 1.3, f'shot {i+1}: clip {have:.1f}s is too short for a {need:.1f}s scene'
    n = round(need*FPS) + 6; z0, z1, fx, fy = s['z']  # spare frames: xfade stops the film if a clip is one frame short
    src = ['-loop', 1, '-framerate', FPS, '-i', R/f'stills/shot{i+1:02}.png'] if still else ['-ss', s['skip'], '-threads', 2, '-i', f]
    run(*src, '-an', '-vf', f"setpts=(PTS-STARTPTS)*{k},framerate={FPS},tpad=stop_mode=clone:stop_duration=1,scale=3840:2160:force_original_aspect_ratio=increase,crop=3840:2160,zoompan=z='{z0}+{z1-z0}*on/{n}':x='(iw-iw/zoom)*{fx}':y='(ih-ih/zoom)*{fy}':d=1:s=1920x1080:fps={FPS},setsar=1,format=yuv420p",
        '-frames:v', n, '-c:v', 'libx264', '-crf', 14, '-preset', 'veryfast', '-threads', 2, T/f'{i}.mp4'); return round(k, 2)
with ThreadPoolExecutor(4) as e: slow = list(e.map(seg, range(N)))
inp, fc, last = [], [], '0:v'
for i in range(N): inp += ['-i', T/f'{i}.mp4']
for i in range(1, N):
    x = S[i-1]['x'] or 1/FPS   # one frame = a hard cut
    fc.append(f"[{last}][{i}:v]xfade=transition=fade:duration={x:.4f}:offset={S[i]['t']-(0 if S[i-1]['x'] else x):.4f}[x{i}]"); last = f'x{i}'
esc = lambda s: s.replace('\\', '\\\\').replace("'", '\u2019').replace(':', '\\:').replace('%', '\\%').replace(',', '\\,')
def txt(s, size, y, a, b, cx=.5, look='fontcolor=0xFFF1CF:shadowcolor=black@0.55:shadowx=3:shadowy=3'): return (f"drawtext=fontfile='C\\:/Windows/Fonts/palai.ttf':{look}:text='{esc(s)}':fontsize={size}"
    f":x=w*{cx}-tw/2:y={y}:alpha='clip(min((t-{a:.2f})/0.8,({b:.2f}-t)/0.6),0,1)'")
e = S[-1]['t'] + J['end_at']; tx = J.get('title_x', .5); ex = J.get('end_x')
# end_x: closing title in dark ink on two lines in an empty pale area, instead of across the top. end_box puts a pale panel behind it when the area is busy
end = [txt(w, 84, 210 + 105*k, e, total+9, ex, 'fontcolor=0x3A2A20' + (':box=1:boxcolor=0xF6EBD8@0.85:boxborderw=22' if J.get('end_box') else '')) for k, w in enumerate(J['end'].split(' ', 1))] if ex else [txt(J['end'], 120, 90, e, total+9)]
# soft shade behind the closing title, so it reads over any picture
g = Image.new('L', (1, 420)); g.putdata([round((0 if ex else 190)*min(1, 2*(1-y/420))) for y in range(420)]); sh = Image.new('RGBA', (1920, 420), (25, 15, 25, 0)); sh.putalpha(g.resize((1920, 420))); sh.save(T/'shade.png')
inp += ['-loop', 1, '-framerate', FPS, '-t', total, '-i', T/'shade.png']
fc.append(f"[{N}:v]fade=in:st={e:.2f}:d=0.8:alpha=1[sh];[{last}][sh]overlay=0:0:shortest=0[xs]"); last = 'xs'
fc.append(f"[{last}]" + ','.join([txt(J['title'], 120, 90, .5, S[0]['d']-.1, tx), txt(J['subtitle'], 60, 235, 1, S[0]['d']-.1, tx), *end,
    f"fade=in:st=0:d=0.6,fade=out:st={total-1:.2f}:d=1,format=yuv420p[v]"]))
for i in range(N):
    inp += ['-i', R/f'audio/vo{i+1:02}.mp3']; fc.append(f"[{N+1+i}:a]aformat=sample_rates=48000:channel_layouts=stereo,adelay={round((S[i]['t']+S[i]['lead'])*1000)}:all=1[n{i}]")
inp += ['-i', R/'audio/music.mp3']
fc.append(''.join(f'[n{i}]' for i in range(N)) + f"amix={N}:normalize=0,loudnorm=I=-17:TP=-2,aresample=48000,apad,atrim=0:{total},asplit[vo][key]")
fc.append(f"[{2*N+1}:a]aformat=sample_rates=48000:channel_layouts=stereo,volume=-5dB,apad,atrim=0:{total}[m]")
fc.append("[m][key]sidechaincompress=threshold=0.03:ratio=5:attack=60:release=600[md]")
fc.append(f"[vo][md]amix=2:normalize=0,alimiter=limit=0.84,afade=out:st={total-1.6:.2f}:d=1.6[a]")
run(*inp, '-filter_complex', ';'.join(fc), '-map', '[v]', '-map', '[a]', '-t', total, '-c:v', 'libx264', '-crf', 17, '-preset', 'veryfast', '-c:a', 'aac', '-b:a', '256k', '-movflags', '+faststart', out)
v = float(subprocess.run(['ffprobe', '-v', 'error', '-select_streams', 'v', '-show_entries', 'stream=duration', '-of', 'csv=p=0', out], capture_output=True, text=True).stdout)
assert abs(v - total) < .1, f'picture is {v}s, expected {total}s'
(T/'scenes.json').write_text(json.dumps(S))
# titles are drawn after the scene check, so they get their own sheet for the critic: opening, closing
run('-ss', 2.5, '-i', out, '-ss', total-2, '-i', out, '-filter_complex', '[0:v]scale=900:-1[a];[1:v]scale=900:-1[b];[a][b]vstack=2', '-frames:v', 1, '-update', 1, T/'titles.jpg'); print('total', round(total, 1), 'slowed', slow)
