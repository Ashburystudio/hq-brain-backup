import os,json,urllib.request
key=open(os.path.expanduser('~/.elevenlabs/api_key.txt')).read().strip()
names={1:('Calm storyteller US','calm'),2:('Suspense hush US','susp'),3:('Deliberate gravitas US','delib'),4:('Deep British narrator','brit')}
out={}
for n,(nm,desc) in names.items():
    ids=json.load(open(f'ops/scratch/vd{n}/ids.json'))
    d={1:'A calm deliberate suspenseful male storyteller.',2:'A hushed suspenseful male storyteller.',3:'A deliberate authoritative male storyteller.',4:'A deep calm British male storyteller.'}[n]
    r=urllib.request.Request('https://api.elevenlabs.io/v1/text-to-voice',json.dumps({'voice_name':'VD '+nm,'voice_description':d,'generated_voice_id':ids[0]}).encode(),{'xi-api-key':key,'Content-Type':'application/json'})
    out[n]=json.load(urllib.request.urlopen(r))['voice_id']; print(n,out[n])
json.dump(out,open('ops/scratch/voices.json','w'))
