import subprocess,random,json,numpy as np
P='ops/scratch/pic/';W='ops/scratch/roundB/';R='bible/style-test/lock-test/I/sfx-reel.mp4'
HIT='library/sfx/openverse/impact/hitc4_book-snap.wav'
def run(a):
    r=subprocess.run(['ffmpeg','-y','-v','error']+a,capture_output=True,text=True)
    if r.returncode: raise SystemExit(r.stderr)
def rd(f):
    r=subprocess.run(['ffmpeg','-v','error','-i',f,'-ac','1','-ar','48000','-f','f32le','-'],capture_output=True);return np.frombuffer(r.stdout,dtype=np.float32)
def onset(x):
    x=np.abs(x);return int(np.argmax(x>x.max()*10**(-30/20)))/48000
ev=json.load(open('bible/style-test/lock-test/I/events.json'))
sl=json.load(open(P+'slices.json'))
random.seed(20261119+7);perm=[1,2,3];random.shuffle(perm)   # file n -> variant perm[n-1]
# events used: role->list of times (whoosh.long skipped: riser covers the same push)
tl=[('whoosh',1.0),('pop',3.0),('tick',4.5),('tick',4.8),('tick',5.1),('riser',9.5),('sting',12.5)]
info=[]
for n,v in enumerate(perm,1):
    ins=[];fc=[];lab=[];meta=[]
    def add(path,filt,st,name,t,al):
        i=len(ins)//2;ins.extend(['-i',path]);ms=int(round(st*1000))
        fc.append(f"[{i}:a]aformat=sample_rates=48000:channel_layouts=stereo,{filt}adelay={ms}|{ms}[a{i}]");lab.append(f"[a{i}]")
        meta.append(dict(sound=name,event_time=t,event_frame=round(t*30),start=round(st,4),align=al))
    for role,t in tl:
        f=P+f'{role}{v}.wav'
        if role=='riser':
            pk=sl[f'riser{v}']['peak_t'];add(f,f"atrim=start={pk-2.5:.4f},asetpts=PTS-STARTPTS,",t-2.5,f'riser{v}',t,'peak on cut (starts 7.0 s)')
        else:
            on=onset(rd(f));add(f,'',t-on,f'{role}{v}',t,f'onset {on:.4f}s in file')
    on=onset(rd(HIT));add(HIT,'volume=-14dB,',9.5-on,'hit book-snap',9.5,f'onset {on:.4f}s in file')
    fcs=';'.join(fc)+';'+''.join(lab)+f"amix=inputs={len(lab)}:normalize=0,apad=whole_dur=14,atrim=0:14[o]"
    run(ins+['-filter_complex',fcs,'-map','[o]','-c:a','pcm_s24le',W+f'mix{n}.wav'])
    # individual stems for onset verification
    run(['-i',R,'-i',W+f'mix{n}.wav','-map','0:v','-map','1:a','-c:v','copy','-c:a','aac','-b:a','256k','-ar','48000','-t','14',f'bible/sound-kit-picture2-v{n}.mp4'])
    info.append(dict(file=n,variant=v,sounds=meta))
json.dump(dict(perm=perm,info=info),open(W+'info.json','w'),indent=1)
print(perm)
