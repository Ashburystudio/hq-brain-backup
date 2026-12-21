import subprocess,numpy as np,os,json
D='library/sfx/openverse/impact/'
# name: (source, start_s of trim)
C={'desk-thud':('ov_desk-thud-wav_d433de54.mp3',0.10),
'book-close':('ov_book-close_3ce478e3.mp3',0.0),
'book-snap':('ov_book-snap-shut-wav_db82bbf0.mp3',0.15),
'drop05':('ov_drop05-wav_33fba93b.mp3',0.0),
'gavel-desk':('ov_gavel-on-wooden-desk_04f06253.mp3',1.10),
'book-slam-loud':('ov_slamming-book-closed-rapidly-loud-wav_a03e647d.mp3',1.02),
'pillow-hit':('ov_medium-pillow-hit-wav_4771e464.mp3',0.35),
'heavy-thud':('ov_one-heavy-thud_6dc6acb6.mp3',0.62),
'book-shut1':('ov_book-slamming-shut-1_c09dbb6c.mp3',0.0),
'stamp':('ov_stamp_bb6f404c.mp3',0.0)}
out={}
for k,(f,s) in C.items():
    r=subprocess.run(['ffmpeg','-v','error','-ss',str(s),'-i',D+f,'-ac','1','-ar','48000','-f','f32le','-'],capture_output=True)
    x=np.frombuffer(r.stdout,dtype=np.float32).copy()
    # find peak, end where 5ms rms < peak-45dB (after peak) capped 0.8s
    w=240;n=len(x)//w
    e=20*np.log10(np.sqrt((x[:n*w].reshape(n,w)**2).mean(1))+1e-9)
    ip=int(e.argmax());pk=e[ip]
    end=n
    for i in range(ip,n):
        if e[i]<pk-40: end=i;break
    L=min(end*w+int(0.06*48000),int(0.8*48000),len(x))
    y=x[:L]
    fo=int(min(0.08*48000,L//3));y[-fo:]*=np.linspace(1,0,fo)
    y[:int(.002*48000)]*=np.linspace(0,1,int(.002*48000))
    y=y/np.abs(y).max()*10**(-1/20)
    # spectral centroid, energy <200Hz share
    sp=np.abs(np.fft.rfft(y))**2;fr=np.fft.rfftfreq(len(y),1/48000)
    cen=(sp*fr).sum()/sp.sum();low=sp[fr<250].sum()/sp.sum()
    # tail check: max rms after 0.15s past peak relative to peak, 10ms frames
    ee=20*np.log10(np.sqrt((y[:len(y)//480*480].reshape(-1,480)**2).mean(1))+1e-9)
    ipk=int(ee.argmax());rise=[round(i*.01,2) for i in range(ipk+3,len(ee)) if ee[i]-ee[i-1]>6 and ee[i]>ee.max()-35]
    ev=(ee>ee.max()-30).nonzero()[0]
    print(f"{k:15s} dur{len(y)/48000:.2f} centroid{cen:6.0f}Hz <250Hz{low*100:4.0f}% pk@{ipk*.01:.2f} laterRises{rise} above-30dB until {ev.max()*.01:.2f}s")
    p=f'ops/scratch/hit/c_{k}.wav'
    import wave
    with wave.open(p,'wb') as wv:
        wv.setnchannels(1);wv.setsampwidth(3);wv.setframerate(48000)
        z=np.clip(y,-1,1);i=(z*8388607).astype(np.int32)
        wv.writeframes(b''.join(int(v).to_bytes(4,'little',signed=True)[:3] for v in i))
