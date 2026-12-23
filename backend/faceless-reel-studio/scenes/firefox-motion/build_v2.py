# -*- coding: utf-8 -*-
import json, subprocess
durs=json.load(open('audio_v2/durs.json'))
GAP=0.38
starts=[]; t=0.0
for d in durs:
    starts.append(round(t,2)); t+=d+GAP
total=round(t-GAP+1.2,2)
ends=[round(starts[i+1],2) if i+1<len(starts) else total for i in range(len(starts))]
json.dump({"starts":starts,"ends":ends,"total":total,"durs":durs},open('timings_v2.json','w'))
# concat voice with silence gaps
inputs=[]; filters=[]; labels=[]
for i in range(len(durs)):
    inputs+=['-i',f'audio_v2/s{i+1:02d}.wav']
    filters.append(f'[{i}:a]aresample=44100,apad=pad_dur={GAP}[a{i}]')
    labels.append(f'[a{i}]')
filters.append(''.join(labels)+f'concat=n={len(durs)}:v=0:a=1,loudnorm=I=-16:TP=-1.5:LRA=11,apad=pad_dur=1.2[voice]')
subprocess.run(['ffmpeg','-y','-v','error']+inputs+['-filter_complex',';'.join(filters),'-map','[voice]','-t',str(total),'-c:a','libmp3lame','-b:a','160k','audio_v2/voice.mp3'],check=True)
print('total',total,'min',round(total/60,2))
