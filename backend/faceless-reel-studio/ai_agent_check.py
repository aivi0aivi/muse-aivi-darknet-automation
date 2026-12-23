# AI Agents series Final Check technical evidence: ffprobe, freezedetect, loudnorm, whisper transcript vs script
# Usage: python3 ai_agent_check.py ai-agent-part1
import subprocess, json, os, re, sys
STUDIO = os.path.expanduser('~/workspace/faceless-reel-studio')
FILES = os.path.expanduser('~/workspace/goals/startups-ke-liye-cyber-security-business/files')
PROJ = {
 'ai-agent-part1': 'AIVI-Long-AI-Agent-Hacking-Part1-Dimaag-Haath-Loop',
 'ai-agent-part2': 'AIVI-Long-AI-Agent-Bug-Bounty-Part2-Asli-Sach',
 'ai-agent-part3': 'AIVI-Long-Skill-File-MCP-Part3-Agent-Ko-Tool-Sikhao',
 'ai-agent-part4': 'AIVI-Long-AI-Model-Choice-Part4-Galat-Choice-Paisa-Waste',
 'ai-agent-part5': 'AIVI-Long-AI-Agent-Roadmap-Part5-Pehle-Safety',
}
name = sys.argv[1]
vid = os.path.join(FILES, PROJ[name] + '.mp4')
d = os.path.join(STUDIO, 'scenes', name)
assert os.path.getsize(vid) > 1000000, vid
r = subprocess.run(['ffprobe', '-v', 'error', '-show_entries', 'format=duration,size',
                    '-show_entries', 'stream=width,height,r_frame_rate,codec_name,codec_type',
                    '-of', 'json', vid], capture_output=True, text=True)
print('FFPROBE', r.stdout)
r = subprocess.run(['ffmpeg', '-i', vid, '-vf', 'freezedetect=n=-60dB:d=2', '-map', '0:v',
                    '-f', 'null', '-'], capture_output=True, text=True)
fr = [l for l in r.stderr.splitlines() if 'freeze_' in l]
print('FREEZE(>=2s) lines:', len(fr)); print('\n'.join(fr[:20]))
r = subprocess.run(['ffmpeg', '-i', vid, '-vn', '-af',
                    'loudnorm=I=-16:TP=-1.5:LRA=11:print_format=json', '-f', 'null', '-'],
                   capture_output=True, text=True)
m = re.search(r'\{\s*"input_i".*?\}', r.stderr, re.S)
print('LOUDNORM', m.group(0) if m else r.stderr[-500:])
# frame samples: start, middle, just before the end
dur = float(json.loads(subprocess.run(['ffprobe','-v','error','-show_entries','format=duration','-of','csv=p=0',vid],capture_output=True,text=True).stdout))
os.makedirs(os.path.join(d,'finalcheck-frames'), exist_ok=True)
for tag, t in [('start', 2), ('mid', dur/2), ('end', dur-8)]:
    out = os.path.join(d, 'finalcheck-frames', tag + '.jpg')
    subprocess.run(['ffmpeg','-y','-v','error','-ss',str(t),'-i',vid,'-frames:v','1','-q:v','3',out], check=True)
    print('FRAME', tag, round(t,1), out, os.path.getsize(out))
sys.path.insert(0, os.path.join(STUDIO, '.venv/lib'))
from faster_whisper import WhisperModel
model = WhisperModel('base', device='cpu', compute_type='int8',
                     download_root=os.path.join(STUDIO, '.whisper-models'))
import numpy as np
raw = subprocess.run(['ffmpeg', '-v', 'error', '-i', vid, '-vn', '-ar', '16000', '-ac', '1',
                      '-f', 'f32le', '-'], capture_output=True).stdout
audio = np.frombuffer(raw, dtype=np.float32)
segs, info = model.transcribe(audio, language='hi', beam_size=1)
text = ' '.join(s.text.strip() for s in segs)
open(os.path.join(d, 'transcript.txt'), 'w').write(text)
scenes = json.load(open(os.path.join(d, 'scenes.json')))
def norm(x): return re.sub(r'[^0-9a-z\u0900-\u097f ]', '', x.lower()).split()
tw = set(norm(text)); missing = []
for i, s in enumerate(scenes, 1):
    roman = s.get('subtitle') or ''
    words = [w for w in norm(roman) if len(w) > 2]
    hit = sum(1 for w in words if w in tw)
    if words and hit / len(words) < 0.45:
        missing.append((i, round(hit / len(words), 2), roman[:70]))
print(f'TRANSCRIPT chars={len(text)} words={len(text.split())} scenes={len(scenes)} low-match={len(missing)}')
for x in missing: print(' LOW', x)
print('FIRST_SUBTITLE', scenes[0].get('subtitle'))
print('LAST_SUBTITLE', scenes[-1].get('subtitle'))
print('TRANSCRIPT_HEAD', text[:300])
print('TRANSCRIPT_TAIL', text[-300:])
