# Blind test of the critic: breaks half the clips of a finished film on purpose, in a copy, without saying which.
#   py test_critic.py plant <film folder> <copy>   then run critic.py look and judge on the copy
#   py test_critic.py score <copy>                 compares measured.json and verdicts.json with the hidden answers
import sys, json, random, shutil, pathlib, subprocess
from concurrent.futures import ThreadPoolExecutor
def ff(*a): subprocess.run(['ffmpeg', '-v', 'error', '-y', '-threads', '2', *map(str, a)], check=True)
def plant(R, T):
    assert not T.exists(), 'pick a new folder for the copy'
    (T/'clips').mkdir(parents=True); shutil.copytree(R/'stills', T/'stills', ignore=shutil.ignore_patterns('*_try')); shutil.copy(R/'script.txt', T)
    clips = sorted((R/'clips').glob('shot*.mp4')); rnd = random.SystemRandom(); hit = rnd.sample(clips, len(clips)//2)
    kinds = ['swap', 'freeze', 'black', 'jump', 'writing', 'double', 'colour', 'border', 'missing']; rnd.shuffle(kinds); kinds = (kinds * 3)[:len(hit)]; key = {}
    def one(c):
        o = T/'clips'/c.name; n = str(int(c.stem[4:]))
        if c not in hit: ff('-i', c, '-an', '-crf', 16, '-preset', 'veryfast', o); return
        k = key[n] = kinds[hit.index(c)]; other = rnd.choice([x for x in clips if x != c]); on = "enable='gt(t,2)'"; x = rnd.uniform(.25, .5)
        f = {'black': f"drawbox=c=black:t=fill:enable='between(t,2,2.4)'", 'colour': f'hue=h=100:{on}', 'border': f'drawbox=c=0xF7F0E2:t=130:{on}',
             'writing': f"drawtext=fontfile='C\\:/Windows/Fonts/palai.ttf':text='Fresh Brdea':fontsize=64:fontcolor=0x3a2a20:x=w*{x}:y=h*.2:{on}", 'freeze': 'select=eq(n\\,0),loop=-1:1,setpts=N/24/TB',
             'double': f"split[a][b];[b]crop=iw*.2:ih*.6:iw*.38:ih*.3[c];[a][c]overlay=W*{x-.2 if x > .4 else x+.35}:H*.3:{on}",
             'missing': f"split[a][b];[b]crop=iw*.3:ih*.8:iw*{x-.05}:ih*.15,boxblur=60[c];[a][c]overlay=W*{x-.05}:H*.15:{on}"}.get(k)
        if k == 'swap': ff('-i', other, '-an', '-crf', 16, '-preset', 'veryfast', o)
        elif k == 'jump': ff('-t', 2, '-i', c, '-t', 2, '-i', other, '-filter_complex', '[0:v]setsar=1,fps=24[a];[1:v]setsar=1,fps=24[b];[a][b]concat=n=2:v=1', '-an', '-crf', 16, '-preset', 'veryfast', o)
        else: ff('-i', c, '-vf', f, '-an', '-t', 4, '-crf', 16, '-preset', 'veryfast', o)
    with ThreadPoolExecutor(5) as e: list(e.map(one, clips))
    (T/'answers.json').write_text(json.dumps(key)); print(f'{len(key)} of {len(clips)} clips broken')
def score(T):
    L = lambda f: json.loads((T/f).read_text()); key, m, v = L('answers.json'), L('build/critic/measured.json'), L('build/critic/verdicts.json')
    clips = [str(int(c.stem[4:])) for c in (T/'clips').glob('shot*.mp4')]; flag = {i for i in clips if m[i] or v[i]['where'] != 'none'}
    print('caught', len(flag & key.keys()), 'of', len(key), '| missed', {i: key[i] for i in key.keys() - flag}, '| good clips failed', sorted(flag - key.keys(), key=int))
    print('by measuring alone:', {i: key[i] for i in key if m[i]})
if sys.argv[1] == 'plant': plant(pathlib.Path(sys.argv[2]), pathlib.Path(sys.argv[3]))
else: score(pathlib.Path(sys.argv[2]))
