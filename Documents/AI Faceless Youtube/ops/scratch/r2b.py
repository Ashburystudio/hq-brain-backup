import random,subprocess,re,shutil,json,sys
R='bible/voice-auditions/round-2/'
src={'Zane F (stab 0.65, speed 0.95, full passage)':R+'matched/F.mp3',
'VD Calm storyteller US':'ops/scratch/ren/v1/vd-calm-storyteller-us.mp3',
'VD Suspense hush US':'ops/scratch/ren/v2/vd-suspense-hush-us.mp3',
'VD Deliberate gravitas US':'ops/scratch/ren/v3/vd-deliberate-gravitas-us.mp3',
'VD Deep British narrator':'ops/scratch/ren/v4/vd-deep-british-narrator.mp3'}
items=list(src.items()); random.seed(); random.shuffle(items)
def m(p):
    o=subprocess.run(['ffmpeg','-hide_banner','-nostats','-i',p,'-af','ebur128=peak=true','-f','null','-'],capture_output=True,text=True).stderr
    g=lambda k:float(re.findall(k+r':\s+(-?[\d.]+)',o)[-1]); return g('I'),g('Peak'),g('LRA')
rows=[]
for i,(n,p) in enumerate(items,1):
    L=m(p)[0]; G=round(-14-L,2); out=f'{R}matched/G{i}.mp3'
    tmp=f'ops/scratch/g{i}.mp3'
    subprocess.run(['ffmpeg','-hide_banner','-loglevel','error','-y','-i',p,'-af',f'volume={G}dB,alimiter=limit=0.85:level=disabled:attack=5:release=50','-ar','48000','-c:a','libmp3lame','-b:a','192k',out],check=True)
    rows.append((f'G{i}',n,out))
json.dump(rows,open('ops/scratch/rows.json','w'))
print(rows)
