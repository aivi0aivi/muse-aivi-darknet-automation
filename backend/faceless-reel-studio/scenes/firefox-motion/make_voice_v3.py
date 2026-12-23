# -*- coding: utf-8 -*-
import os, subprocess, json, concurrent.futures
from tts_texts import T
os.makedirs('audio_v3', exist_ok=True)
VOICE='avocado_v2:vdc_31875_hi_in_0c994afa'
def one(i):
    out=f'audio_v3/s{i+1:02d}.mp3'
    if os.path.exists(out) and os.path.getsize(out)>5000:
        return i,'cached'
    r=subprocess.run(['/opt/hatch/bin/tts','speak','--voice',VOICE,'--language','hi','--speed','95','--output',os.path.abspath(out),'--text-stdin'],
        input=T[i].encode(), capture_output=True, timeout=180)
    if r.returncode!=0:
        return i,'FAIL '+r.stdout.decode()[-300:]+r.stderr.decode()[-300:]
    return i,'ok'
with concurrent.futures.ThreadPoolExecutor(max_workers=6) as ex:
    for i,st in ex.map(one, range(len(T))):
        print(i+1,st,flush=True)
# durations
durs=[]
for i in range(len(T)):
    r=subprocess.run(['ffprobe','-v','error','-show_entries','format=duration','-of','csv=p=0',f'audio_v3/s{i+1:02d}.mp3'],capture_output=True,text=True)
    durs.append(float(r.stdout.strip()))
json.dump(durs,open('audio_v3/durs.json','w'))
print('total voice',round(sum(durs),1),'s')
