import subprocess,random,json,numpy as np,os
R='bible/style-test/lock-test/I/sfx-reel.mp4';W='ops/scratch/blind/'
D='library/sfx/openverse/impact/'
H={1:'hitc1_drop05.wav',3:'hitc3_pillow-hit.wav',4:'hitc4_book-snap.wav',5:'hitc5_gavel-desk.wav',6:'hitc6_thud1.wav'}
random.seed(20261119);order=list(H);random.shuffle(order)
def run(a):subprocess.run(['ffmpeg','-y','-v','error']+a,check=True)
def rd(f):
    r=subprocess.run(['ffmpeg','-v','error','-i',f,'-ac','1','-ar','48000','-f','f32le','-'],capture_output=True);return np.frombuffer(r.stdout,dtype=np.float32)
def onset(f):
    x=np.abs(rd(f));pk=x.max();return int(np.argmax(x>pk*10**(-30/20)))/48000  # first sample within 30 dB of peak
RISER_PEAK=2.774;CUT=2.5  # clip-relative cut time (reel 9.5 s, frame 285)
info=[];segs=[]
for n,k in enumerate(order,1):
    f=D+H[k];on=onset(f);st=CUT-on
    # riser1.wav already at -19 dBFS peak (-13 + level -6); hit at -15 (-13 + level -2)
    run(['-i','ops/scratch/pic/riser1.wav','-i',f,'-filter_complex',
     f"[0:a]aformat=sample_rates=48000:channel_layouts=stereo,atrim=start={RISER_PEAK-CUT:.3f},asetpts=PTS-STARTPTS[r];"
     f"[1:a]aformat=sample_rates=48000:channel_layouts=stereo,volume=-14dB,adelay={int(round(st*1000))}|{int(round(st*1000))}[h];"
     "[r][h]amix=inputs=2:normalize=0,apad=whole_dur=3.5,atrim=0:3.5[o]",'-map','[o]','-c:a','pcm_s24le',W+f'a{n}.wav'])
    run(['-ss','7.0','-i',R,'-t','3.5','-i',W+f'a{n}.wav','-map','0:v','-map','1:a','-vf','fps=30','-c:v','libx264','-crf','16','-pix_fmt','yuv420p','-c:a','aac','-b:a','256k','-ar','48000','-t','3.5',W+f's{n}.mp4'])
    segs.append(W+f's{n}.mp4');info.append(dict(rep=n,hit=k,file=H[k],onset_in_file=round(on,4),hit_start=round(st,4)))
run(['-f','lavfi','-i','color=black:s=1920x1080:r=30:d=0.5','-f','lavfi','-i','anullsrc=r=48000:cl=stereo','-t','0.5','-c:v','libx264','-pix_fmt','yuv420p','-c:a','aac',W+'gap.mp4'])
lst=[]
for i,s in enumerate(segs):
    lst.append(s)
    if i<len(segs)-1:lst.append(W+'gap.mp4')
open(W+'list.txt','w').write(''.join(f"file '{os.path.abspath(p).replace(chr(92),'/')}'\n" for p in lst))
run(['-f','concat','-safe','0','-i',W+'list.txt','-c:v','libx264','-crf','16','-pix_fmt','yuv420p','-c:a','aac','-b:a','256k','-ar','48000','bible/sound-kit-hit-blind.mp4'])
json.dump(info,open(W+'info.json','w'),indent=1);print(json.dumps(info))
