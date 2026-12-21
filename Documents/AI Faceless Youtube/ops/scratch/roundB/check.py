import subprocess,json,numpy as np
exec(open('ops/scratch/roundB/build.py').read().split("ev=json")[0])
d=json.load(open(W+'info.json'));out=[]
def stem(path,filt,ms):
    r=subprocess.run(['ffmpeg','-v','error','-i',path,'-af',f"aformat=sample_rates=48000:channel_layouts=stereo,{filt}adelay={ms}|{ms}",'-ac','1','-f','f32le','-'],capture_output=True);return np.frombuffer(r.stdout,dtype=np.float32)
sl=json.load(open(P+'slices.json'))
for e in d['info']:
    v=e['variant'];rows=[]
    for m in e['sounds']:
        nm=m['sound'];ms=int(round(m['start']*1000))
        if nm.startswith('hit'): x=stem(HIT,'volume=-14dB,',ms)
        elif nm.startswith('riser'):
            pk=sl[nm]['peak_t'];x=stem(P+nm+'.wav',f"atrim=start={pk-2.5:.4f},asetpts=PTS-STARTPTS,",ms)
        else: x=stem(P+nm+'.wav','',ms)
        a=np.abs(x);pk=a.max();on=int(np.argmax(a>pk*10**(-30/20)))/48000
        pt=int(np.argmax(a))/48000
        rows.append(dict(sound=nm,event_frame=m['event_frame'],onset_s=float(round(on,4)),onset_frame=float(round(on*30,2)),peak_s=float(round(pt,3)),peak_dbfs=float(round(20*np.log10(pk),1)),peak_frame=float(round(pt*30,2))))
    out.append(dict(file=e['file'],variant=v,rows=rows))
json.dump(out,open(W+'check.json','w'),indent=1)
for o in out:
    print('file',o['file'])
    for r in o['rows']:print(r)
