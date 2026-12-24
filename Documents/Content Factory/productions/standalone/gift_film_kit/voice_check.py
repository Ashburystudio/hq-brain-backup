# checks every narration line against script.txt and prints trimmed lengths: py voice_check.py <film folder>
import sys, pathlib, re, difflib, subprocess, json
import numpy as np
from faster_whisper import WhisperModel
R = pathlib.Path(sys.argv[1]); want = R.joinpath('script.txt').read_text(encoding='utf-8').strip().splitlines()
m = WhisperModel('small.en', compute_type='int8'); out = []; norm = lambda s: re.sub(r"[^a-z0-9 ]", "", s.lower().replace('-', ' ')).split()
# decoded by ffmpeg: faster-whisper's own reader breaks with the PyAV installed here
load = lambda f: np.frombuffer(subprocess.run(['ffmpeg', '-v', 'error', '-i', str(f), '-f', 'f32le', '-ac', '1', '-ar', '16000', '-'], capture_output=True, check=True).stdout, np.float32)
for i, w in enumerate(want, 1):
    f = R/f'audio/vo{i:02}.mp3'; ws = [x for s in m.transcribe(load(f), word_timestamps=True)[0] for x in s.words]
    got = ' '.join(x.word.strip() for x in ws); r = difflib.SequenceMatcher(None, norm(w), norm(got)).ratio()
    out.append({'start': round(ws[0].start, 2), 'end': round(ws[-1].end, 2)})
    print(f"{i:2} {'ok ' if r > .85 else 'CHECK'} {r:.2f} speech {ws[0].start:.2f}-{ws[-1].end:.2f} | {got}")
R.joinpath('audio/lengths.json').write_text(json.dumps(out)); print('total speech', round(sum(o['end']-o['start'] for o in out), 1))
