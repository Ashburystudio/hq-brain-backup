import json,random,shutil,subprocess,re
R="../../bible/voice-auditions/round-1/"
asr={**json.load(open("asr-results-11.json")),**json.load(open("asr-results-desmond.json"))}
el=[("el-audition/vivie-powerful-and-commanding.mp3","Vivie - Powerful and Commanding","ElevenLabs Voice Library (direct)","z7U1SjrEq4fDDDriOQEN","eleven_v4_turbo"),
("el-audition/imogen-warm-professional-british-storyteller.mp3","Imogen - Warm & Professional British Storyteller","ElevenLabs Voice Library (direct)","jv41DhCf464zw0TI7I1w","eleven_v4_turbo"),
("el-audition/morgan-deep-powerful-and-confident.mp3","Morgan - Deep, Powerful, and Confident","ElevenLabs Voice Library (direct)","SAxJUlDKRc79XAyeWyMu","eleven_v4_turbo"),
("el-audition/david-documentary.mp3","David - Documentary","ElevenLabs Voice Library (direct)","ppLqTilh7rH7fbUVlXsf","eleven_v4_turbo"),
("el-audition/zane-calm-suspenseful-storyteller.mp3","Zane - Calm, Suspenseful Storyteller","ElevenLabs Voice Library (direct)","G4MBEL8urIiRY12lcDzS","eleven_v4_turbo"),
("el-audition/grant-deep-mature-british-narrator.mp3","Grant - Deep, Mature British Narrator","ElevenLabs Voice Library (direct)","J9gbaR3XWZq9razzBxca","eleven_v4_turbo")]
hf=[("hf-audition/arthur.mp3","Arthur","30fc8796-ceb6-4a66-b3a7-4a145ef7f346",""),
("hf-audition/desmond.mp3","Desmond","563f728c-e249-5a85-97ab-8461e8c09da6",""),
("hf-audition/helena.mp3","Helena","3c2b83c0-2e0a-5ae8-998a-a5fe71b7eccd",""),
("hf-audition/fraser.mp3","Fraser","6705e465-7b52-5915-a1d8-b1222885e01d",""),
("hf-audition/cillian.mp3","Cillian","d8ba9f14-8a24-44db-932b-99e16c45bd32",""),
("hf-audition/ainsley.mp3","Ainsley","731b4ffe-e95e-59f4-8c00-81608936091f","")]
items=[(f,n,p,i,"eleven_v4_turbo"+x) for f,n,p,i,x in [(a,b,c,d,e) for a,b,c,d,e in el]]
items=[(f,n,p,i,m) for f,n,p,i,m in el]+[(f,n,"Higgsfield preset",i,"elevenlabs_v4_turbo"+x) for f,n,i,x in hf]
random.seed(20261118); random.shuffle(items)
words=len(re.findall(r"\S+",open("passage.txt",encoding="utf-8").read()))
key=["# Round 1 key (Sound only; owner listens blind)\n","Settings for all: stability 0.5, similarity 0.75, style 0, speed 1.0. Passage: bible/voice-auditions/passage.txt.\n","| # | Voice | Pool | Voice id | Model / note |","|---|---|---|---|---|"]
meas=["# Round 1 measurements (measurements only)\n",f"Passage: {words} words. Transcript: faster-whisper small.en, compared word by word with passage.txt. Loudness: ffmpeg ebur128 (integrated LUFS, true peak dBTP, LRA).",
"Mismatches shown as passage -> heard. 'seventy -> 70' and 'car maker -> carmaker' are spelling/format differences only, not mispronunciations.\n",
"| # | Length (s) | WPM | Word match | Mismatches | Integrated LUFS | True peak dBTP | LRA |","|---|---|---|---|---|---|---|---|"]
for k,(f,n,p,i,m) in enumerate(items,1):
    d=f"{k:02d}.mp3"; shutil.copy(f,R+d)
    dur=float(subprocess.check_output(["ffprobe","-v","error","-show_entries","format=duration","-of","csv=p=0",R+d]).strip())
    e=subprocess.run(["ffmpeg","-nostats","-i",R+d,"-af","ebur128=peak=true","-f","null","-"],capture_output=True,text=True).stderr
    s=e[e.rfind("Summary:"):]
    I=re.search(r"I:\s+(-?[\d.]+) LUFS",s).group(1); LRA=re.search(r"LRA:\s+(-?[\d.]+) LU",s).group(1); TP=re.search(r"Peak:\s+(-?[\d.]+) dBFS",s).group(1)
    a=asr[f]; mm="; ".join(f"{x} -> {y or '(missing)'}" for x,y in a["mismatches"]) or "none"
    key.append(f"| {d[:2]} | {n} | {p} | {i} | {m} |")
    meas.append(f"| {d[:2]} | {dur:.1f} | {words/dur*60:.0f} | {a['ratio']*100:.1f}% | {mm} | {I} | {TP} | {LRA} |")
open(R+"key.md","w",encoding="utf-8").write("\n".join(key)+"\n")
open(R+"measurements.md","w",encoding="utf-8").write("\n".join(meas)+"\n")
