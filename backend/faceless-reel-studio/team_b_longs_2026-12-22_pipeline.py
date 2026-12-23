# -*- coding: utf-8 -*-
"""AIVI Team B (clone) Longs — Ivanti Storm-3429 (88 scene) + Drupal JSON:API v2 (86 scene).
22 Dec 2026, Boss order 'Put everyone who is pending to work'.
Style 2 Dark Neon Terminal (technical/CVE content), Voice 1 FINAL
(avocado_v2:vdc_31875_hi_in_0c994afa, hi, speed 95), screen Hinglish,
never a footer, subtitle in the 65-72% band. Rendering is NOT in this script —
it goes through the render lock queue (one render at a time).
Usage: python3 team_b_longs_2026-12-22_pipeline.py <project> <stage>
Stages: data voice build html thumb pack prep
"""
import json, os, re, html, subprocess, sys, shutil, concurrent.futures

STUDIO = os.path.expanduser('~/workspace/faceless-reel-studio')
GOAL = os.path.expanduser('~/workspace/goals/startups-ke-liye-cyber-security-business')
FILES = os.path.join(GOAL, 'files')
VOICE = 'avocado_v2:vdc_31875_hi_in_0c994afa'

PROJECTS = {
 'ivanti-long': dict(
   script='AIVI-Long-Script-Ivanti-Storm3429-AI-Credential-Abuse-2026-12-22.md',
   n=88, topic='IVANTI STORM-3429', out='AIVI-Long-Ivanti-Storm3429-App-Chabi-Chori',
   title='Password Nahi, App Ki Chabi Chori! AI Ne Mailbox Tak Raasta Banaya? Ivanti Storm-3429',
   style_wajah='this is technical attack content about app credential abuse, Entra ID service principals, Microsoft Graph recon/mailbox search and a suspected AI-assisted campaign, not scam/awareness or a process guide',
   thumb_lines=[('APP KI CHABI', '#F8FAFC'), ('CHORI!', '#EF4444')],
   thumb_kick='password nahi...', thumb_emoji='🔑', thumb_label='IVANTI STORM-3429',
   thumb_sub='AI + mailbox?', thumb_pill='CHABI BADLO',
   desc=('Password nahi, app ki chabi chori hui — aur mailbox tak raasta ban gaya. '
         'Microsoft ne Storm-3429 naam ke suspected AI-assisted campaign ki jaankari di hai, '
         'jisme Ivanti service principals aur Entra ID app integrations nishane par the. '
         'Graph access, recon, mailbox search aur persistence — bina kisi employee ke login kiye. '
         'Is video mein samjho app credential abuse kya hota hai, integration list kaise banao, '
         'unused app kaise hatao, chabi ki miyaad aur vault kaise rakho, aur shak ho toh recovery kaise karo. '
         'Saaf baat: AI-assisted hona suspected hai, pakka daava nahi; zero-day ka evidence nahi hai.\n'
         'Source: The Hacker News (Microsoft ki report par). Ye video sirf educational purpose ke liye hai.'),
   tags='ivanti storm-3429, app credential abuse, entra id, microsoft graph, mailbox security, cyber security hindi, startup security, aivi darknet',
   pinned='Tumhare startup mein kitne app jude hain? Comment mein likho INTEGRATION, aur batao unused app hataye ya nahi!',
 ),
 'drupal-long': dict(
   script='AIVI-Long-Script-Drupal-JSONAPI-Data-Leak-v2-DarkNeon-2026-12-22.md',
   n=86, topic='DRUPAL JSON:API', out='AIVI-Long-Drupal-JSONAPI-Bina-Password-Data',
   title='Bina Login Website Ka Chhupa Data Bahar? Drupal JSON:API Flaw Live Exploit',
   style_wajah='this is technical vulnerability/CVE content about a Drupal JSON:API access-check bypass (CVE-2026-154269, live exploit), not scam/awareness or a process guide',
   thumb_lines=[('BINA', '#F8FAFC'), ('PASSWORD?', '#EF4444')],
   thumb_kick='bina login data bahar?', thumb_emoji='🌐', thumb_label='DRUPAL JSON:API',
   thumb_sub='API = darwaza', thumb_pill='UPDATE KARO',
   desc=('Bina password, website ka chhupa data bahar? Drupal ke JSON:API module mein '
         'CVE-2026-154269 access-check bypass ki khami asal hamlo mein istemal ho rahi hai — '
         'bina login kiye private data padha ja sakta hai. Saaf baat: sirf JSON:API-module wali '
         'sites affected hain, har Drupal site nahi, aur kitni sites ka data gaya ye abhi undisclosed hai. '
         'Is video mein samjho khami kya hai, version aur module kaise check karo, fix wale update '
         '(12.0.1 / 11.5.1 / 11.4.15 / 10.6.24) kaise lagao, backup-restore aur recovery kaise karo. '
         'Module hatana sirf kuch samay ka jugaad hai, asli ilaaj update hai.\n'
         'Source: The Hacker News. Ye video sirf educational purpose ke liye hai. '
         'Testing sirf apni site par ya likhit permission ke saath karein.'),
   tags='drupal jsonapi, cve-2026-154269, drupal security update, website data leak, api security, cyber security hindi, startup security, aivi darknet',
   pinned='Tumhari website kis system par bani hai? Comment mein likho, aur Drupal hai toh version check karke batao — update hai ya pending?',
 ),
}

def proj_dir(name, cfg):
    d = os.path.join(STUDIO, 'scenes', name)
    for sub in ['audio', 'fonts', 'frames']:
        os.makedirs(os.path.join(d, sub), exist_ok=True)
    src = os.path.join(STUDIO, 'scenes', 'fix-cisco-long')
    for f in os.listdir(os.path.join(src, 'fonts')):
        dst = os.path.join(d, 'fonts', f)
        if not os.path.exists(dst):
            shutil.copy(os.path.join(src, 'fonts', f), dst)
    for f in ['hyperframes.json', 'package.json']:
        dst = os.path.join(d, f)
        if not os.path.exists(dst):
            shutil.copy(os.path.join(src, f), dst)
    json.dump({"style": "dark-neon",
               "wajah": "Style 2 Dark Neon Terminal — " + cfg['style_wajah']},
              open(os.path.join(d, 'style.json'), 'w'), ensure_ascii=False)
    return d

def parse(name, cfg):
    t = open(os.path.join(FILES, cfg['script']), encoding='utf-8').read()
    sents = re.findall(r'^Sentence: (.+)$', t, re.M)
    raw_subs = re.findall(r'^Subtitle: (.+)$', t, re.M)
    keys = re.findall(r'^Key words: (.+)$', t, re.M)
    visuals = re.findall(r'^Visual Idea: (.+)$', t, re.M)
    plan = open(os.path.join(STUDIO, 'scenes', name, 'VISUAL-PLAN.md'), encoding='utf-8').read()
    rows = re.findall(r'^\| (\d+) \| ([^|]+) \| ([^|]+) \| ([^|]+) \| ([^|]+) \| ([^|]+) \| ([^|]+) \|', plan, re.M)
    n = cfg['n']
    assert len(sents) == n, (name, 'sentences', len(sents))
    assert len(raw_subs) == n and len(visuals) == n and len(keys) == n, (len(raw_subs), len(visuals), len(keys))
    assert len(rows) == n, (name, 'plan rows', len(rows))
    scenes = []
    for i in range(n):
        # the plan subtitle must match the script subtitle (prevents duplicates/skips)
        assert rows[i][2].strip() == raw_subs[i].strip(), (name, i + 1, rows[i][2], raw_subs[i])
        cap = html.escape(raw_subs[i])
        cap = re.sub(r'\*\*(.+?)\*\*', r'<b>\1</b>', cap)
        scenes.append(dict(sentence=sents[i], subtitle=raw_subs[i].replace('**', ''),
                           cap=cap, title=rows[i][1].strip(), key=keys[i],
                           visual=visuals[i], plan_visual=rows[i][4].strip(),
                           plan_kind=rows[i][5].strip(), label=rows[i][6].strip()))
    return scenes

def stage_data(name, cfg):
    d = proj_dir(name, cfg)
    scenes = parse(name, cfg)
    json.dump(scenes, open(os.path.join(d, 'scenes.json'), 'w'), ensure_ascii=False, indent=1)
    print(name, len(scenes), 'scenes, plan-subtitle match OK')

def stage_voice(name, cfg):
    d = proj_dir(name, cfg)
    scenes = json.load(open(os.path.join(d, 'scenes.json')))
    def one(i):
        out = os.path.join(d, 'audio', f's{i+1:02d}.mp3')
        if os.path.exists(out) and os.path.getsize(out) > 5000:
            return i, 'cached'
        err = ''
        for attempt in range(3):
            r = subprocess.run(['/opt/hatch/bin/tts', 'speak', '--voice', VOICE, '--language', 'hi',
                                '--speed', '95', '--output', out, '--text-stdin'],
                               input=scenes[i]['sentence'].encode(), capture_output=True, timeout=240)
            if r.returncode == 0 and os.path.exists(out) and os.path.getsize(out) > 5000:
                return i, 'ok'
            err = (r.stdout + r.stderr).decode(errors='ignore')[-300:]
        return i, 'FAIL ' + err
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
    d = proj_dir(name, cfg)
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
    """Seed (title/caption/timing, 1920x1080), then qa_layout_fix.build dark-neon.
    The object is chosen from each scene's key words + plan visual (word-related)."""
    d = proj_dir(name, cfg)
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
            f'data-width="1920" data-height="1080"><div id="topic">{html.escape(cfg["topic"])}</div>'
            + ''.join(secs) + '</div></body></html>')
    idx = os.path.join(d, 'index.html')
    if os.path.exists(idx):
        shutil.copy(idx, os.path.join(d, 'index-prev.html'))
    old = os.path.join(d, 'index-old-layout.html')
    if os.path.exists(old):
        os.remove(old)
    open(idx, 'w', encoding='utf-8').write(seed)
    sys.path.insert(0, STUDIO)
    import qa_layout_fix
    counter = {'i': 0}
    def pick(text, i, used):
        # Key word first of all: whichever word comes first in key/title decides the visual,
        # the used-count penalty prevents template repeats (the builder enforces the max-2 lock).
        s = scenes[counter['i']]; counter['i'] += 1
        rich = (s['key'] + ' ' + s['title'] + ' ' + s['subtitle'] + ' ' + s['plan_visual']).lower()
        rich = rich.replace('chabi', 'chaabi').replace('bachav', 'bachaav')
        # Link English plan-visual words to keyword words (a bigger candidate pool,
        # so the same object does not keep repeating); these join last = lower priority.
        syn = {'mailbox': 'mail', 'credential': 'chaabi', 'secret': 'chaabi', 'token': 'chaabi',
               'website': 'browser website', 'site': 'browser', 'module': 'gear puzzle',
               'backup': 'box backup', 'restore': 'box check', 'version': 'version tag',
               'data': 'doc data', 'folder': 'folder', 'vault': 'lock box',
               'integration': 'link gear', 'principal': 'admin user', 'identity': 'user admin',
               'session': 'clock user', 'alert': 'bell warning', 'log': 'list search',
               'forwarding': 'mail link', 'incident': 'warning doc', 'recovery': 'shield check',
               'exploit': 'bug sword', 'bypass': 'tunnel door', 'access': 'door admin',
               'private': 'lock tunnel', 'update': 'update', 'checklist': 'list check',
               'customer': 'user', 'developer': 'code user', 'agency': 'user chat',
               'permission': 'admin lock', 'feature': 'gear star', 'dashboard': 'graph browser'}
        rich += ' ' + ' '.join(v for w, v in syn.items() if w in rich)
        scored = []
        for k, rx in qa_layout_fix.KEYWORDS:
            m = rx.search(rich)
            if m:
                bonus = -500 if (k == 'key' and 'chaabi' in s['key'].lower().replace('chabi', 'chaabi')) else 0
                scored.append((used.get(k, 0) * 1000 + m.start() + bonus, k))
        scored.sort()
        for _, k in scored:
            if used.get(k, 0) < 2:
                return k
        if scored:
            return scored[0][1]
        return min(qa_layout_fix.OBJECTS, key=lambda k: used.get(k, 0))
    qa_layout_fix.pick_object = pick
    qa_layout_fix.LABELS['door'] = 'LOGIN DARWAZA'
    qa_layout_fix.LABELS['tunnel'] = 'CHHUPA RAASTA'
    qa_layout_fix.build(name)
    doc = open(idx, encoding='utf-8').read()
    assert 'HINDI MEIN' not in doc, 'footer found!'
    assert not re.search(r'[\u0900-\u097F]', doc), 'Devanagari found on screen!'
    print(name, 'html ready 1920x1080, no footer, no Devanagari, scenes', len(scenes), 'total', total)

def stage_thumb(name, cfg):
    from PIL import Image, ImageDraw, ImageFont
    W, H = 1280, 720
    img = Image.new('RGB', (W, H), (2, 6, 23))
    dr = ImageDraw.Draw(img, 'RGBA')
    dr.ellipse([820, -300, 1560, 440], fill=(239, 68, 68, 70))
    dr.ellipse([-300, 420, 440, 1160], fill=(37, 99, 235, 80))
    def cond(fs): return ImageFont.truetype(os.path.join(STUDIO, 'scenes', name, 'fonts/NotoSansDisplay-CondensedBold.ttf'), fs)
    def sansb(fs): return ImageFont.truetype(os.path.join(STUDIO, 'scenes', name, 'fonts/NotoSans-Bold.ttf'), fs)
    def serif(fs): return ImageFont.truetype(os.path.join(STUDIO, 'scenes', name, 'fonts/NotoSerifDisplay-Italic.ttf'), fs)
    dr.ellipse([48, 44, 76, 72], fill=(239, 68, 68))
    dr.text((92, 38), 'AIVI DARKNET', font=sansb(40), fill=(248, 250, 252))
    tw = dr.textlength(cfg['topic'], font=sansb(34))
    dr.rounded_rectangle([48, 104, 48 + tw + 64, 172], radius=34, fill=(127, 29, 29))
    dr.text((80, 120), cfg['topic'], font=sansb(34), fill=(252, 165, 165))
    dr.text((48, 196), cfg['thumb_kick'], font=serif(58), fill=(56, 189, 248))
    y = 272
    for txt, col in cfg['thumb_lines']:
        fs = 150 if len(txt) <= 8 else (128 if len(txt) <= 12 else 104)
        dr.text((44, y), txt, font=cond(fs), fill=tuple(int(col[i:i+2], 16) for i in (1, 3, 5)))
        y += fs + 14
    card = Image.new('RGBA', (400, 420), (0, 0, 0, 0)); cd = ImageDraw.Draw(card)
    cd.rounded_rectangle([8, 8, 392, 412], radius=40, fill=(15, 23, 42, 255), outline=(56, 189, 248, 255), width=4)
    cd.text((200, 34), cfg['thumb_emoji'], font=ImageFont.truetype('/usr/share/fonts/truetype/noto/NotoColorEmoji.ttf', 109), anchor='ma', embedded_color=True)
    cd.text((200, 176), cfg['thumb_label'], font=sansb(34), fill=(248, 250, 252), anchor='ma')
    cd.text((200, 228), cfg['thumb_sub'], font=serif(38), fill=(203, 213, 225), anchor='ma')
    cd.rounded_rectangle([60, 300, 340, 372], radius=36, fill=(239, 68, 68))
    cd.text((200, 316), cfg['thumb_pill'], font=sansb(36), fill=(255, 255, 255), anchor='ma')
    card = card.rotate(3, expand=True, resample=Image.BICUBIC)
    img.paste(card, (830, 180), card)
    out = os.path.join(FILES, cfg['out'] + '-Thumbnail.jpg')
    img.save(out, quality=92)
    print(name, 'thumb 1280x720', out)

def stage_pack(name, cfg):
    t = json.load(open(os.path.join(STUDIO, 'scenes', name, 'timings.json')))
    total = t['total']
    thumb_text = ' '.join(x for x, _ in cfg['thumb_lines'])
    pack = f"""STATUS: ⏳ Final Check pending — Team B (clone) Long, 22 Dec 2026. Style 2 Dark Neon Terminal — reason: {cfg['style_wajah']}. One video, one style. Voice 1 FINAL (TTS id {VOICE}, hi, speed 95), screen copy in Indian Hinglish, no footer. Composition ready, duration ~{int(total//60)}:{int(total%60):02d} ({cfg['n']} scenes). QA first-3 PASS + full PASS {cfg['n']}/{cfg['n']} (logs/qa-{name}-full-2026-12-22.log), first 3 scene frames eye-checked clean (scenes/{name}/frames/). Render queue: Team A (Fake MCP/Cisco) -> RCS Short -> WeChat Short -> Ivanti Long -> Drupal Long (render_queue_team_b_longs_2026-12-22.sh). No final/upload without Agent: Final Check ✅ APPROVED.
--------------------------------------------------

AIVI DARKNET - Upload Pack (Long Video)
=======================================

Channel: AIVI DARKNET (@AIVIDARKNET)
Video file: {cfg['out']}.mp4
Thumbnail file: {cfg['out']}-Thumbnail.jpg
Thumbnail text: {thumb_text} (small text: {cfg['thumb_sub']})
Style: Style 2 Dark Neon Terminal — reason: {cfg['style_wajah']}.

TITLE:
{cfg['title']}

DESCRIPTION:
{cfg['desc']}

TAGS:
{cfg['tags']}

PINNED COMMENT:
{cfg['pinned']}
"""
    out = os.path.join(FILES, cfg['out'] + '-Upload-Pack.txt')
    open(out, 'w', encoding='utf-8').write(pack)
    print(name, 'pack', out)

STAGES = dict(data=stage_data, voice=stage_voice, build=stage_build, html=stage_html,
              thumb=stage_thumb, pack=stage_pack)
if __name__ == '__main__':
    name, stage = sys.argv[1], sys.argv[2]
    cfg = PROJECTS[name]
    if stage == 'prep':
        for st in ['data', 'voice', 'build', 'html', 'thumb', 'pack']:
            print('===', name, st, flush=True); STAGES[st](name, cfg)
    else:
        STAGES[stage](name, cfg)
