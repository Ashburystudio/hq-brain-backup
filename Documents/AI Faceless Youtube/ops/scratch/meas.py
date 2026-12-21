import json,re,subprocess
from faster_whisper import WhisperModel
rows=json.load(open('ops/scratch/rows.json'))
full=open('bible/voice-auditions/passage.txt',encoding='utf-8').read(); trim=open('ops/scratch/passage_trim.txt',encoding='utf-8').read()
W=lambda t:re.findall(r"[a-z0-9']+",t.lower())
import difflib
mod=WhisperModel('small.en',device='cpu',compute_type='int8')
fn=lambda p:subprocess.run(['ffprobe','-v','error','-show_entries','format=duration','-of','csv=p=0',p],capture_output=True,text=True).stdout.strip()
def m(p):
    o=subprocess.run(['ffmpeg','-hide_banner','-nostats','-i',p,'-af','ebur128=peak=true','-f','null','-'],capture_output=True,text=True).stderr
    g=lambda k:float(re.findall(k+r':\s+(-?[\d.]+)',o)[-1]); return g('I'),g('Peak'),g('LRA')
out=['| File | Length (s) | WPM | Passage used (words) | Word match | Mismatches | LUFS | Peak dBFS | LRA |','|---|---|---|---|---|---|---|---|---|']
for f,n,p in rows:
    ref=W(trim if 'Zane' not in n else full)
    import numpy as np; a=np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',p,'-f','f32le','-ac','1','-ar','16000','-'],capture_output=True).stdout,dtype=np.float32); segs,_=mod.transcribe(a,language='en'); hyp=W(' '.join(s.text for s in segs))
    sm=difflib.SequenceMatcher(None,ref,hyp)
    mis=[]
    for t,a,b,c,d in sm.get_opcodes():
        if t!='equal': mis.append(' '.join(ref[a:b])+' -> '+' '.join(hyp[c:d]))
    dur=float(fn(p)); I,P,L=m(p)
    out.append(f'| {f} | {dur:.1f} | {len(hyp)/dur*60:.0f} | {len(ref)} | {100*sm.ratio():.1f}% | {"; ".join(mis) or "-"} | {I} | {P} | {L} |')
open('bible/voice-auditions/round-2/matched/measurements.md','w').write('# Round 2b measurements (measurements only)\n\nLoudness matched copies, ffmpeg ebur128; transcript faster-whisper small.en. Designed voices read a 582-char shortened passage (paragraph 1 minus its last sentence, paragraphs 2-3); G Zane file reads the full 142-word passage. WPM comparable, length is not. `seventy -> 70` etc. are format differences.\n\n'+'\n'.join(out)+'\n')
print('\n'.join(out))
