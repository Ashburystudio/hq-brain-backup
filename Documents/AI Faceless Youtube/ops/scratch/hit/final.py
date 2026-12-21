import subprocess,csv,os
D='library/sfx/openverse/impact/';H='ops/scratch/hit/'
# order, name, trimmed source wav, original file in library
L=[('drop05',H+'c_drop05.wav','ov_drop05-wav_33fba93b.mp3'),
('desk-thud',H+'c_desk-thud.wav','ov_desk-thud-wav_d433de54.mp3'),
('pillow-hit',H+'c_pillow-hit.wav','ov_medium-pillow-hit-wav_4771e464.mp3'),
('book-snap',H+'c_book-snap.wav','ov_book-snap-shut-wav_db82bbf0.mp3'),
('gavel-desk',H+'c_gavel-desk.wav','ov_gavel-on-wooden-desk_04f06253.mp3'),
('thud1',H+'x_thud1.wav','ov_thud1-wav_99d31884.mp3')]
rows={r['file']:r for r in csv.DictReader(open('library/sfx/openverse/credits.csv',encoding='utf-8'))}
new=[];ins=[];fl=[]
for i,(n,src,orig) in enumerate(L,1):
    out=f'{D}hitc{i}_{n}.wav'
    subprocess.run(['ffmpeg','-y','-v','error','-i',src,'-ac','1','-ar','48000','-af','volume=0dB,alimiter=limit=0.89:level=false','-c:a','pcm_s24le',out],check=True)
    # peak-normalise to -1 dBFS
    r=subprocess.run(['ffmpeg','-i',out,'-af','volumedetect','-f','null','-'],capture_output=True,text=True).stderr
    mx=float([l for l in r.splitlines() if 'max_volume' in l][0].split(':')[1].split()[0])
    subprocess.run(['ffmpeg','-y','-v','error','-i',out,'-af',f'volume={-1-mx}dB','-c:a','pcm_s24le','-ar','48000',out+'.tmp.wav'],check=True)
    os.replace(out+'.tmp.wav',out)
    row=dict(rows['impact/'+orig]);row['file']=f'impact/hitc{i}_{n}.wav'
    row['title']=row['title']+' [trimmed to one event, peak -1 dBFS]'
    new.append(row);fl.append(out)
w=csv.DictWriter(open('library/sfx/openverse/credits.csv','a',newline='',encoding='utf-8'),fieldnames=list(new[0].keys()))
for r in new:w.writerow(r)
# audition file: gaps 0.9 s
args=[];fc=[];lab=[]
for i,f in enumerate(fl):
    args+=['-i',f];fc.append(f'[{i}:a]aformat=sample_rates=48000:channel_layouts=stereo[a{i}]')
    lab.append(f'[a{i}]');
    if i<len(fl)-1:
        fc.append(f'aevalsrc=0:d=0.9:s=48000:c=stereo[g{i}]');lab.append(f'[g{i}]')
fc.append(''.join(lab)+f'concat=n={len(lab)}:v=0:a=1[o]')
subprocess.run(['ffmpeg','-y','-v','error']+args+['-filter_complex',';'.join(fc),'-map','[o]','-c:a','pcm_s24le','-ar','48000','bible/hit-candidates-audition.wav'],check=True)
print('ok')
