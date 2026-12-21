import sys,json,os,base64,urllib.request
key=open(os.path.expanduser('~/.elevenlabs/api_key.txt')).read().strip()
def post(path,body):
    r=urllib.request.Request('https://api.elevenlabs.io'+path,json.dumps(body).encode(),{'xi-api-key':key,'Content-Type':'application/json'})
    return json.load(urllib.request.urlopen(r))
desc=sys.argv[1]; textf=sys.argv[2]; out=sys.argv[3]
text=open(textf,encoding='utf-8').read().strip()
res=post('/v1/text-to-voice/design',{'voice_description':desc,'text':text,'model_id':'eleven_ttv_v3','auto_generate_text':False})
os.makedirs(out,exist_ok=True)
for i,p in enumerate(res['previews']):
    open(f'{out}/p{i}.mp3','wb').write(base64.b64decode(p['audio_base_64']))
    print(i,p['generated_voice_id'],p.get('duration_secs'))
json.dump([p['generated_voice_id'] for p in res['previews']],open(out+'/ids.json','w'))
