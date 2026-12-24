# automatic checks on a finished film: py qa.py <film folder> <film.mp4>. Writes build/qa_*.jpg frame sheets for the eye check.
import sys, pathlib, re, difflib, subprocess, json
import numpy as np
from concurrent.futures import ThreadPoolExecutor
R, F = pathlib.Path(sys.argv[1]), sys.argv[2]; bad = []; S = json.loads((R/'build/scenes.json').read_text())
def ff(*a): return subprocess.run(['ffmpeg', '-hide_banner', '-threads', '3', *a], capture_output=True, text=True, encoding='utf-8', errors='replace').stderr
def speech():
    from faster_whisper import WhisperModel
    raw = subprocess.run(['ffmpeg', '-v', 'error', '-i', F, '-f', 'f32le', '-ac', '1', '-ar', '16000', '-'], capture_output=True, check=True).stdout
    got = ' '.join(s.text for s in WhisperModel('small.en', compute_type='int8', cpu_threads=4).transcribe(np.frombuffer(raw, np.float32))[0])
    norm = lambda s: re.sub(r"[^a-z0-9\s]", "", s.lower().replace('-', ' ')).split()
    a, b = norm((R/'script.txt').read_text(encoding='utf-8')), norm(got); m = difflib.SequenceMatcher(None, a, b, autojunk=False)
    for op, i, j, k, l in m.get_opcodes():
        if op != 'equal': print('  heard', b[k:l], 'for', a[i:j])
    return m.ratio()
def sheet(k):
    part = S[k*6:k*6+6]; sel = '+'.join(f"eq(n,{round((s['t']+s['d']*p)*24)})" for s in part for p in (.12, .5, .9))
    ff('-y', '-i', F, '-vf', f"select='{sel}',scale=600:-1,tile=3x6", '-frames:v', '1', '-q:v', '3', str(R/f'build/qa_{k+1}.jpg'))
with ThreadPoolExecutor(4) as e:
    a = e.submit(speech); b = e.submit(ff, '-i', F, '-vf', 'scale=480:-1,freezedetect=n=0.0006:d=1.2,blackdetect=d=0.2:pix_th=0.05', '-an', '-f', 'null', '-')
    c = e.submit(ff, '-i', F, '-vn', '-af', 'ebur128=peak=true', '-f', 'null', '-'); list(e.map(sheet, range(-(-len(S)//6)))); sim, vid, aud = a.result(), b.result(), c.result()
fr = re.findall(r'freeze_start: ([\d.]+)', vid); bl = re.findall(r'black_start:([\d.]+)', vid)
lufs = float(re.findall(r'I:\s+(-?[\d.]+) LUFS', aud)[-1]); pk = float(re.findall(r'Peak:\s+(-?[\d.]+) dBFS', aud)[-1])
if sim < .95: bad.append(f'narration match {sim:.2f}')
if fr: bad.append(f'freeze at {fr}')
if [x for x in bl if float(x) > .5 and float(x) < S[-1]['t']]: bad.append(f'black at {bl}')
if not -17 < lufs < -12.5: bad.append(f'loudness {lufs}')
if pk > -0.5: bad.append(f'peak {pk}')
print('PASS' if not bad else 'FAIL', bad, f'speech {sim:.2f}, {lufs} LUFS, peak {pk} dB, freezes {len(fr)}, black {bl}')
sys.exit(bool(bad))
