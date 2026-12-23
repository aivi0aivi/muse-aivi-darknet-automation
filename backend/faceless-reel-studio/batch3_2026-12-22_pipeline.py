# -*- coding: utf-8 -*-
"""AIVI Batch 3 (22 Dec 2026) — Google RCS Short + WeChat Short.
Voice 1 TTS per sentence, dark-neon composition via qa_layout_fix.build
(object per scene from VISUAL-PLAN.md mapping), music+SFX mix, thumbnail, frames.
Usage: python3 batch3_2026-12-22_pipeline.py <project> <stage>
Stages: data voice build html thumb frames  (rendering is separate, via the render-lock queue)
"""
import json, os, re, html, subprocess, sys, shutil, concurrent.futures

STUDIO = os.path.expanduser('~/workspace/faceless-reel-studio')
GOAL = os.path.expanduser('~/workspace/goals/startups-ke-liye-cyber-security-business')
FILES = os.path.join(GOAL, 'files')
VOICE = 'avocado_v2:vdc_31875_hi_in_0c994afa'

PROJECTS = {
 'google-rcs-short': dict(
   script='AIVI-Short-Script-Google-Messages-RCS-Zero-Click-2026-12-22.md',
   topic='RCS ZERO-CLICK', out='AIVI-Short-Google-Messages-RCS-Zero-Click',
   title='Bina Tap Kiye Phone Ke Andar Code? Google Messages RCS Chain Samjho!',
   thumb_lines=[('BINA TAP', '#F8FAFC'), ('CODE?', '#EF4444')], thumb_kick='bina tap kiye?',
   thumb_emoji='💬', thumb_label='RCS ZERO-CLICK', thumb_sub='message se code?', thumb_pill='UPDATE KARO',
   objects=['chat','door','warning','chains','doc','folder','box','code','stop','download',
            'trap','search','globe','phone','list','door','chains','lock','card','update',
            'gear','store','calendar','cross','key','shield','chat','bell']),
 'wechat-short': dict(
   script='AIVI-Short-Script-WeChat-Friend-Request-Zero-Click-2026-12-22.md',
   topic='WECHAT ZERO-CLICK', out='AIVI-Short-WeChat-Friend-Request-Zero-Click',
   title='Friend Request Accept Hi Nahi Ki, Phir Bhi App Ke Andar Code? WeChat Zero-Click',
   thumb_lines=[('ACCEPT NAHI,', '#F8FAFC'), ('CODE CHALA?', '#EF4444')], thumb_kick='accept hi nahi ki?',
   thumb_emoji='👤', thumb_label='WECHAT ZERO-CLICK', thumb_sub='bina chhue code?', thumb_pill='8.0.80+ SAFE',
   objects=['chat','bell','gear','chains','search','hood','box','tag','server','pin',
            'phone','cloud','server','user','link','list','bug','download','ghost','bolt',
            'browser','shield','question','cross','mail','shield','tag','chat']),
}

def proj_dir(name):
    d = os.path.join(STUDIO, 'scenes', name)
    for sub in ['audio', 'fonts', 'frames']:
        os.makedirs(os.path.join(d, sub), exist_ok=True)
    src = os.path.join(STUDIO, 'scenes', 'fix-cisco-short')
    for f in os.listdir(os.path.join(src, 'fonts')):
        dst = os.path.join(d, 'fonts', f)
        if not os.path.exists(dst):
            shutil.copy(os.path.join(src, 'fonts', f), dst)
    for f in ['hyperframes.json', 'package.json']:
        dst = os.path.join(d, f)
        if not os.path.exists(dst):
            shutil.copy(os.path.join(src, f), dst)
    json.dump({"style": "dark-neon",
               "wajah": "technical zero-click chain — Style 2 Dark Neon Terminal per the 3-style rule"},
              open(os.path.join(d, 'style.json'), 'w'), ensure_ascii=False)
    return d

def parse(name, cfg):
    t = open(os.path.join(FILES, cfg['script']), encoding='utf-8').read()
    sents = re.findall(r'^Sentence: (.+)$', t, re.M)
    raw_subs = re.findall(r'^Subtitle: (.+)$', t, re.M)
    visuals = re.findall(r'^Visual Idea: (.+)$', t, re.M)
    # titles: VISUAL-PLAN.md scene table first (that is final), otherwise from the script visual
    plan = open(os.path.join(STUDIO, 'scenes', name, 'VISUAL-PLAN.md'), encoding='utf-8').read()
    titles = re.findall(r'^\| \d+ \| ([^|]+) \|', plan, re.M)
    titles = [x.strip() for x in titles]
    assert len(sents) == 28, (name, len(sents))
    assert len(raw_subs) == 28 and len(visuals) == 28, (len(raw_subs), len(visuals))
    assert len(titles) == 28, (name, len(titles), titles)
    assert len(cfg['objects']) == 28
    scenes = []
    for i in range(28):
        cap = html.escape(raw_subs[i])
        cap = re.sub(r'\*\*(.+?)\*\*', r'<b>\1</b>', cap)
        scenes.append(dict(sentence=sents[i], subtitle=raw_subs[i].replace('**', ''),
                           cap=cap, title=titles[i], visual=visuals[i],
                           obj=cfg['objects'][i]))
    return scenes

def stage_data(name, cfg):
    d = proj_dir(name)
    scenes = parse(name, cfg)
    json.dump(scenes, open(os.path.join(d, 'scenes.json'), 'w'), ensure_ascii=False, indent=1)
    print(name, len(scenes), 'scenes')
    for i, s in enumerate(scenes, 1):
        print(i, '|', s['title'], '|', s['obj'], '|', s['subtitle'][:70])

def stage_voice(name, cfg):
    d = proj_dir(name)
    scenes = json.load(open(os.path.join(d, 'scenes.json')))
    def one(i):
        out = os.path.join(d, 'audio', f's{i+1:02d}.mp3')
        if os.path.exists(out) and os.path.getsize(out) > 5000:
            return i, 'cached'
        for attempt in range(3):
            r = subprocess.run(['/opt/hatch/bin/tts', 'speak', '--voice', VOICE, '--language', 'hi',
                                '--speed', '95', '--output', out, '--text-stdin'],
                               input=scenes[i]['sentence'].encode(), capture_output=True, timeout=240)
            if r.returncode == 0 and os.path.exists(out) and os.path.getsize(out) > 5000:
                return i, 'ok'
        return i, 'FAIL ' + (r.stdout + r.stderr).decode(errors='ignore')[-300:]
    fails = []
    with concurrent.futures.ThreadPoolExecutor(max_workers=6) as ex:
        for i, st in ex.map(one, range(len(scenes))):
            print(name, i + 1, st, flush=True)
            if st.startswith('FAIL'):
                fails.append(i + 1)
    if fails:
        raise SystemExit(f'TTS FAIL scenes {fails}')
    durs = []
    for i in range(len(scenes)):
        r = subprocess.run(['ffprobe', '-v', 'error', '-show_entries', 'format=duration',
                            '-of', 'csv=p=0', os.path.join(d, 'audio', f's{i+1:02d}.mp3')],
                           capture_output=True, text=True)
        durs.append(float(r.stdout.strip()))
    json.dump(durs, open(os.path.join(d, 'audio', 'durs.json'), 'w'))
    print(name, 'voice total', round(sum(durs), 1), 's')

def stage_build(name, cfg):
    """timings + voice.mp3 (loudnorm -16) + final.m4a (music+SFX)."""
    d = proj_dir(name)
    durs = json.load(open(os.path.join(d, 'audio', 'durs.json')))
    GAP = 0.38
    starts, t = [], 0.0
    for du in durs:
        starts.append(round(t, 2)); t += du + GAP
    total = round(t - GAP + 1.2, 2)
    ends = [round(starts[i + 1], 2) if i + 1 < len(starts) else total for i in range(len(starts))]
    json.dump({'starts': starts, 'ends': ends, 'total': total, 'durs': durs},
              open(os.path.join(d, 'timings.json'), 'w'))
    inputs, filters, labels = [], [], []
    for i in range(len(durs)):
        inputs += ['-i', os.path.join(d, 'audio', f's{i+1:02d}.mp3')]
        filters.append(f'[{i}:a]aresample=44100,apad=pad_dur={GAP}[a{i}]')
        labels.append(f'[a{i}]')
    filters.append(''.join(labels) + f'concat=n={len(durs)}:v=0:a=1,loudnorm=I=-16:TP=-1.5:LRA=11,apad=pad_dur=1.2[voice]')
    subprocess.run(['ffmpeg', '-y', '-v', 'error'] + inputs + ['-filter_complex', ';'.join(filters),
                   '-map', '[voice]', '-t', str(total), '-c:a', 'libmp3lame', '-b:a', '160k',
                   os.path.join(d, 'audio', 'voice.mp3')], check=True)
    # final.m4a: voice + soft music + whoosh/pop (like the fix_pipeline mix)
    inputs = ['-i', os.path.join(d, 'audio', 'voice.mp3'), '-stream_loop', '-1',
              '-i', os.path.join(STUDIO, 'assets/music/soft-pad-calm.mp3')]
    filters = ['[0:a]volume=1.0[voice]',
               f'[1:a]atrim=0:{total},volume=0.08,afade=t=in:d=2,afade=t=out:st={total-3}:d=3[music]']
    labels = ['[voice]', '[music]']; idx = 2
    for i, st in enumerate(starts):
        if i > 0:
            inputs += ['-i', os.path.join(STUDIO, 'assets/sfx/whoosh.mp3')]
            filters.append(f'[{idx}:a]adelay={int(st*1000)}|{int(st*1000)},volume=0.30[w{i}]')
            labels.append(f'[w{i}]'); idx += 1
        inputs += ['-i', os.path.join(STUDIO, 'assets/sfx/pop.mp3')]
        pt = int((st + 0.9) * 1000)
        filters.append(f'[{idx}:a]adelay={pt}|{pt},volume=0.35[p{i}]')
        labels.append(f'[p{i}]'); idx += 1
    filters.append(''.join(labels) + f'amix=inputs={len(labels)}:duration=first:normalize=0,alimiter=limit=0.95[aout]')
    subprocess.run(['ffmpeg', '-y', '-v', 'error'] + inputs + ['-filter_complex', ';'.join(filters),
                    '-map', '[aout]', '-t', str(total), '-c:a', 'aac', '-b:a', '160k',
                    os.path.join(d, 'final.m4a')], check=True)
    print(name, 'total', total, 's =', round(total / 60, 2), 'min, final.m4a ready')

def stage_html(name, cfg):
    """Seed index.html (title/caption/timing), then qa_layout_fix.build dark-neon.
    The object comes from each scene's visual-plan mapping (pick_object monkeypatch)."""
    d = proj_dir(name)
    scenes = json.load(open(os.path.join(d, 'scenes.json')))
    t = json.load(open(os.path.join(d, 'timings.json')))
    starts, ends, total = t['starts'], t['ends'], t['total']
    secs = []
    for i, s in enumerate(scenes):
        secs.append(f'<section class="scene clip" id="sc{i+1}" data-start="{starts[i]:.2f}" '
                    f'data-duration="{ends[i]-starts[i]:.2f}" data-track-index="0">'
                    f'<div class="title">{html.escape(s["title"])}</div>'
                    f'<div class="caption"><span>{s["cap"]}</span></div></section>')
    seed = (f'<!doctype html><html><head><meta charset="UTF-8"/></head><body>'
            f'<div id="root" data-composition-id="main" data-start="0" data-duration="{total}" '
            f'data-width="1080" data-height="1920"><div id="topic">{html.escape(cfg["topic"])}</div>'
            + ''.join(secs) + '</div></body></html>')
    # back up the old seed/build, then write the seed (qa_layout_fix will create index-old-layout)
    idx = os.path.join(d, 'index.html')
    if os.path.exists(idx):
        shutil.copy(idx, os.path.join(d, 'index-prev.html'))
    old = os.path.join(d, 'index-old-layout.html')
    if os.path.exists(old):
        os.remove(old)
    open(idx, 'w', encoding='utf-8').write(seed)
    sys.path.insert(0, STUDIO)
    import qa_layout_fix
    objs = [s['obj'] for s in scenes]
    counter = {'i': 0}
    def pick(text, i, used):
        o = objs[counter['i']]; counter['i'] += 1
        return o
    qa_layout_fix.pick_object = pick
    qa_layout_fix.build(name)
    doc = open(idx, encoding='utf-8').read()
    # the flip transform clashes with the GSAP animation and makes the object vanish (caught in frame check) — remove it
    doc = doc.replace(' transform="translate(1000 0) scale(-1 1)"', '')
    open(idx, 'w', encoding='utf-8').write(doc)
    assert 'CYBER SECURITY • HINDI MEIN' not in doc and 'HINDI MEIN' not in doc, 'footer found!'
    assert not re.search(r'[\u0900-\u097F]', doc), 'Devanagari found on screen!'
    print(name, 'html ready, no footer, no Devanagari, scenes', len(scenes), 'total', total)

def stage_thumb(name, cfg):
    from PIL import Image, ImageDraw, ImageFont
    W, H = 1080, 1920
    img = Image.new('RGB', (W, H), (2, 6, 23))
    dr = ImageDraw.Draw(img, 'RGBA')
    for x in range(0, W, 4):
        dr.line([(x, 0), (x, H)], fill=(2, 6, 23))
    dr.ellipse([620, -260, 1420, 540], fill=(239, 68, 68, 70))
    dr.ellipse([-340, 1320, 460, 2120], fill=(37, 99, 235, 80))
    def cond(fs): return ImageFont.truetype(os.path.join(STUDIO, 'scenes', name, 'fonts/NotoSansDisplay-CondensedBold.ttf'), fs)
    def sansb(fs): return ImageFont.truetype(os.path.join(STUDIO, 'scenes', name, 'fonts/NotoSans-Bold.ttf'), fs)
    def serif(fs): return ImageFont.truetype(os.path.join(STUDIO, 'scenes', name, 'fonts/NotoSerifDisplay-Italic.ttf'), fs)
    dr.ellipse([64, 72, 92, 100], fill=(239, 68, 68))
    dr.text((108, 64), 'AIVI DARKNET', font=sansb(44), fill=(248, 250, 252))
    dr.rounded_rectangle([64, 150, 64 + 34 * len(cfg['topic']), 228], radius=39, fill=(127, 29, 29))
    dr.text((102, 168), cfg['topic'], font=sansb(38), fill=(252, 165, 165))
    dr.text((64, 300), cfg['thumb_kick'], font=serif(82), fill=(56, 189, 248))
    y = 415
    for txt, col in cfg['thumb_lines']:
        fs = 210 if len(txt) <= 8 else (168 if len(txt) <= 12 else 138)
        dr.text((60, y), txt, font=cond(fs), fill=tuple(int(col[i:i+2], 16) for i in (1, 3, 5)))
        y += fs + 22
    card = Image.new('RGBA', (780, 620), (0, 0, 0, 0)); cd = ImageDraw.Draw(card)
    cd.rounded_rectangle([10, 10, 770, 610], radius=48, fill=(15, 23, 42, 255), outline=(56, 189, 248, 255), width=4)
    cd.text((390, 50), cfg['thumb_emoji'], font=ImageFont.truetype('/usr/share/fonts/truetype/noto/NotoColorEmoji.ttf', 109), anchor='ma', embedded_color=True)
    cd.text((390, 250), cfg['thumb_label'], font=sansb(50), fill=(248, 250, 252), anchor='ma')
    cd.text((390, 325), cfg['thumb_sub'], font=serif(50), fill=(203, 213, 225), anchor='ma')
    cd.rounded_rectangle([140, 440, 640, 535], radius=48, fill=(239, 68, 68))
    cd.text((390, 462), cfg['thumb_pill'], font=sansb(46), fill=(255, 255, 255), anchor='ma')
    card = card.rotate(3, expand=True, resample=Image.BICUBIC)
    img.paste(card, (140, 1010), card)
    out = os.path.join(FILES, cfg['out'] + '-Thumbnail.jpg')
    img.save(out, quality=92)
    print(name, 'thumb', out)

def stage_frames(name, cfg):
    d = proj_dir(name)
    t = json.load(open(os.path.join(d, 'timings.json'))); total = t['total']
    vid = os.path.join(FILES, cfg['out'] + '.mp4')
    times = [3] + [int(x) for x in range(30, int(total), 30)] + [int(total) - 3]
    for sec in times:
        subprocess.run(['ffmpeg', '-y', '-v', 'error', '-ss', str(sec), '-i', vid, '-frames:v', '1',
                        '-vf', 'scale=480:-1', os.path.join(d, 'frames', f'f{sec}.jpg')], check=True)
    cols = 4; rows = (len(times) + cols - 1) // cols
    subprocess.run(['ffmpeg', '-y', '-v', 'error', '-i', vid, '-vf',
                    f'fps=1/30,scale=480:-1,tile={cols}x{rows}',
                    '-frames:v', '1', os.path.join(d, 'frames', 'contact.jpg')], check=True)
    print(name, 'frames', times)

STAGES = dict(data=stage_data, voice=stage_voice, build=stage_build, html=stage_html,
              thumb=stage_thumb, frames=stage_frames)
if __name__ == '__main__':
    name, stage = sys.argv[1], sys.argv[2]
    cfg = PROJECTS[name]
    if stage == 'prep':
        for st in ['data', 'voice', 'build', 'html', 'thumb']:
            print('===', name, st, flush=True); STAGES[st](name, cfg)
    else:
        STAGES[stage](name, cfg)
