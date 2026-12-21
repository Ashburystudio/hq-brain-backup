import sys,json,re,glob,os,difflib
from faster_whisper import WhisperModel
m=WhisperModel("small.en",device="cpu",compute_type="int8")
ref=open("passage.txt",encoding="utf-8").read()
n=lambda s:re.findall(r"[a-z0-9']+",s.lower().replace("’","'"))
R=n(ref); out={}
for f in sys.argv[1:]:
    import subprocess,numpy as np; a=np.frombuffer(subprocess.run(["ffmpeg","-v","error","-i",f,"-f","f32le","-ac","1","-ar","16000","-"],capture_output=True).stdout,dtype=np.float32); segs,_=m.transcribe(a,language="en")
    t=" ".join(s.text for s in segs); H=n(t)
    sm=difflib.SequenceMatcher(None,R,H,autojunk=False)
    mism=[(" ".join(R[a:b]),"".join(" ".join(H[c:d]))) for op,a,b,c,d in sm.get_opcodes() if op!="equal"]
    out[f]={"ratio":round(sm.ratio(),4),"mismatches":mism}
    print(f,out[f],flush=True)
json.dump(out,open("asr-results.json","w"),indent=1)
