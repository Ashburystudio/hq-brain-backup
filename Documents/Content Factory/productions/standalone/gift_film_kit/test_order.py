# Runs order.py from answers to finished film with stand-ins for the paid services: the pictures, clips and voice come from a film we already made. Costs nothing.
#   py test_order.py <empty work folder> full|refund|guards   (three separate parts, can run side by side; full takes about 3 minutes)
import sys, json, shutil, pathlib, threading, urllib.error
import order as O, critic
W = pathlib.Path(sys.argv[1]); F = O.HERE.parent/'valentine_theo_naomi'; L = (F/'script.txt').read_text(encoding='utf-8').strip().split('\n')
O.SCENES['short'] = 12; O.WAIT = 0
class Fake:
    def __init__(s, led_cap=None, bad_paint={}, bad_clip={}, titles=(True,), crash=None): s.bp, s.bc, s.t, s.crash = dict(bad_paint), dict(bad_clip), list(titles), crash; s.n = {}; s.l = threading.Lock(); s.led = None
    def count(s, k):
        with s.l: s.n[k] = s.n.get(k, 0) + 1; return s.n[k]
    def write(s, system, content, Plan):
        assert 'exactly 12 lines' in system and 'Theo' in content[-1]['text']
        anim = lambda i: i not in (4, 7, 9, 11)
        p = {'refuse': '', 'title': 'Theo & Naomi', 'subtitle': 'The Wrong Dryer', 'closing': "Happy Valentine's Day", 'music': 'warm', 'sheets': [{'name': 'Theo', 'photos': ['theo.png'], 'from_sheet': '', 'prompt': 'x'}, {'name': 'young', 'photos': [], 'from_sheet': 'Theo', 'prompt': 'x'}],
             'scenes': [{'line': l, 'painting': f'scene {i}', 'sheets': ['Theo'], 'animate': anim(i), 'motion': 'moves' if anim(i) else ''} for i, l in enumerate(L, 1)]}
        if s.count('plan') == 1: p['scenes'][2]['sheets'] = ['nobody']   # first plan is broken on purpose
        return Plan(**p).model_dump()
    def paint(s, key, prompt, refs, out):
        s.count(key); assert all(r.exists() for r in refs)
        if key == 'still 6' and s.n[key] == 1: raise ConnectionError('service hiccup')
        shutil.copy(F/('refs/theo_1.png' if key.startswith('sheet') else f'stills/{out.name}'), out)
    def animate(s, key, still, prompt, secs, out):
        s.count(key); assert 3 <= secs <= 15 and still.exists(); shutil.copy(F/'clips'/out.name, out)
        if s.crash == key: s.crash = None; raise O.Stop('stuck', 'power cut')
    def say(s, text, out): s.count(out.stem); shutil.copy(F/'audio'/(out.name if not (out.stem == 'vo02' and s.n['vo02'] == 1) else 'vo03.mp3'), out)   # line 2 is misread once
    def music(s, prompt, secs, out): s.count('music'); shutil.copy(F/'audio/music.mp3', out)
    def titles(s, R, charge): return s.t.pop(0)
    def judge(s, R, charge):
        f = R/'build/critic/verdicts.json'; v = O.rd(f, {})
        for i in map(str, range(1, 13)):
            if i in v: continue
            has = (R/f'clips/shot{int(i):02}.mp4').exists(); w = 'none'
            if s.bp.get(i): w = 'painting'; s.bp[i] -= 1
            elif has and s.bc.get(i): w = 'clip'; s.bc[i] -= 1
            v[i] = {'where': w, 'faults': [] if w == 'none' else ['planted']}
        O.wr(f, v)
def new(name, **o):
    R = W/name; (R/'photos').mkdir(parents=True); shutil.copy(F/'refs/theo_1.png', R/'photos/theo.png'); O.wr(R/'ORDER.json', {'length': 'short', 'names': 'Theo & Naomi', 'kids': 'No', 'illinois': 'No', **o}); return R
st = lambda R: O.rd(R/'status.json')
def full():
    # 1. a full order with a broken first plan, a misread line, a bad painting, a clip that fails twice, a crash and a badly placed title
    R = new('full'); a = Fake(bad_paint={'3': 1}, bad_clip={'5': 2, '8': 1}, titles=(False, True), crash='clip 10')
    assert O.run(R, a) == 'waiting for approval' and 'still 1' not in a.n, st(R)   # nothing is painted before approval
    (R/'approved').write_text('x'); assert O.run(R, a) == 'stuck' and 'power cut' in st(R)['why'], st(R)
    assert O.run(R, a) == 'ready', st(R)
    assert a.n['plan'] == 2 and a.n['vo02'] == 2 and a.n['still 6'] == 2 and a.n['still 3'] == 2 and a.n['clip 5'] == 2 and a.n['clip 8'] == 2 and a.n['sheet Theo'] == 1 and a.n['still 1'] == 1, a.n
    assert not (R/'clips/shot05.mp4').exists() and not (R/'clips/shot04.mp4').exists() and 'clip 4' not in a.n and O.rd(R/'film.json')['end_x'] == .2
    assert a.n['clip 1'] == 1 and a.n['clip 10'] == 1, a.n   # a crash does not buy the finished clips again
    m = dict(a.n); assert O.run(R, a) == 'ready' and a.n == m   # running it again does nothing
def refund():
    # 2. a painting that never comes right is refunded before any clip is bought
    R = new('hopeless'); (R/'approved').write_text('x'); b = Fake(bad_paint={'2': 9}); assert O.run(R, b) == 'refund' and not any(k.startswith('clip') for k in b.n) and b.n['still 2'] == 3, (st(R), b.n)
def guards():
    # 3. guards that must stop before any paid step
    R = new('illinois', illinois='Yes'); c = Fake(); assert O.run(R, c) == 'refund' and not c.n
    R = new('child', kids='Yes'); assert O.run(R, c) == 'refund' and not c.n
    # 4. the money book: stops before the job that would pass the limit, and remembers jobs
    R = new('money'); g = O.Ledger(R, 1); g.charge(.9, 'a'); g.job('still 1', {'u': 1})
    try: g.charge(.2, 'b'); assert 0
    except O.Stop as x: assert x.state == 'refund'
    assert O.Ledger(R, 1).d == {'dollars': .9, 'jobs': {'still 1': {'u': 1}}}
    # 5. the Runware code against a stand-in server
    import os, io
    os.environ.update({k: 'test' for k in ('ANTHROPIC_API_KEY', 'RUNWARE_API_KEY', 'ELEVENLABS_API_KEY', 'ELEVENLABS_VOICE_ID')})
    R = new('runware'); g = O.Ledger(R, 9); api = O.Live(g); ran, script, drops = {}, [], [1]; ref = R/'photos/theo.png'
    def http(url, body=None, headers={}):
        q = body[0]; i = q['taskUUID']; step = script.pop(0) if script and q['taskType'] != 'getResponse' else 'ok'
        def bad(http, code, **k): raise urllib.error.HTTPError(url, http, 'x', {}, io.BytesIO(json.dumps({'errors': [{'code': code, 'message': 'm', **k}]}).encode()))
        if q['taskType'] == 'getResponse':
            if ran[i] == 'fail': bad(502, 'failedGeneration', retryable=True)
            return json.dumps({'data': [{'status': 'success', 'imageURL': 'u', 'videoURL': 'u'}]}).encode()
        if i in ran: bad(409, 'conflictTaskUUID')
        if step == 'busy': bad(429, 'serviceOverloaded')
        if step == 'empty': bad(402, 'insufficientCredits')
        if step == 'rejected': bad(400, 'rejectedContent', retryable=False)
        ran[i] = step; http.last = q
        if step == 'lost': raise ConnectionError('reply lost')
        return b'{"data":[{}]}'
    def fetch(u, out):
        if drops.pop() if drops else 0: raise ConnectionError('dropped')
        out.write_bytes(b'x')
    api.http, O.fetch = http, fetch; P = O.PICTURE; near = lambda x: abs(g.d['dollars'] - x) < 1e-6
    def buy(k, *steps): script[:] = steps; O.tries(api.paint, k, 'p', [ref], R/'a.png')
    buy('a'); assert len(ran) == 1 and near(P) and not g.d['jobs']                      # download dropped: fetched again, bought once
    q = http.last; assert (q['width'], q['height']) == (2720, 1530) and q['inputs']['referenceImages'][0].startswith('data:image/jpeg;base64,/9j/')
    buy('b', 'lost'); assert len(ran) == 2 and near(2*P)                                # reply lost: the repeat is refused, bought once
    buy('c', 'busy'); assert len(ran) == 3 and near(3*P)
    buy('d', 'fail'); assert len(ran) == 5 and near(4*P)                                # failed job costs nothing and is made again
    for step, state in (('empty', 'stuck'), ('rejected', 'refund')):
        try: buy('e', step); assert 0
        except O.Stop as x: assert x.state == state
    assert near(4*P) and len(ran) == 5, g.d
    script[:] = []; api.animate('clip 1', ref, 'p'*3000, 6, R/'c.mp4'); q = http.last; assert q['duration'] == 6 and len(q['positivePrompt']) == 2500 and near(4*P + .84)
{'full': full, 'refund': refund, 'guards': guards}[sys.argv[2]](); print('OK', sys.argv[2])
