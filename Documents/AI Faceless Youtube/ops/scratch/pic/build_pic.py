import subprocess, os, json, sys
R="C:/Users/robdl/Documents/AI Faceless Youtube"
os.chdir(R)
D="ops/scratch/pic"
SRC="bible/style-test/lock-test/I/"
# slice windows from audition (start,end) per role/variant, found by silencedetect -50 dB
W={"whoosh":[(0,0.626),(1.650,2.202),(3.310,3.859)],
"hit":[(4.889,6.170),(7.104,8.383),(9.319,10.599)],
"tick":[(11.539,11.757),(12.761,12.985),(13.966,14.200)],
"pop":[(15.132,15.322),(16.256,16.466),(17.413,17.612)],
"riser":[(18.564,21.363),(22.264,25.063),(25.965,28.763)],
"sting":[(29.664,30.530),(31.549,32.402),(33.434,34.275)]}
KIT={"whoosh":-8,"hit":-2,"tick":-10,"pop":-8,"riser":-6,"sting":-6}
BASE=-13  # peak dBFS for a role at level_db 0
def run(a):
    r=subprocess.run(["ffmpeg","-hide_banner","-y"]+a,capture_output=True,text=True)
    if r.returncode: print(r.stderr[-1500:]); sys.exit(1)
    return r.stderr
def peak(f):
    s=run(["-i",f,"-af","volumedetect","-f","null","-"])
    for l in s.splitlines():
        if "max_volume" in l: return float(l.split("max_volume:")[1].split()[0])
def peaktime(f):
    # time of max abs sample
    import wave,struct,array
    out=subprocess.run(["ffmpeg","-v","error","-i",f,"-f","s16le","-ac","1","-ar","48000","-"],capture_output=True).stdout
    a=array.array("h"); a.frombytes(out)
    m=max(range(len(a)),key=lambda i:abs(a[i])); return m/48000
info={}
for role,ws in W.items():
    for i,(s,e) in enumerate(ws,1):
        f=f"{D}/{role}{i}_raw.wav"
        s0=max(0,s-0.01); 
        run(["-ss",str(s0),"-to",str(e+0.12),"-i","bible/sound-kit-audition.wav","-af","afade=t=in:d=0.003,afade=t=out:st=%f:d=0.1"%(e+0.12-s0-0.1),"-ar","48000","-ac","2",f])
        p=peak(f); tgt=BASE+KIT[role]; g=tgt-p
        o=f"{D}/{role}{i}.wav"
        run(["-i",f,"-af",f"volume={g:.2f}dB","-ar","48000","-ac","2",o])
        info[f"{role}{i}"]=dict(raw_peak=p,gain=round(g,2),target_peak=tgt,peak_t=round(peaktime(o),3),dur=round(e+0.12-s0,3))
json.dump(info,open(f"{D}/slices.json","w"),indent=1)
# timeline (seconds, video starts 0). slow 0-5, fast 5-10, +1.2s hold of last frame so the sting tail rings
HOLD=1.2; TOTAL=10+HOLD
def placements(v, hitv=None):
    hv = hitv or v
    P=[("whoosh",v,0.0,"onset"),("tick",v,1.5,"onset"),("pop",v,2.5,"onset"),
       ("hit",hv,5.0,"onset"),("riser",v,4.95,"peak"),("sting",v,9.967,"onset")]
    out=[]
    for role,var,t,al in P:
        key=f"{role}{var}"
        st=t-(info[key]["peak_t"] if al=="peak" else 0)
        out.append((role,var,key,t,max(0,st)))
    return out
def render(name,v,hitv=None):
    P=placements(v,hitv)
    ins=["-i",SRC+"motion-test-v2-slow.mp4","-i",SRC+"motion-test-v2-fast.mp4"]
    for _,_,k,_,_ in P: ins+=["-i",f"{D}/{k}.wav"]
    fc="[0:v][1:v]concat=n=2:v=1:a=0,tpad=stop_mode=clone:stop_duration=%s[v];"%HOLD
    labs=[]
    for n,(role,var,k,t,st) in enumerate(P):
        ms=int(round(st*1000))
        fc+=f"[{n+2}:a]adelay={ms}|{ms}[a{n}];"; labs.append(f"[a{n}]")
    fc+="".join(labs)+f"amix=inputs={len(P)}:normalize=0:duration=longest,apad=whole_dur={TOTAL},atrim=0:{TOTAL}[a]"
    run(ins+["-filter_complex",fc,"-map","[v]","-map","[a]","-c:v","libx264","-crf","16","-preset","medium","-pix_fmt","yuv420p","-r","30","-c:a","aac","-b:a","256k","-ar","48000","-t",str(TOTAL),f"bible/{name}.mp4"])
    return P
res={}
for v in (1,2,3): res[f"sound-kit-picture-v{v}"]=render(f"sound-kit-picture-v{v}",v)
res["sound-kit-picture-v2-hit1"]=render("sound-kit-picture-v2-hit1",2,1)
res["sound-kit-picture-v2-hit3"]=render("sound-kit-picture-v2-hit3",2,3)
json.dump(res,open(f"{D}/placements.json","w"),indent=1)
print(json.dumps(info,indent=0)[:2500])
