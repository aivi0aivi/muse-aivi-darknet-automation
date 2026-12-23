# -*- coding: utf-8 -*-
import json, subprocess, os
t=json.load(open('timings_v2.json')); starts=t['starts']; total=t['total']
STUDIO=os.path.expanduser('~/workspace/faceless-reel-studio')
inputs=['-i','audio_v2/voice.mp3','-stream_loop','-1','-i',f'{STUDIO}/assets/music/soft-pad-calm.mp3']
filters=['[0:a]volume=1.0[voice]',f'[1:a]atrim=0:{total},volume=0.08,afade=t=in:d=2,afade=t=out:st={total-3}:d=3[music]']
labels=['[voice]','[music]']; idx=2
for i,st in enumerate(starts):
    if i>0:
        inputs+=['-i',f'{STUDIO}/assets/sfx/whoosh.mp3']
        filters.append(f'[{idx}:a]adelay={int(st*1000)}|{int(st*1000)},volume=0.30[w{i}]'); labels.append(f'[w{i}]'); idx+=1
    inputs+=['-i',f'{STUDIO}/assets/sfx/pop.mp3']
    pt=int((st+1.7)*1000)
    filters.append(f'[{idx}:a]adelay={pt}|{pt},volume=0.35[p{i}]'); labels.append(f'[p{i}]'); idx+=1
filters.append(''.join(labels)+f'amix=inputs={len(labels)}:duration=first:normalize=0,alimiter=limit=0.95[aout]')
subprocess.run(['ffmpeg','-y','-v','error']+inputs+['-filter_complex',';'.join(filters),'-map','[aout]','-t',str(total),'-c:a','aac','-b:a','160k','audio_v2/final.m4a'],check=True)
print('mix done')
