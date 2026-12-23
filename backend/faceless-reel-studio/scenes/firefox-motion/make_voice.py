# -*- coding: utf-8 -*-
import subprocess, json, os
from tts_texts import T
PIPER=os.path.expanduser('~/workspace/faceless-reel-studio/.venv/bin/piper')
MODEL=os.path.expanduser('~/workspace/faceless-reel-studio/.piper-voices/hi_IN-pratham-medium.onnx')
durs=[]
for i,t in enumerate(T):
    out=f'audio_v2/s{i+1:02d}.wav'
    subprocess.run([PIPER,'-m',MODEL,'--length-scale','1.22','--sentence-silence','0.25','-f',out],
                   input=t.encode(),check=True,capture_output=True)
    d=float(subprocess.check_output(['ffprobe','-v','error','-show_entries','format=duration','-of','csv=p=0',out]))
    durs.append(d)
    print(i+1,round(d,2))
json.dump(durs,open('audio_v2/durs.json','w'))
print('total voice',round(sum(durs),1))
