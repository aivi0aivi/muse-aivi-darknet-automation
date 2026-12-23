# -*- coding: utf-8 -*-
"""AIVI Batch 1 (21 Dec 2026) production pipeline.
Parses ready sentence-by-sentence scripts, Voice 1 TTS per sentence,
premium motion graphics HTML (HyperFrames), music+SFX mix, mux,
thumbnail, frames. Usage: python3 batch1_pipeline.py <project> <stage>
Stages: data voice build html render mix thumb frames all
"""
import json, os, re, html, subprocess, sys, shutil, concurrent.futures

STUDIO = os.path.expanduser('~/workspace/faceless-reel-studio')
GOAL = os.path.expanduser('~/workspace/goals/startups-ke-liye-cyber-security-business')
FILES = os.path.join(GOAL, 'files')
VOICE = 'avocado_v2:vdc_31875_hi_in_0c994afa'

PROJECTS = {
 'keenadu-long': dict(
   script='AIVI-Long-Script-Keenadu-Sasta-Tablet-2026-12-20.md', orient='landscape',
   topic='KEENADU TABLET WARNING', title='Naya Tablet Pehle Din Se Hack? Keenadu Backdoor Ka Poora Sach',
   thumb_lines=[('PEHLE DIN SE', '#1F1B16'), ('HACK?', '#EF4444')], thumb_kick='naya tablet…',
   thumb_emoji='📱', thumb_label='SEALED BOX', thumb_sub='chhupa darwaza?', thumb_pill='FACTORY HACK?',
   out='AIVI-Long-Keenadu-Tablet-Backdoor', default_emoji='📱'),
 'keenadu-short': dict(
   script='AIVI-Short-Script-Keenadu-Sasta-Tablet-2026-12-20.md', orient='portrait',
   topic='KEENADU TABLET', title='Sasta Tablet Factory Se Hi Hack? Reset Bhi Kaam Nahi Karega!',
   thumb_lines=[('FACTORY SE', '#1F1B16'), ('HACK?', '#EF4444')], thumb_kick='sasta tablet…',
   thumb_emoji='📱', thumb_label='SEALED TABLET', thumb_sub='reset bhi kaam nahi?', thumb_pill='2,20,000+ DEVICES',
   out='AIVI-Short-Keenadu-Tablet-Factory-Hack', default_emoji='📱'),
 'mitel-short': dict(
   script='AIVI-Short-Script-Mitel-MiCollab-Office-Phone-2026-12-20.md', orient='portrait',
   topic='MITEL OFFICE PHONE', title='Office Phone Se Company Hack? 15 Kamzoriyan, 8 Live Exploit!',
   thumb_lines=[('HACKER KA', '#1F1B16'), ('DARWAZA?', '#EF4444')], thumb_kick='office phone…',
   thumb_emoji='☎️', thumb_label='MITEL MiCollab', thumb_sub='15 flaws, 8 live exploit', thumb_pill='CVSS 9.9',
   out='AIVI-Short-Mitel-Office-Phone-Hack', default_emoji='☎️'),
 'bitcoin-short': dict(
   script='AIVI-Short-Script-Bitcoin-Taproot-Private-Key-2026-12-20.md', orient='portrait',
   topic='BITCOIN TAPROOT', title='Signature Dekha, Private Key Nikal Aayi? 678 Keys Ka Sach',
   thumb_lines=[('678', '#EF4444'), ('CHAABIYAN?', '#1F1B16')], thumb_kick='signature dekha…',
   thumb_emoji='🔑', thumb_label='PRIVATE KEY', thumb_sub='signature se nikal aayi?', thumb_pill='5.67 BTC CHORI',
   out='AIVI-Short-Bitcoin-Taproot-Private-Key', default_emoji='🔑'),
}

LABELS = {'AIVI-Long-Script-Keenadu-Sasta-Tablet-2026-12-20.md': ['SEALED TABLET', 'KOI CLICK NAHI', 'CHHUPA DARWAZA', 'KEENADU BACKDOOR', 'KAISE BACHEIN?', 'KUCH TABLETS', 'GHABRAO MAT', 'GERMANY WARNING', 'SCREEN PAR WARNING', '15 SECOND BANNER', 'MALWARE KE RAASTE', 'TRAFFIC MODA GAYA', 'SINKHOLE KYA HAI?', 'SARKAR SCREEN PAR', 'BHARAT KI NAHI', 'SABAK SABKE LIYE', 'ANDAR KAISE AAYA?', 'FACTORY SE AAYA', 'FIRMWARE BANATE WAQT', 'FIRMWARE KE ANDAR', 'PEHLE SE DALE APPS', 'HAR APP MEIN COPY', 'FIRMWARE = NEEV', 'NEEV MEIN DARWAZA', 'KASPERSKY AANKDE', '2,20,000+ DEVICES', 'DEVICES KA AANKDA', 'SABSE KHATARNAK', 'SCAN NAHI PAHUNCHTA', 'RESET BHI NAHI', 'DIKHEGA NAYA', 'DATA CHORI KA RISK', 'CAMERA-MIC RISK', "'SAKTA HAI' SAMJHO", 'SAVDHAAN RAHO', 'THAGI SE BACHO', 'ASLI WARNING', 'LINK WALA JHOOTHA', 'PASSWORD = JHOOTHA', 'KUCH MAT DABAO', 'ILAAJ KI BAAT', 'SAAF FIRMWARE UPDATE', 'DO DIN CHECK', 'BANKING MAT KARO', 'PASSWORD MAT DALO', 'BHAROSEMAND DEVICE', 'INTERNET BAND KARO', 'PASSWORD BADLO', 'SAAF FIRMWARE MAANGO', 'KHARIDTE WAQT', 'BRAND DEKHO', 'UPDATE MILTA HAI?', 'SASTA = MAHANGA?', 'PARIVAAR KE LIYE', 'COMPANY KA SABAK', 'SUPPLY CHAIN RISK', 'TEEN SABAK', 'SABAK 1: FACTORY RISK', 'SABAK 2: SAAF UPDATE', 'SABAK 3: JHOOTHA POP-UP', 'GALTI AAPKI NAHI', 'SAVDHAANI HAMARI', 'COMMENT: TABLET', 'AIVI DARKNET', 'SAVDHAAN RAHIYE'], 'AIVI-Short-Script-Keenadu-Sasta-Tablet-2026-12-20.md': ['FACTORY SE HACK?', 'RESET KAAM NAHI', 'GERMANY WARNING', '15 SECOND BANNER', 'KEENADU BACKDOOR', '2,20,000+ DEVICES', 'SCAN-RESET FAIL', 'DATA + CAMERA RISK', 'ASLI WARNING', 'JHOOTHA POP-UP', 'SAAF FIRMWARE UPDATE', 'DO DIN CHECK', 'BANKING ROKO', 'SHAK HO TOH?', 'BRAND + UPDATE CHECK', 'BHAROSEMAND DEVICE', 'GALTI AAPKI NAHI', 'COMMENT: TABLET', 'AIVI DARKNET'], 'AIVI-Short-Script-Bitcoin-Taproot-Private-Key-2026-12-20.md': ['SIGNATURE SE CHAABI', 'SEED DIYA NAHI', 'PRIVATE KEY = CHAABI', 'SIGNATURE = DASTAKHAT', 'CHHUPA RANDOM NUMBER', 'PATTERN = RAAZ KHULA', 'TAPROOT SIGNATURES', '31 CRORE SIGNATURES', '000001 PATTERN', 'RANDOM NAHI THA', '~52 SIGNATURES', '678 WALLETS', 'KEYS USE NAHI HUI', '25 SWEEPS, 5.67 BTC', '55+ INPUT RISK', 'LEDGER FIX AAYA', 'PURANA VERSION RISK', 'FUND MOVE KARO', 'PAKKA NAHI HAI', 'HAR WALLET NAHI', 'SEED PHRASE SAFE THA', 'SOFTWARE KI KHAAMI', 'OFFICIAL UPDATE LO', 'ADDRESS REUSE ROKO', 'SEED MAANGE = FRAUD', 'WALLET UPDATE RAKHO', 'LONG VIDEO DEKHO', 'COMMENT: UPDATE', 'AIVI DARKNET']}

EMOJI_RULES = [
 (r'कैमरा|माइक|camera|microphone', '🎥'), (r'पासवर्ड|password|credential|login|लॉगिन', '🔑'),
 (r'बैंकिंग|banking|पैसा', '🏦'), (r'फ़ैक्टरी|फैक्टरी|factory', '🏭'),
 (r'बॉक्स|box|सील', '📦'), (r'चेतावनी|warning|बैनर|पॉप-अप|pop-up', '⚠️'),
 (r'रिसेट|reset|स्कैन|scan|एंटीवायरस', '🔄'), (r'फ़र्मवेयर|firmware|अपडेट|update|patch|पैच', '🩹'),
 (r'डेटा|data|चोरी|चुरा|harvest', '🗂️'), (r'दरवाज़ा|door|बैकडोर|backdoor|web shell|शेल', '🚪'),
 (r'जर्मनी|सरकार|एजेंसी|CISA|KEV', '🏛️'), (r'सर्वर|server|ट्रैफ़िक|traffic|सिंकहोल', '🖥️'),
 (r'फ़ोन|phone|कॉल|conference|कॉन्फ़रेंस', '☎️'), (r'कमेंट|comment', '💬'),
 (r'सब्सक्राइब|subscribe|AIVI|एआईवीआई', '🎓'), (r'सुरक्षित|safe|बचाव|शील्ड|shield|भरोसेमंद', '🛡️'),
 (r'लिंक|link|क्लिक', '🔗'), (r'ऐप|app', '📲'), (r'टैबलेट|tablet|डिवाइस|device', '📱'),
 (r'कंपनी|office|ऑफ़िस|startup|एडमिन', '🏢'), (r'ख़तरा|खतरा|हैक|hack|हमल|exploit|कमज़ोर|flaw', '🔴'),
 (r'सवाल|कैसे|\?', '❓'), (r'समय|घंटे|सेकंड|दिन|deadline|डेडलाइन', '⏱️'),
]
KICKERS = ['socho zara…', 'asal baat ye hai', 'dhyaan se suno', 'sach ye hai',
           'ab samjho', 'ye point important hai', 'aage badho', 'seedhi baat']
def pick_emoji(text, default):
    for pat, e in EMOJI_RULES:
        if re.search(pat, text, re.I):
            return e
    return default

def parse_script(cfg):
    t = open(os.path.join(FILES, cfg['script'])).read()
    sents = re.findall(r'^Sentence: (.+)$', t, re.M)
    visuals = re.findall(r'^Visual Idea: (.+)$', t, re.M)
    prompts = re.findall(r'^Copy-Paste AI Prompt: (.+)$', t, re.M)
    assert len(sents) == len(visuals) == len(prompts), (len(sents), len(visuals), len(prompts))
    scenes = []
    for i, (s, v, p) in enumerate(zip(sents, visuals, prompts)):
        quoted = re.findall(r"'([^']{2,48})'", v) + re.findall(r'"([^"]{2,48})"', v)
        quoted = [q.strip() for q in quoted if q.strip()]
        key = quoted[0] if quoted else ' '.join(s.split()[:3]).rstrip('।?!')
        words = key.split()
        if len(words) >= 3:
            mid = (len(words) + 1) // 2
            b1, b2 = ' '.join(words[:mid]), ' '.join(words[mid:])
        elif len(words) == 2:
            b1, b2 = words
        else:
            b1, b2 = key, ''
        danger = re.search(r'हैक|ख़तरा|खतरा|चोरी|झूठा|मत |नहीं|warning|exploit|कमज़ोर|backdoor|बैकडोर', s + v, re.I)
        safe = re.search(r'सुरक्षित|बचाव|इलाज|साफ़|साफ |भरोसेमंद|check|चेक|patch|अपडेट|fix|सावधान', s, re.I)
        if safe and not danger:
            color, pill, pc = 'green', 'SAFE STEP', 'green'
        elif danger:
            color, pill, pc = 'red', 'WARNING', 'red'
        else:
            color, pill, pc = 'orange', 'DHYAAN DO', 'orange'
        if re.search(r'कमेंट|comment', s, re.I):
            pill, pc = 'COMMENT KARO', 'orange'
        if re.search(r'सब्सक्राइब|subscribe|सीखते रहो', s, re.I):
            pill, pc, color = 'AIVI DARKNET', 'green', 'green'
        m = re.search(r'showing ([^,.;]+)', p)
        if m:
            label = m.group(1).strip()
        else:
            segs = [x.strip() for x in p.split(',')]
            drop = re.compile(r'premium|cream|bold|typography|accent|animation|lighting|ratio|style|shadow|kinetic|explainer|frame|vertical|background|floating white|end card|end frame', re.I)
            cand = [x for x in segs if x and not drop.search(x)]
            label = cand[0] if cand else cfg['topic']
            label = re.sub(r'^(a|an|one|the)\\s+', '', label, flags=re.I)
        label = re.sub(r'^(A|AN|ONE|THE)\s+', '', label.strip(' "').upper())
        label = ' '.join(label.split()[:4])[:34]
        _labels = LABELS.get(cfg['script'])
        if _labels and i < len(_labels):
            label = _labels[i]
        kicker = KICKERS[i % len(KICKERS)]
        if re.search(r'पहला|दूसरा|तीसरा|step|चेक|checklist', s, re.I):
            kicker = 'practical step'
        if i == 0:
            kicker = 'socho zara…'
        cap = html.escape(s)
        if key and key in s:
            cap = cap.replace(html.escape(key), f'<b>{html.escape(key)}</b>', 1)
        scenes.append(dict(sentence=s, visual=v, prompt=p, kicker=kicker, b1=b1, b2=b2,
                           color=color, emoji=(pick_emoji(s, '') or pick_emoji(v, cfg['default_emoji'])),
                           label=label, sub=(s if len(s) <= 64 else s[:64].rsplit(' ',1)[0] + '…'), pill=pill, pc=pc, cap=cap, key=key))
    return scenes

def proj_dir(name):
    d = os.path.join(STUDIO, 'scenes', 'batch1-' + name)
    os.makedirs(os.path.join(d, 'audio'), exist_ok=True)
    os.makedirs(os.path.join(d, 'fonts'), exist_ok=True)
    os.makedirs(os.path.join(d, 'frames'), exist_ok=True)
    src_fonts = os.path.join(STUDIO, 'scenes', 'batch5-linux', 'fonts')
    for f in os.listdir(src_fonts):
        dst = os.path.join(d, 'fonts', f)
        if not os.path.exists(dst):
            shutil.copy(os.path.join(src_fonts, f), dst)
    for f in ['NotoSansDevanagari-ExtraCondensedBold.ttf', 'NotoSansDevanagari-Bold.ttf',
              'NotoSansDevanagari-Regular.ttf', 'NotoSerifDevanagari-Bold.ttf']:
        dst = os.path.join(d, 'fonts', f)
        if not os.path.exists(dst):
            shutil.copy('/usr/share/fonts/truetype/noto/' + f, dst)
    for f in ['hyperframes.json', 'package.json']:
        dst = os.path.join(d, f)
        if not os.path.exists(dst):
            shutil.copy(os.path.join(STUDIO, 'scenes', 'batch5-linux', f), dst)
    return d

def stage_data(name, cfg):
    d = proj_dir(name)
    scenes = parse_script(cfg)
    json.dump(scenes, open(os.path.join(d, 'scenes.json'), 'w'), ensure_ascii=False, indent=1)
    print(name, len(scenes), 'scenes')
    for i, s in enumerate(scenes, 1):
        print(i, '|', s['b1'], '/', s['b2'], '|', s['emoji'], s['label'], '|', s['sentence'][:60])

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
    print(name, 'total', total, 's =', round(total / 60, 2), 'min')

PILL = {'red': '#EF4444', 'orange': '#F97316', 'green': '#22C55E'}
COL = {'red': '#EF4444', 'orange': '#F97316', 'green': '#16A34A'}

def big_size(text, orient):
    n = max(len(text), 1)
    base = 150 if orient == 'landscape' else 158
    if n <= 8: return base
    if n <= 12: return int(base * 0.82)
    if n <= 16: return int(base * 0.68)
    if n <= 22: return int(base * 0.56)
    return int(base * 0.46)

def stage_html(name, cfg):
    d = proj_dir(name)
    scenes = json.load(open(os.path.join(d, 'scenes.json')))
    t = json.load(open(os.path.join(d, 'timings.json')))
    starts, ends, total = t['starts'], t['ends'], t['total']
    orient = cfg['orient']
    W, H = (1920, 1080) if orient == 'landscape' else (1080, 1920)
    html_scenes, anim = [], []
    for i, (s, st, en) in enumerate(zip(scenes, starts, ends)):
        dur = en - st
        tilt = [-3, 2, -2, 3][i % 4]
        fs1, fs2 = big_size(s['b1'], orient), big_size(s['b2'], orient)
        cap_len = len(s['sentence'])
        cap_fs = 46 if cap_len <= 55 else (40 if cap_len <= 90 else 35)
        bars = ''.join(f'<span class="minibar" id="mb{i+1}{c}"></span>' for c in 'abc')
        html_scenes.append(f'''
<section class="scene clip" id="sc{i+1}" data-start="{st:.2f}" data-duration="{dur:.2f}" data-track-index="0">
  <div class="scenenum">{i+1}</div>
  <div class="textside">
    <div class="serif kick" id="k{i+1}">{html.escape(s['kicker'])}</div>
    <div class="big" id="b{i+1}a" style="font-size:{fs1}px">{html.escape(s['b1'])}</div>
    <div class="big" id="b{i+1}b" style="font-size:{fs2}px;color:{COL[s['color']]}">{html.escape(s['b2'])}</div>
    <div class="beats"><span class="beat" id="beat{i+1}a"></span><span class="beat" id="beat{i+1}b"></span><span class="beat" id="beat{i+1}c"></span><span class="beatbar" id="beatbar{i+1}"></span></div>
  </div>
  <div class="card" id="card{i+1}" style="transform:rotate({tilt}deg)">
    <div class="emoji">{s['emoji']}</div>
    <div class="cardlabel">{html.escape(s['label'])}</div>
    <div class="cardsub">{html.escape(s['sub'])}</div>
    <div class="minibars">{bars}</div>
    <div class="pill" id="pill{i+1}" style="background:{PILL[s['pc']]}">{html.escape(s['pill'])}</div>
  </div>
  <div class="caption"><span style="font-size:{cap_fs}px">{s['cap']}</span></div>
</section>''')
        bt = [round(st + 2.0 + max(0.6, dur - 2.6) * f, 2) for f in (0.05, 0.38, 0.7)]
        beats = '\n'.join(f'tl.fromTo("#beat{i+1}{ch}",{{scale:.3,opacity:.25}},{{scale:1.35,opacity:1,duration:.38,yoyo:true,repeat:1,ease:"back.out(2.2)"}},{x:.2f});' for ch, x in zip('abc', bt))
        mb = '\n'.join(f'tl.fromTo("#mb{i+1}{ch}",{{scaleX:.15}},{{scaleX:1,duration:{max(1.2, dur-2.2):.2f},ease:"sine.inOut",yoyo:true,repeat:1}},{st+1.5+j*0.35:.2f});' for j, ch in enumerate('abc'))
        anim.append(f'''
tl.fromTo("#sc{i+1}",{{opacity:0,filter:"blur(14px)",scale:1.03}},{{opacity:1,filter:"blur(0px)",scale:1,duration:.45,ease:"power2.out"}},{max(0, st-0.25):.2f});
slam("#k{i+1}",{st+0.05:.2f}); slam("#b{i+1}a",{st+0.35:.2f}); slam("#b{i+1}b",{st+0.8:.2f});
pop("#card{i+1}",{st+1.15:.2f});
tl.fromTo("#pill{i+1}",{{scale:2,opacity:0,rotate:-14}},{{scale:1,opacity:1,rotate:-4,duration:.38,ease:"power4.in"}},{st+1.7:.2f});
tl.to("#card{i+1}",{{y:-18,duration:1.15,yoyo:true,repeat:{max(3, int((dur-1.8)/1.15)+1)},ease:"sine.inOut"}},{st+1.8:.2f});
tl.to("#pill{i+1}",{{scale:1.09,duration:.55,yoyo:true,repeat:{max(3, int((dur-2.2)/.55)+1)},ease:"sine.inOut"}},{st+2.2:.2f});
tl.fromTo("#beatbar{i+1}",{{scaleX:0}},{{scaleX:1,duration:{max(1.0, dur-2.4):.2f},ease:"none"}},{st+2.0:.2f});
{beats}
{mb}''')
        if i < len(scenes) - 1:
            anim.append(f'tl.to("#sc{i+1}",{{opacity:0,filter:"blur(12px)",scale:.98,duration:.32,ease:"power2.in"}},{en-0.32:.2f});')
    if orient == 'landscape':
        layout = '''
.textside{position:absolute;left:100px;top:200px;width:1040px}
.card{position:absolute;right:100px;top:190px;width:570px;padding:42px 38px 44px}
.caption{position:absolute;top:812px;left:0;right:0;text-align:center;z-index:40;padding:0 120px}
.scenenum{position:absolute;right:64px;bottom:36px;font-family:Cond;font-size:64px;color:#F5C97B;z-index:5}
#topic{position:absolute;top:44px;right:64px;z-index:50;font-family:SansB,DevB;font-size:30px;color:#B45309;background:#FDE68A;padding:12px 28px;border-radius:999px}
#footer{display:none}'''
    else:
        layout = '''
.textside{position:absolute;left:64px;top:245px;width:952px}
.card{position:absolute;left:125px;top:730px;width:830px;padding:26px 40px 30px}
.emoji{font-size:122px}
.minibars{margin-top:16px}
.pill{margin-top:20px}
.caption{position:absolute;top:1330px;left:0;right:0;text-align:center;z-index:40;padding:0 48px}
.scenenum{position:absolute;right:56px;top:150px;font-family:Cond;font-size:72px;color:#F5C97B;z-index:5}
#topic{position:absolute;top:132px;left:56px;z-index:50;font-family:SansB,DevB;font-size:30px;color:#B45309;background:#FDE68A;padding:12px 28px;border-radius:999px}
#footer{position:absolute;left:0;right:0;top:1680px;text-align:center;font-family:SansB;font-size:34px;letter-spacing:3px;color:#6B5B45;z-index:5}'''
    doc = f'''<!doctype html>
<html lang="hi" data-resolution="{orient}"><head><meta charset="UTF-8"/>
<meta name="viewport" content="width={W}, height={H}"/>
<script src="https://cdn.jsdelivr.net/npm/gsap@3.15.0/dist/gsap.min.js"></script>
<style>
@font-face{{font-family:Cond;src:url(fonts/NotoSansDisplay-CondensedBold.ttf)}}
@font-face{{font-family:DevCond;src:url(fonts/NotoSansDevanagari-ExtraCondensedBold.ttf)}}
@font-face{{font-family:SerifIt;src:url(fonts/NotoSerifDisplay-Italic.ttf)}}
@font-face{{font-family:Sans;src:url(fonts/NotoSans-Regular.ttf)}}
@font-face{{font-family:SansB;src:url(fonts/NotoSans-Bold.ttf)}}
@font-face{{font-family:Dev;src:url(fonts/NotoSansDevanagari-Regular.ttf)}}
@font-face{{font-family:DevB;src:url(fonts/NotoSansDevanagari-Bold.ttf)}}
*{{margin:0;padding:0;box-sizing:border-box}}
html,body{{width:{W}px;height:{H}px;overflow:hidden;background:#FFF6E9;font-family:Sans,Dev,sans-serif}}
#root{{position:relative;width:{W}px;height:{H}px;overflow:hidden;background:radial-gradient(1100px 800px at 88% 5%,#FFE8C2 0%,#FFF6E9 55%),#FFF6E9;color:#1F1B16}}
.clip{{position:absolute;inset:0}}
#progress{{position:absolute;top:0;left:0;height:12px;width:{W}px;background:#F97316;transform-origin:left;z-index:50}}
#badge{{position:absolute;top:52px;left:60px;z-index:50;font-family:SansB;font-size:36px;letter-spacing:2px}}
#badge i{{display:inline-block;width:22px;height:22px;border-radius:50%;background:#F97316;margin-right:14px}}
.decor{{position:absolute;border:5px dashed #F5C97B;border-radius:50%;opacity:.65}}
.scene{{position:absolute;inset:0;opacity:0}}
.kick{{font-size:72px;color:#B45309;margin-bottom:12px}}
.big{{font-family:Cond,DevCond,DevB,sans-serif;line-height:1.04;letter-spacing:0}}
.serif{{font-family:SerifIt,Dev,serif;font-style:italic}}
.card{{background:#fff;border-radius:42px;box-shadow:0 34px 70px rgba(120,72,20,.20);text-align:center;position:absolute}}
.emoji{{font-size:150px;line-height:1.12}}
.cardlabel{{font-family:SansB,DevB;font-size:44px;margin-top:16px;letter-spacing:1px}}
.cardsub{{font-family:Sans,Dev;font-size:35px;color:#6B5B45;margin-top:10px;line-height:1.3}}
.minibars{{margin-top:24px;display:flex;flex-direction:column;gap:12px;align-items:center}}
.minibar{{display:block;height:14px;width:62%;border-radius:999px;background:linear-gradient(90deg,#F97316,#FACC15);transform-origin:left}}
.minibar:nth-child(2){{width:48%;background:linear-gradient(90deg,#FACC15,#22C55E)}}
.minibar:nth-child(3){{width:56%;background:linear-gradient(90deg,#EF4444,#F97316)}}
.pill{{display:inline-block;border-radius:999px;padding:15px 38px;font-family:SansB,DevB;color:#fff;font-size:40px;margin-top:28px}}
.beats{{display:flex;align-items:center;gap:22px;margin-top:38px}}
.beat{{width:34px;height:34px;border-radius:50%;background:#F97316;opacity:.25;display:inline-block}}
.beatbar{{height:14px;width:470px;border-radius:999px;background:linear-gradient(90deg,#F97316,#FACC15);transform-origin:left;display:inline-block}}
.caption span{{display:inline-block;background:#1F1B16;color:#FFF6E9;font-family:SansB,DevB;line-height:1.3;padding:18px 40px;border-radius:28px;max-width:{W-160}px}}
.caption b{{color:#FACC15}}
{layout}
</style></head><body>
<div id="root" data-composition-id="main" data-start="0" data-duration="{total}" data-width="{W}" data-height="{H}">
<div id="progress"></div><div id="badge"><i></i>AIVI DARKNET</div><div id="topic">{cfg['topic']}</div>
<div class="decor" id="decor1" style="width:560px;height:560px;right:-260px;top:150px"></div>
<div class="decor" id="decor2" style="width:420px;height:420px;left:-210px;bottom:90px"></div>
{''.join(html_scenes)}
<div id="footer">CYBER SECURITY • HINDI MEIN</div>
</div>
<script>
window.__timelines=window.__timelines||{{}};
const tl=gsap.timeline({{paused:true}});
tl.fromTo("#progress",{{scaleX:0}},{{scaleX:1,duration:{total},ease:"none"}},0);
tl.to("#decor1",{{rotate:360,duration:60,repeat:12,ease:"none"}},0);
tl.to("#decor2",{{rotate:-360,duration:45,repeat:14,ease:"none"}},0);
function slam(s,t){{tl.fromTo(s,{{y:80,opacity:0,scale:.72}},{{y:0,opacity:1,scale:1,duration:.55,ease:"back.out(1.9)"}},t);}}
function pop(s,t){{tl.fromTo(s,{{scale:.55,opacity:0}},{{scale:1,opacity:1,duration:.5,ease:"back.out(2.0)"}},t);}}
{''.join(anim)}
window.__timelines["main"]=tl;tl.seek(0);
</script></body></html>'''
    open(os.path.join(d, 'index.html'), 'w').write(doc)
    print(name, len(scenes), 'scenes html, total', total)

def stage_render(name, cfg):
    d = proj_dir(name)
    env = dict(os.environ, TMPDIR=os.path.join(STUDIO, '.tmp'), HYPERFRAMES_CACHE_DIR='/hf-cache-aivi')
    os.makedirs(env['TMPDIR'], exist_ok=True)
    r = subprocess.run(['npx', '-y', 'hyperframes@0.10.56', 'render', '--output', 'silent.mp4'],
                       cwd=d, env=env, capture_output=True, text=True, timeout=3600)
    print(r.stdout[-2000:]); print(r.stderr[-2000:])
    if r.returncode != 0 or not os.path.exists(os.path.join(d, 'silent.mp4')):
        raise SystemExit('render failed ' + name)
    print(name, 'render done', os.path.getsize(os.path.join(d, 'silent.mp4')))

def stage_mix(name, cfg):
    d = proj_dir(name)
    t = json.load(open(os.path.join(d, 'timings.json')))
    starts, total = t['starts'], t['total']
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
        pt = int((st + 1.7) * 1000)
        filters.append(f'[{idx}:a]adelay={pt}|{pt},volume=0.35[p{i}]')
        labels.append(f'[p{i}]'); idx += 1
    filters.append(''.join(labels) + f'amix=inputs={len(labels)}:duration=first:normalize=0,alimiter=limit=0.95[aout]')
    subprocess.run(['ffmpeg', '-y', '-v', 'error'] + inputs + ['-filter_complex', ';'.join(filters),
                   '-map', '[aout]', '-t', str(total), '-c:a', 'aac', '-b:a', '160k',
                   os.path.join(d, 'audio', 'final.m4a')], check=True)
    out = os.path.join(FILES, cfg['out'] + '.mp4')
    subprocess.run(['ffmpeg', '-y', '-v', 'error', '-i', os.path.join(d, 'silent.mp4'),
                    '-i', os.path.join(d, 'audio', 'final.m4a'), '-map', '0:v', '-map', '1:a',
                    '-c:v', 'copy', '-c:a', 'copy', '-shortest', out], check=True)
    print(name, 'final', out, os.path.getsize(out))

def stage_thumb(name, cfg):
    from PIL import Image, ImageDraw, ImageFont
    import math
    d = proj_dir(name)
    land = cfg['orient'] == 'landscape'
    W, H = (1280, 720) if land else (1080, 1920)
    img = Image.new('RGB', (W, H), (255, 246, 233)); dr = ImageDraw.Draw(img, 'RGBA')
    for (cx, cy, r) in [(W - 60, 80, 250), (40, H - 60, 200)]:
        for a in range(0, 360, 12):
            x1 = cx + r * math.cos(math.radians(a)); y1 = cy + r * math.sin(math.radians(a))
            x2 = cx + r * math.cos(math.radians(a + 6)); y2 = cy + r * math.sin(math.radians(a + 6))
            dr.line([x1, y1, x2, y2], fill=(245, 201, 123), width=6)
    F = os.path.join(d, 'fonts')
    cond = lambda s: ImageFont.truetype(os.path.join(F, 'NotoSansDisplay-CondensedBold.ttf'), s)
    serif = lambda s: ImageFont.truetype(os.path.join(F, 'NotoSerifDisplay-Italic.ttf'), s)
    sansb = lambda s: ImageFont.truetype(os.path.join(F, 'NotoSans-Bold.ttf'), s)
    dr.ellipse([56, 48, 88, 80], fill=(249, 115, 22))
    dr.text((104, 44), 'AIVI DARKNET', font=sansb(36), fill=(31, 27, 22))
    if land:
        dr.text((56, 140), cfg['thumb_kick'], font=serif(56), fill=(180, 83, 9))
        y = 215
        for txt, col in cfg['thumb_lines']:
            fs = 150 if len(txt) <= 10 else 118
            dr.text((52, y), txt, font=cond(fs), fill=tuple(int(col[i:i+2], 16) for i in (1, 3, 5)))
            y += fs + 18
        card = Image.new('RGBA', (460, 520), (0, 0, 0, 0)); cd = ImageDraw.Draw(card)
        cd.rounded_rectangle([10, 10, 450, 510], radius=42, fill=(255, 255, 255, 255))
        cd.text((230, 55), cfg['thumb_emoji'], font=ImageFont.truetype('/usr/share/fonts/truetype/noto/NotoColorEmoji.ttf', 109), anchor='ma', embedded_color=True)
        cd.text((230, 215), cfg['thumb_label'], font=sansb(40), fill=(31, 27, 22), anchor='ma')
        cd.text((230, 272), cfg['thumb_sub'], font=serif(42), fill=(107, 91, 69), anchor='ma')
        cd.rounded_rectangle([60, 400, 400, 472], radius=36, fill=(239, 68, 68))
        cd.text((230, 416), cfg['thumb_pill'], font=sansb(36), fill=(255, 255, 255), anchor='ma')
        card = card.rotate(4, expand=True, resample=Image.BICUBIC)
        img.paste(card, (760, 105), card)
    else:
        dr.rounded_rectangle([64, 150, 64 + 34 * len(cfg['topic']), 228], radius=39, fill=(253, 230, 138))
        dr.text((102, 168), cfg['topic'], font=sansb(38), fill=(180, 83, 9))
        dr.text((64, 300), cfg['thumb_kick'], font=serif(82), fill=(180, 83, 9))
        y = 415
        for txt, col in cfg['thumb_lines']:
            fs = 210 if len(txt) <= 8 else 168
            dr.text((60, y), txt, font=cond(fs), fill=tuple(int(col[i:i+2], 16) for i in (1, 3, 5)))
            y += fs + 22
        card = Image.new('RGBA', (780, 620), (0, 0, 0, 0)); cd = ImageDraw.Draw(card)
        cd.rounded_rectangle([10, 10, 770, 610], radius=48, fill=(255, 255, 255, 255))
        cd.text((390, 50), cfg['thumb_emoji'], font=ImageFont.truetype('/usr/share/fonts/truetype/noto/NotoColorEmoji.ttf', 109), anchor='ma', embedded_color=True)
        cd.text((390, 250), cfg['thumb_label'], font=sansb(50), fill=(31, 27, 22), anchor='ma')
        cd.text((390, 325), cfg['thumb_sub'], font=serif(50), fill=(107, 91, 69), anchor='ma')
        cd.rounded_rectangle([140, 440, 640, 535], radius=48, fill=(239, 68, 68))
        cd.text((390, 462), cfg['thumb_pill'], font=sansb(46), fill=(255, 255, 255), anchor='ma')
        card = card.rotate(3, expand=True, resample=Image.BICUBIC)
        img.paste(card, (140, 1010), card)
        dr.rounded_rectangle([64, 1700, 700, 1800], radius=50, fill=(249, 115, 22))
        dr.text((112, 1726), 'CYBER SECURITY HINDI', font=sansb(48), fill=(255, 255, 255))
    out = os.path.join(FILES, cfg['out'] + '-Thumbnail.jpg')
    img.save(out, quality=92)
    print(name, 'thumb', out)

def stage_frames(name, cfg):
    d = proj_dir(name)
    t = json.load(open(os.path.join(d, 'timings.json')))
    total = t['total']
    vid = os.path.join(FILES, cfg['out'] + '.mp4')
    times = [3] + [int(x) for x in range(30, int(total), 30)] + [int(total) - 3]
    for sec in times:
        subprocess.run(['ffmpeg', '-y', '-v', 'error', '-ss', str(sec), '-i', vid, '-frames:v', '1',
                        '-vf', 'scale=480:-1', os.path.join(d, 'frames', f'f{sec}.jpg')], check=True)
    # contact sheet
    frames = [os.path.join(d, 'frames', f'f{s}.jpg') for s in times]
    cols = 4
    rows = (len(frames) + cols - 1) // cols
    subprocess.run(['ffmpeg', '-y', '-v', 'error', '-i', vid, '-vf',
                    f'fps=1/30,scale=480:-1,tile={cols}x{rows}', '-frames:v', '1',
                    os.path.join(d, 'frames', 'contact.jpg')], check=True)
    print(name, 'frames', times)

STAGES = dict(data=stage_data, voice=stage_voice, build=stage_build, html=stage_html,
              render=stage_render, mix=stage_mix, thumb=stage_thumb, frames=stage_frames)

if __name__ == '__main__':
    name, stage = sys.argv[1], sys.argv[2]
    cfg = PROJECTS[name]
    if stage == 'all':
        for st in ['data', 'voice', 'build', 'html', 'render', 'mix', 'thumb', 'frames']:
            print('===', name, st, flush=True)
            STAGES[st](name, cfg)
    else:
        STAGES[stage](name, cfg)
