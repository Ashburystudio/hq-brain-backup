import subprocess,glob,numpy as np,os,sys
for f in sorted(glob.glob('library/sfx/openverse/impact/ov_*')):
    r=subprocess.run(['ffmpeg','-v','error','-i',f,'-ac','1','-ar','48000','-f','f32le','-'],capture_output=True)
    x=np.frombuffer(r.stdout,dtype=np.float32)
    if len(x)==0: print(os.path.basename(f),'EMPTY');continue
    w=480
    n=len(x)//w
    e=20*np.log10(np.sqrt((x[:n*w].reshape(n,w)**2).mean(1))+1e-9)
    pk=e.max();ip=int(e.argmax())
    # onsets: rises >8dB in 10ms to above pk-30
    ons=[i for i in range(1,n) if e[i]-e[i-1]>8 and e[i]>pk-30]
    # collapse onsets within 60ms
    c=[]
    for i in ons:
        if not c or i-c[-1]>6:c.append(i)
    # tail: time to fall 40dB below peak
    below=[i for i in range(ip,n) if e[i]<pk-40]
    t40=(below[0]-ip)*0.01 if below else None
    print(f"{os.path.basename(f)[:42]:42s} dur{len(x)/48000:5.2f} peak{20*np.log10(abs(x).max()):6.1f} pkat{ip*.01:5.2f} onsets{[round(i*.01,2) for i in c]} t-40dB {t40}")
