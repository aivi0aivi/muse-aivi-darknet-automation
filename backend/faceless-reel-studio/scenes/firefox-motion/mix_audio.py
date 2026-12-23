# -*- coding: utf-8 -*-
import json, subprocess, os
t = json.load(open('timings.json'))
starts = t['starts']
STUDIO = os.path.expanduser('~/workspace/faceless-reel-studio')
inputs = ['-i','audio/voice.mp3','-stream_loop','-1','-i',f'{STUDIO}/assets/music/soft-pad-calm.mp3']
filters = ['[0:a]volume=1.0[voice]','[1:a]atrim=0:233.35,volume=0.10,afade=t=in:d=2,afade=t=out:st=230:d=3[music]']
labels = ['[voice]','[music]']
idx = 2
for i,st in enumerate(starts):
    if i>0:
        inputs += ['-i',f'{STUDIO}/assets/sfx/whoosh.mp3']
        filters.append(f'[{idx}:a]adelay={int(st*1000)}|{int(st*1000)},volume=0.35[w{i}]')
        labels.append(f'[w{i}]'); idx+=1
    inputs += ['-i',f'{STUDIO}/assets/sfx/pop.mp3']
    pt = int((st+1.7)*1000)
    filters.append(f'[{idx}:a]adelay={pt}|{pt},volume=0.4[p{i}]')
    labels.append(f'[p{i}]'); idx+=1
filters.append(''.join(labels)+f'amix=inputs={len(labels)}:duration=first:normalize=0,alimiter=limit=0.95[aout]')
cmd = ['ffmpeg','-y','-v','error']+inputs+['-filter_complex',';'.join(filters),'-map','[aout]','-t','233.35','-c:a','aac','-b:a','160k','audio/final.m4a']
print('inputs',idx)
subprocess.run(cmd,check=True)
print('audio/final.m4a done')
