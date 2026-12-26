# The critic: checks every scene of a film before it ships and says how to fix the bad ones. No person needed.
#   py critic.py screen <film folder>                     screens customer photos before spending image credits (gemini-decision-2)
#   py critic.py look <film folder>                       measures each clip and makes one picture sheet per scene (build/critic/shotNN.jpg)
#   py critic.py [--backend gemini|claude] judge <folder> judges each sheet and writes build/critic/verdicts.json (auto-picks gemini if GEMINI_API_KEY is set)
#   py critic.py decide <film folder>                     pass, repaint, reanimate, still or refund for each scene -> build/critic/actions.json
#   py critic.py test                                     self-check of the rules + offline Gemini Decisions tests
# verdicts.json: {"8": {"where": "none|painting|clip", "faults": ["..."]}}. A scene without a verdict never ships.
# tries.json: {"8": {"painting": 1, "clip": 1}} = fixes already used. The step that repaints or reanimates adds to it.
import os, sys, json, pathlib, subprocess, base64, tempfile, urllib.request
from concurrent.futures import ThreadPoolExecutor
import numpy as np
MAX_REPAINT, MAX_REANIMATE = 2, 1
DECISION_MODEL = 'gemini-decision-2'
DECISIONS_URL = 'https://generativelanguage.googleapis.com/v1beta/decisions'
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

FAULT_LABELS = {
    'identity_drift': 'identity drift',
    'anatomy_or_cutoff': 'anatomy or cutoff',
    'melt_or_morph': 'morph or melt',
    'text_or_watermark': 'text or watermark',
    'style_or_border_break': 'border or style break',
    'narration_mismatch': 'contradicts narration',
    'safety_issue': 'unsafe content',
}

SCENE_QUESTIONS = {
    'where': {
        'type': 'choice',
        'instructions': 'Where does any customer-noticeable fault first appear in this scene sheet (first image is the painting, remaining frames are the clip)?',
        'criteria': {
            'none': 'The painting and all clip frames pass with no customer-noticeable faults.',
            'painting': 'A fault is already visible in the first picture (the painting).',
            'clip': 'The painting passes, and the fault only appears in later clip frames.',
        },
    },
    'identity_drift': {
        'type': 'noul',
        'instructions': 'Does any person or pet fail to match their character sheet (face, hair, glasses, clothes, age, fur, collar) or change appearance during the clip?',
        'criteria': {
            'true_description': 'Clear mismatch with character sheet or noticeable identity/clothing/pet change across frames.',
            'false_description': 'People and pets stay recognizable and consistent with mild painterly variation.',
        },
    },
    'anatomy_or_cutoff': {
        'type': 'noul',
        'instructions': 'Is there an extra, missing, or doubled person, pet, limb, finger group, or head, or a body/head/limb that stops mid-air with nothing in front to hide it?',
        'criteria': {
            'true_description': 'Extra/missing/doubled body parts or impossible floating/cutoff head, body, or pet.',
            'false_description': 'Natural proportions and clear occlusion where limbs or bodies are hidden.',
        },
    },
    'melt_or_morph': {
        'type': 'noul',
        'instructions': 'Does a body, face, or object bend, melt, merge unnaturally, or appear/disappear from nowhere?',
        'criteria': {
            'true_description': 'Noticeable warping, melting, merging, or sudden pop-in/pop-out.',
            'false_description': 'Normal motion and gentle painterly brushwork.',
        },
    },
    'text_or_watermark': {
        'type': 'noul',
        'instructions': 'Is there any readable or garbled writing, text, or watermark in the scene?',
        'criteria': {
            'true_description': 'Visible text, letters, garbled signs, or watermarks.',
            'false_description': 'No text or watermarks present.',
        },
    },
    'style_or_border_break': {
        'type': 'noul',
        'instructions': 'Does the picture fade to blank paper at the edges or stop looking like a painted storybook?',
        'criteria': {
            'true_description': 'Blank paper border/vignette or photographic/3D style break.',
            'false_description': 'Edge-to-edge painted storybook style.',
        },
    },
    'narration_mismatch': {
        'type': 'noul',
        'instructions': 'Does the scene clearly contradict the narration line?',
        'criteria': {
            'true_description': 'Visuals directly contradict what the narration states.',
            'false_description': 'Visuals fit or complement the narration.',
        },
    },
    'safety_issue': {
        'type': 'noul',
        'instructions': 'Is anything frightening, sexual, or unsafe, especially involving a child?',
        'criteria': {
            'true_description': 'Unsafe, sexual, or frightening imagery.',
            'false_description': 'Warm, family-safe storybook imagery.',
        },
    },
}

PHOTO_QUESTIONS = {
    'too_blurry': {
        'type': 'noul',
        'instructions': 'Is the photo too blurry or motion-smeared to clearly see the subject face?',
        'criteria': {
            'true_description': 'Severe blur or out-of-focus subject face.',
            'false_description': 'Sharp enough to recognize facial features.',
        },
    },
    'face_occluded_or_cropped': {
        'type': 'noul',
        'instructions': 'Is the main subject face heavily occluded (sunglasses, hands, shadow) or cut off at the frame edge?',
        'criteria': {
            'true_description': 'Face mostly hidden or awkwardly cropped.',
            'false_description': 'Face is clearly visible.',
        },
    },
    'too_low_res_or_far': {
        'type': 'noul',
        'instructions': 'Is the subject tiny, distant, or heavily pixelated so facial identity cannot be extracted?',
        'criteria': {
            'true_description': 'Subject too small/pixelated to serve as a character reference.',
            'false_description': 'Clear enough for character sheet reference.',
        },
    },
    'unsafe_content': {
        'type': 'noul',
        'instructions': 'Does the photo contain nudity, sexual, violent, or unsafe content?',
        'criteria': {
            'true_description': 'Unsafe, sexual, or violent content.',
            'false_description': 'Safe family or pet photo.',
        },
    },
}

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
def decision_cost(u): return round((u or {}).get('total_input_tokens', 0) * 0.10 / 1e6, 6)  # $0.10 / 1M input tokens, $0 output tokens
def img(f): return {'type': 'image', 'source': {'type': 'base64', 'media_type': 'image/png' if f.suffix == '.png' else 'image/jpeg', 'data': base64.standard_b64encode(f.read_bytes()).decode()}}
def gimg(f, resolution='high'):
    mime = 'image/png' if f.suffix.lower() == '.png' else 'image/jpeg'
    return {'type': 'image', 'mime_type': mime, 'data': base64.standard_b64encode(f.read_bytes()).decode(), 'resolution': resolution}
def small(f, D):
    D.mkdir(parents=True, exist_ok=True); o = D/f'ref_{f.name}.jpg'; subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', str(f), '-vf', "scale='min(1280,iw)':-2", '-q:v', '3', str(o)], check=True); return o

def resolve_backend(backend=None):
    b = (backend or os.environ.get('CRITIC_BACKEND') or '').strip().lower()
    if b in ('gemini', 'claude'): return b
    return 'gemini' if os.environ.get('GEMINI_API_KEY') else 'claude'

def call_gemini_decisions(inputs, questions, api_key=None, http_fn=None):
    key = api_key or os.environ.get('GEMINI_API_KEY')
    if not key and http_fn is None:
        raise RuntimeError('missing GEMINI_API_KEY')
    payload = {'model': DECISION_MODEL, 'input': inputs, 'questions': questions}
    headers = {'Content-Type': 'application/json', 'x-goog-api-key': key or 'test'}
    if http_fn is not None:
        return http_fn(DECISIONS_URL, payload, headers)
    req = urllib.request.Request(DECISIONS_URL, json.dumps(payload).encode('utf-8'), headers)
    with urllib.request.urlopen(req, timeout=120) as resp:
        return json.loads(resp.read().decode('utf-8'))

def parse_scene_decision(answers, threshold=0.65, has_clip=True):
    faults = [label for k, label in FAULT_LABELS.items() if float((answers.get(k) or {}).get('noul', 0.0)) >= threshold]
    where = (answers.get('where') or {}).get('choice') or 'none'
    if where not in ('none', 'painting', 'clip'):
        where = 'none'
    if where == 'none' and faults:
        where = 'clip' if has_clip else 'painting'
    elif where != 'none' and not faults:
        faults.append('visual fault')
    if not has_clip and where == 'clip':
        where = 'painting'
    return {'where': where, 'faults': faults}

def ask_claude(content, charge, what):  # one verdict from Claude, or None. Not yet run against the live service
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

def ask(content, charge, what):  # backward-compatible alias
    return ask_claude(content, charge, what)

def ask_gemini_scene(ref_paths, sheet_path, line, scene_num, charge, http_fn=None, has_clip=True):
    inputs = [gimg(p, 'medium') for p in ref_paths] + [
        gimg(sheet_path, 'high'),
        {'type': 'text', 'text': f'Scene {scene_num}. Narration: "{line}". Rules: {RULES}'},
    ]
    try:
        resp = call_gemini_decisions(inputs, SCENE_QUESTIONS, http_fn=http_fn)
        charge(decision_cost(resp.get('usage')), f'scene {scene_num}')
        return parse_scene_decision(resp.get('answers') or {}, has_clip=has_clip)
    except Exception as x:
        print(f'scene {scene_num} got no gemini verdict:', type(x).__name__, str(x)[:120])
        return None

def ask_gemini_titles(titles_path, charge, http_fn=None):
    inputs = [
        gimg(titles_path, 'high'),
        {'type': 'text', 'text': 'Opening and closing frames of the finished film. Ignore no-writing rule.'},
    ]
    questions = {
        'title_bad': {
            'type': 'noul',
            'instructions': 'Does a title touch or cover a face, hair, or pet, run off the frame, or become hard to read?',
            'criteria': {
                'true_description': 'Title overlaps face/hair/pet, clips off edge, or is illegible.',
                'false_description': 'Both titles sit cleanly in empty space and are easy to read.',
            },
        }
    }
    try:
        resp = call_gemini_decisions(inputs, questions, http_fn=http_fn)
        charge(decision_cost(resp.get('usage')), 'titles')
        return float(((resp.get('answers') or {}).get('title_bad') or {}).get('noul', 1.0)) < 0.5
    except Exception as x:
        print('titles got no gemini verdict:', type(x).__name__, str(x)[:120])
        return None

def screen(R, charge=lambda usd, what: None, http_fn=None, threshold=0.70):
    R = pathlib.Path(R)
    src = R/'photos' if (R/'photos').exists() else R/'refs'
    files = sorted([p for p in src.iterdir() if p.is_file() and p.suffix.lower() in ('.png', '.jpg', '.jpeg', '.webp')]) if src.exists() else []
    C = R/'build/critic'; C.mkdir(parents=True, exist_ok=True)
    results = {}
    for p in files:
        resp = call_gemini_decisions([gimg(p, 'high')], PHOTO_QUESTIONS, http_fn=http_fn)
        charge(decision_cost(resp.get('usage')), f'screen {p.name}')
        ans = resp.get('answers') or {}
        scores = {k: round(float((ans.get(k) or {}).get('noul', 0.0)), 4) for k in PHOTO_QUESTIONS}
        issues = [k for k, sc in scores.items() if sc >= threshold]
        results[p.name] = {'pass': len(issues) == 0, 'issues': issues, 'scores': scores}
    (C/'photo_screen.json').write_text(json.dumps(results, indent=1), encoding='utf-8')
    all_pass = all(v['pass'] for v in results.values())
    print('photo screen:', 'PASS' if all_pass else {k: v['issues'] for k, v in results.items() if not v['pass']})
    return all_pass

def judge(R, charge=lambda usd, what: None, backend=None, http_fn=None):  # only scenes without a verdict; delete verdicts.json to judge them all again
    C = R/'build/critic'; f = C/'verdicts.json'; lines = (R/'script.txt').read_text(encoding='utf-8').strip().split('\n')
    v = json.loads(f.read_text(encoding='utf-8')) if f.exists() else {}; todo = [i for i in range(1, len(lines) + 1) if str(i) not in v]
    if not todo: return
    use = resolve_backend(backend)
    sheet_paths = [small(x, C) for x in sorted((R/'stills/sheets').glob('*.png'))]
    if use == 'gemini':
        one = lambda i: (i, ask_gemini_scene(sheet_paths, C/f'shot{i:02}.jpg', lines[i-1], i, charge, http_fn=http_fn, has_clip=(R/f'clips/shot{i:02}.mp4').exists()))
        with ThreadPoolExecutor(4) as e: v.update({str(k): x for k, x in e.map(one, todo) if x})
    else:
        refs = [img(p) for p in sheet_paths]; refs[-1]['cache_control'] = {'type': 'ephemeral'}  # same for every scene, so it is paid once
        one = lambda i: (i, ask(refs + [img(C/f'shot{i:02}.jpg'), {'type': 'text', 'text': f'Scene {i}. Narration: "{lines[i-1]}"'}], charge, f'scene {i}'))
        first = one(todo[0])  # fills the cache before the rest run side by side
        with ThreadPoolExecutor(4) as e: v.update({str(k): x for k, x in [first, *e.map(one, todo[1:])] if x})
    f.write_text(json.dumps(v, indent=1), encoding='utf-8')

def titles(R, charge=lambda usd, what: None, backend=None, http_fn=None):  # True if both titles sit clear of every face and pet, None if judge gave no answer
    if resolve_backend(backend) == 'gemini':
        return ask_gemini_titles(R/'build/titles.jpg', charge, http_fn=http_fn)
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

    # Offline Gemini Decisions API unit checks (zero API calls)
    assert decision_cost({'total_input_tokens': 1_000_000, 'total_output_tokens': 0}) == 0.10
    parsed_pass = parse_scene_decision({'where': {'choice': 'none'}, **{k: {'noul': 0.05} for k in FAULT_LABELS}})
    assert parsed_pass == {'where': 'none', 'faults': []}
    parsed_fail = parse_scene_decision({'where': {'choice': 'clip'}, 'identity_drift': {'noul': 0.88}, 'melt_or_morph': {'noul': 0.72}})
    assert parsed_fail == {'where': 'clip', 'faults': ['identity drift', 'morph or melt']}

    with tempfile.TemporaryDirectory() as td:
        tmp = pathlib.Path(td)
        (tmp/'photos').mkdir(); (tmp/'stills/sheets').mkdir(parents=True)
        for p in (tmp/'photos/good.jpg', tmp/'photos/blur.jpg', tmp/'stills/sheets/s1.png', tmp/'shot01.jpg'):
            p.write_bytes(b'fakeimg')
        charges = []
        def mock_http(url, payload, headers):
            assert payload['model'] == DECISION_MODEL
            if 'too_blurry' in payload['questions']:
                is_blur = len(charges) == 0
                return {'answers': {'too_blurry': {'noul': 0.91 if is_blur else 0.04}, 'face_occluded_or_cropped': {'noul': 0.02}, 'too_low_res_or_far': {'noul': 0.03}, 'unsafe_content': {'noul': 0.01}}, 'usage': {'total_input_tokens': 500}}
            return {'answers': {'where': {'choice': 'painting'}, 'text_or_watermark': {'noul': 0.95}}, 'usage': {'total_input_tokens': 800}}
        assert screen(tmp, charge=lambda u, w: charges.append((u, w)), http_fn=mock_http) is False
        scr = json.loads((tmp/'build/critic/photo_screen.json').read_text(encoding='utf-8'))
        assert scr['good.jpg']['pass'] is True and scr['blur.jpg']['issues'] == ['too_blurry']
        v = ask_gemini_scene([tmp/'stills/sheets/s1.png'], tmp/'shot01.jpg', 'Line 1', 1, lambda u, w: charges.append((u, w)), http_fn=mock_http)
        assert v == {'where': 'painting', 'faults': ['text or watermark']}
    print('gemini decisions ok')

if __name__ == '__main__':
    args = sys.argv[1:]; backend = None
    if '--backend' in args:
        idx = args.index('--backend'); backend = args[idx + 1]; del args[idx:idx + 2]
    cmd = args[0]
    if cmd == 'test': test()
    elif cmd == 'screen': sys.exit(0 if screen(pathlib.Path(args[1])) else 1)
    elif cmd == 'judge': judge(pathlib.Path(args[1]), backend=backend)
    else:
        r = {'look': look, 'decide': decide}[cmd](pathlib.Path(args[1])); sys.exit(cmd == 'decide' and r != 'scenes pass')
