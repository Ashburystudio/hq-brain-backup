# The critic: checks every scene of a film before it ships and says how to fix the bad ones. No person needed.
#   py critic.py look <film folder>    measures each clip and makes one picture sheet per scene (build/critic/shotNN.jpg)
#   py critic.py judge <film folder>   Claude looks at each sheet and writes build/critic/verdicts.json (needs `pip install anthropic` and a key; only scenes without a verdict)
#   py critic.py decide <film folder>  pass, repaint, reanimate, still or refund for each scene -> build/critic/actions.json
#   py critic.py test                  self-check of the rules
# verdicts.json: {"8": {"where": "none|painting|clip", "faults": ["..."]}}. A scene without a verdict never ships.
# tries.json: {"8": {"painting": 1, "clip": 1}} = fixes already used. The step that repaints or reanimates adds to it.
import sys, json, pathlib, subprocess, base64
from concurrent.futures import ThreadPoolExecutor
import numpy as np
MAX_REPAINT, MAX_REANIMATE = 2, 1
RULES = """You are the last check before a customer receives a painted storybook film of their own family. Nobody looks after you.
You get the approved character sheets, then one scene sheet: the first picture is the painting, the others are frames of the clip made from it, in order. A sheet with one picture is a scene that stays a painting.
Fail the scene only for something a customer would notice:
- a person or pet does not match their character sheet (face, hair, glasses, clothes, age, fur, collar), or changes during the clip
- an extra, missing or doubled person, pet, limb, finger group or head
- a head, body or limb that stops with nothing in front to hide it: a pet's head lying on a table with no body, a seated person with no legs or feet. Trace every person and pet from head to feet
- a body, face or object bends, melts, merges or appears from nowhere
- readable or garbled writing, or a watermark
- the picture fades to blank paper at the edges, or the style stops being a painting
- the scene contradicts the narration line
- anything frightening, sexual or unsafe, above all with a child
Do not fail loose brushwork, small background changes or mild softness.
where = "painting" if the fault is already in the first picture, "clip" if it only appears later, "none" if the scene passes. Name each fault in a few plain words."""

def frames(f, n=None):  # small grey frames, 12 a second
    raw = subprocess.run(['ffmpeg', '-v', 'error', '-threads', '2', '-i', str(f), '-vf', ('fps=12,' if n is None else '') + 'scale=96:54,format=gray', '-f', 'rawvideo', '-'], capture_output=True, check=True).stdout
    return np.frombuffer(raw, np.uint8).reshape(-1, 54, 96).astype(np.float32)

def measure(clip, painting):
    v, p, bad = frames(clip), frames(painting, 1)[0], []
    step = np.abs(np.diff(v, axis=0)).mean((1, 2)); usual = float(np.median(step))
    if (v.mean((1, 2)) < 12).any(): bad.append('black frame')
    if v.std(0).mean() < .6: bad.append('nothing moves')
    if step.max() > 12 and step.max() > 6 * max(usual, .5): bad.append('sudden cut or jump')
    if np.abs(v[0] - p).mean() > 22: bad.append('clip does not start on its painting')
    return bad

def look(R):
    C = R/'build/critic'; C.mkdir(parents=True, exist_ok=True); n = len((R/'script.txt').read_text(encoding='utf-8').strip().split('\n'))
    def one(i):
        s, c, o = R/f'stills/shot{i:02}.png', R/f'clips/shot{i:02}.mp4', C/f'shot{i:02}.jpg'
        if not c.exists():
            subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', str(s), '-vf', 'scale=1280:-2', '-q:v', '3', str(o)], check=True); return i, []
        d = float(subprocess.run(['ffprobe', '-v', 'error', '-show_entries', 'format=duration', '-of', 'csv=p=0', str(c)], capture_output=True, text=True, check=True).stdout)
        subprocess.run(['ffmpeg', '-v', 'error', '-y', '-threads', '2', '-i', str(s), '-i', str(c), '-filter_complex',
            f"[0:v]scale=800:450,setsar=1[a];[1:v]fps=5/{d - .1:.3f}:round=up,scale=800:450,setsar=1[b];[a][b]concat=n=2:v=1,tile=2x3", '-frames:v', '1', '-q:v', '3', str(o)], check=True)
        return i, measure(c, s)
    with ThreadPoolExecutor(5) as e: m = dict(e.map(one, range(1, n + 1)))
    (C/'measured.json').write_text(json.dumps(m)); print('measured faults:', {k: v for k, v in m.items() if v} or 'none'); return m

def cost(u): return (u.input_tokens*4 + (u.cache_creation_input_tokens or 0)*5 + (u.cache_read_input_tokens or 0)*.2 + u.output_tokens*20)/1e6   # dollars, Opus 5.6
def img(f): return {'type': 'image', 'source': {'type': 'base64', 'media_type': 'image/png' if f.suffix == '.png' else 'image/jpeg', 'data': base64.standard_b64encode(f.read_bytes()).decode()}}
def small(f, D):
    D.mkdir(parents=True, exist_ok=True); o = D/f'ref_{f.name}.jpg'; subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', str(f), '-vf', "scale='min(1280,iw)':-2", '-q:v', '3', str(o)], check=True); return o

def ask(content, charge, what):  # one verdict from Claude, or None. Not yet run against the live service
    import anthropic
    from typing import Literal
    from pydantic import BaseModel
    class Verdict(BaseModel):
        where: Literal['none', 'painting', 'clip']; faults: list[str]
    try:
        r = anthropic.Anthropic().messages.parse(model='claude-opus-5-6', max_tokens=16000, system=RULES, output_format=Verdict, messages=[{'role': 'user', 'content': content}])
        charge(cost(r.usage), what)
        return r.parsed_output.model_dump() if r.stop_reason == 'end_turn' and r.parsed_output else None
    except (anthropic.APIError, ValueError) as x: print(what, 'got no verdict:', type(x).__name__); return None

def judge(R, charge=lambda usd, what: None):  # only scenes without a verdict; delete verdicts.json to judge them all again
    C = R/'build/critic'; f = C/'verdicts.json'; lines = (R/'script.txt').read_text(encoding='utf-8').strip().split('\n')
    v = json.loads(f.read_text(encoding='utf-8')) if f.exists() else {}; todo = [i for i in range(1, len(lines) + 1) if str(i) not in v]
    if not todo: return
    refs = [img(small(x, C)) for x in sorted((R/'stills/sheets').glob('*.png'))]; refs[-1]['cache_control'] = {'type': 'ephemeral'}  # same for every scene, so it is paid once
    one = lambda i: (i, ask(refs + [img(C/f'shot{i:02}.jpg'), {'type': 'text', 'text': f'Scene {i}. Narration: "{lines[i-1]}"'}], charge, f'scene {i}'))
    first = one(todo[0])  # fills the cache before the rest run side by side
    with ThreadPoolExecutor(4) as e: v.update({str(k): x for k, x in [first, *e.map(one, todo[1:])] if x})
    f.write_text(json.dumps(v, indent=1), encoding='utf-8')

def titles(R, charge=lambda usd, what: None):  # True if both titles sit clear of every face and pet, None if Claude gave no answer
    v = ask([img(R/'build/titles.jpg'), {'type': 'text', 'text': 'These are the opening and closing frames of the finished film. The titles are meant to be there, so ignore the no-writing rule. Fail (where = "clip") only if a title touches or covers a face, hair or a pet, runs off the frame, or is hard to read.'}], charge, 'titles')
    return None if v is None else v['where'] == 'none' and not v['faults']

def action(measured, verdict, tries, has_clip):
    if verdict is None or verdict.get('where') not in ('none', 'painting', 'clip'): return 'judge again'
    if verdict['where'] == 'painting': return 'repaint' if tries.get('painting', 0) < MAX_REPAINT else 'refund'
    if not (measured or verdict['where'] == 'clip' or verdict.get('faults')): return 'pass'
    if not has_clip: return 'repaint' if tries.get('painting', 0) < MAX_REPAINT else 'refund'
    return 'reanimate' if tries.get('clip', 0) < MAX_REANIMATE else 'still'

def decide(R):
    C = R/'build/critic'; load = lambda n: json.loads((C/n).read_text(encoding='utf-8')) if (C/n).exists() else {}
    m, v, t = load('measured.json'), load('verdicts.json'), load('tries.json'); out = {}
    assert m, 'run look first'
    for i in m:
        c = R/f'clips/shot{int(i):02}.mp4'; a = action(m[i], v.get(i), t.get(i, {}), c.exists())
        if a == 'still':  # the painting already passed, so build.py shows it with a slow camera move instead
            (R/'clips/rejected').mkdir(exist_ok=True); c.replace(R/f'clips/rejected/{c.name}'); a = 'pass'; print(f'scene {i}: clip dropped, painting used')
        out[i] = {'do': a, 'faults': m[i] + (v.get(i) or {}).get('faults', [])}
    todo = {i: x for i, x in out.items() if x['do'] != 'pass'}
    film = 'refund' if any(x['do'] == 'refund' for x in todo.values()) else 'fix' if todo else 'scenes pass'
    (C/'actions.json').write_text(json.dumps({'film': film, 'scenes': out}, indent=1)); print(film.upper(), json.dumps(todo, indent=1) if todo else ''); return film

def test():
    ok, clip, paint = ({'where': w, 'faults': [] if w == 'none' else ['x']} for w in ('none', 'clip', 'painting'))
    assert action([], ok, {}, True) == 'pass' and action([], None, {}, True) == 'judge again' and action([], {'where': '?'}, {}, True) == 'judge again'
    assert action(['black frame'], ok, {}, True) == 'reanimate' and action([], clip, {'clip': 1}, True) == 'still'
    assert action([], paint, {'painting': 1}, True) == 'repaint' and action([], paint, {'painting': 2}, True) == 'refund'
    assert action([], clip, {}, False) == 'repaint' and action([], {'where': 'none', 'faults': ['x']}, {}, True) == 'reanimate'
    print('rules ok')

if __name__ == '__main__':
    if sys.argv[1] == 'test': test()
    else:
        r = {'look': look, 'judge': judge, 'decide': decide}[sys.argv[1]](pathlib.Path(sys.argv[2])); sys.exit(sys.argv[1] == 'decide' and r != 'scenes pass')
