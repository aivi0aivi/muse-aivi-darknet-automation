# -*- coding: utf-8 -*-
"""AIVI Batch 6 (22 Dec 2026 Batch 1) — full-frame fix production pipeline.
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
 'aurora-long': dict(
   script='AIVI-Long-Script-AuroraEx-Investment-Scam-2026-12-21.md', orient='landscape',
   topic='INVESTMENT SCAM', title='Investment App Lagaya, Phone Hacker Ka Ho Sakta Hai? AuroraEx Scam',
   thumb_lines=[('PHONE HI', '#F8FAFC'), ('HACKER KA?', '#EF4444')], thumb_kick='investment app lagaya?',
   thumb_emoji='📱', thumb_label='AURORAEX SCAM', thumb_sub='phone hi hacker ka?', thumb_pill='GHOSTBROKER',
   out='AIVI-Long-AuroraEx-Investment-Scam', default_emoji='📱'),
 'aurora-short': dict(
   script='AIVI-Short-Script-AuroraEx-Investment-Scam-2026-12-21.md', orient='portrait',
   topic='INVESTMENT SCAM', title='Investment App Lagaya? Phone Hacker Ka Ho Sakta Hai!',
   thumb_lines=[('PHONE HI', '#F8FAFC'), ('HACKER KA?', '#EF4444')], thumb_kick='investment app lagaya?',
   thumb_emoji='📱', thumb_label='AURORAEX SCAM', thumb_sub='phone hi hacker ka?', thumb_pill='GHOSTBROKER',
   out='AIVI-Short-AuroraEx-Investment-Scam', default_emoji='📱'),
 'fake-skills-short': dict(
   script='AIVI-Short-Script-Fake-AI-Agent-Skills-2026-12-21.md', orient='portrait',
   topic='FAKE AI SKILLS', title='AI Agent Ne Khud Hacker Ka Script Chala Diya? Fake Skills Jaal!',
   thumb_lines=[('AGENT NE', '#F8FAFC'), ('SCRIPT?', '#EF4444')], thumb_kick='bina poochhe?',
   thumb_emoji='🤖', thumb_label='FAKE AI SKILLS', thumb_sub='5,000 nakli skills!', thumb_pill='INFOSTEALER',
   out='AIVI-Short-Fake-AI-Agent-Skills', default_emoji='🤖'),
}

LABELS = {}
CAPTIONS = {}


EMOJI_RULES = [
 (r'गिटहब|github|रेपो|repo|सर्च|search|रिज़ल्ट|result', '🐙'),
 (r'क्लिपबोर्ड|clipboard|कॉपी|copy|पेस्ट|paste', '📋'),
 (r'वॉलेट|wallet|क्रिप्टो|crypto|कॉइन|coin|पेमेंट|payment|डॉलर|dollar|रकम', '🪙'),
 (r'स्टीलर|stealer|चोर|chor|चोरी|chori|मास्क', '🦹'),
 (r'एजेंट|agent|एआई|ai tool|टूल|tool|हेल्पर|helper|एमसीपी|mcp', '🤖'),
 (r'अप्रूवल|approval|प्रॉम्प्ट|prompt|परमिशन', '✅'),
 (r'एड्रेस|address', '🏷️'),
 (r'एक्सचेंज|exchange', '💱'),
 (r'क्लोन|clone|डाउनलोड|download|इंस्टॉल|install', '⬇️'),
 (r'स्टार|star|नाम', '⭐'),
 (r'मालिक|owner|आधिकारिक|official|पहचान', '🪪'),
 (r'कोड|code|स्क्रिप्ट|script', '💻'),
 (r'एक्सेस|access|ताकत|परमिशन', '🎛️'),
 (r'टेस्ट|test|जाँच|जांच|verify|वेरिफाई|मिलाओ|चेक|check', '🔍'),
 (r'मशीन|machine|कंप्यूटर|computer|पीसी|pc|लैपटॉप|laptop|डिवाइस|device', '🖥️'),
 (r'पासवर्ड|password|चाबी|chaabi|की |key|क्रेडेंशियल|credential|लॉगिन|login', '🔑'),
 (r'फंड|fund|बैंक|bank|पैसा', '🏦'),
 (r'शक|shak|सवाल|कैसे|\?', '❓'),
 (r'खतरा|ख़तरा|हैक|hack|हमल|exploit|कमज़ोर|flaw|खामी|चेतावनी|warning', '⚠️'),
 (r'टीमव्यूअर|teamviewer|रिमोट|remote|कनेक्शन|connection|पार्टनर|partner', '🔗'),
 (r'अपडेट|update|पैच|patch|वर्ज़न|version|फिक्स|fix', '🩹'),
 (r'स्कोर|score|cvss|10\.0|9\.9|9\.0', '📊'),
 (r'कंपनी|company|ऑफिस|office|startup|स्टार्टअप|एडमिन|admin|आईटी|it', '🏢'),
 (r'लिस्ट|list|इन्वेंटरी|inventory', '🗂️'),
 (r'बंद|band|रुका|रोक', '⛔'),
 (r'फ़ोन|फोन|phone|कॉल|call|कॉन्फ़रेंस|conference|मीटिंग|meeting', '☎️'),
 (r'वेब शेल|web shell|शेल|shell|दरवाज़ा|दरवाजा|door|बैकडोर|backdoor', '🚪'),
 (r'डेटा|data|फ़ाइल|फाइल|file|फ़ोल्डर|folder|स्लाइड|slide', '📁'),
 (r'सर्वर|server|नेटवर्क|network|इंटरनेट|internet|awv', '🌐'),
 (r'बैकअप|backup|स्नैपशॉट|snapshot', '💾'),
 (r'कमेंट|comment', '💬'),
 (r'सब्सक्राइब|subscribe|aivi|एआईवीआई', '🎓'),
 (r'सुरक्षित|safe|बचाव|शील्ड|shield|भरोसेमंद|seekh|सीख', '🛡️'),
 (r'समय|घंटे|सेकंड|दिन|deadline|डेडलाइन|फरवरी|नवंबर|दिसंबर', '⏱️'),
 (r'ऐप|app|क्लाइंट|client', '📲'),
 (r'पुल|bridge|जोड़|जुड़', '🌉'),
 (r'हाथ|haath', '✋'),
 (r'दिमाग|dimaag', '🧠'),
 (r'तराज़ू|barabar|बराबर', '⚖️'),
 (r'अजनबी|ajnabi|अनजान|anjaan', '👤'),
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
    subtitles = [x.replace('**','') for x in re.findall(r'^Subtitle: (.+)$', t, re.M)]
    raw_subs = re.findall(r'^Subtitle: (.+)$', t, re.M)
    heads = re.findall(r"^## Scene \d+(?: — (.+))?$", t, re.M)
    assert len(sents) == len(visuals) == len(prompts), (len(sents), len(visuals), len(prompts))
    scenes = []
    for i, (s, v, p) in enumerate(zip(sents, visuals, prompts)):
        _caps = CAPTIONS.get(cfg['script'], [])
        roman = subtitles[i] if i < len(subtitles) else (_caps[i] if i < len(_caps) else s)
        vt = re.search(r"title '([^']+)'", v) or re.search(r'title "([^"]+)"', v)
        key = (heads[i] if i < len(heads) and heads[i] else (vt.group(1) if vt else cfg['topic'])).upper()
        kwm = re.search(r'\*\*(.+?)\*\*', raw_subs[i]) if i < len(raw_subs) else None
        keyword = kwm.group(1) if kwm else ''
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
        label = key
        kicker = KICKERS[i % len(KICKERS)]
        if re.search(r'पहला|दूसरा|तीसरा|step|चेक|checklist', s, re.I):
            kicker = 'practical step'
        if i == 0:
            kicker = 'socho zara…'
        cap = html.escape(roman)
        if keyword:
            cap = cap.replace(html.escape(keyword), f'<b>{html.escape(keyword)}</b>', 1)
        scenes.append(dict(sentence=s, visual=v, prompt=p, kicker=kicker, b1=b1, b2=b2,
                           color=color, emoji=(pick_emoji(key, '') or pick_emoji(roman, '') or pick_emoji(s, '') or cfg['default_emoji']),
                           label=label, sub=(roman if len(roman) <= 64 else roman[:64].rsplit(' ',1)[0] + '…'), pill=pill, pc=pc, cap=cap, key=key, keyword=keyword, roman=roman))
    return scenes

def proj_dir(name):
    d = os.path.join(STUDIO, 'scenes', 'batch7-' + name)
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

PILL = {'red': '#DC2626', 'orange': '#2563EB', 'green': '#16A34A'}
COL = {'red': '#F87171', 'orange': '#38BDF8', 'green': '#4ADE80'}

def big_size(text, orient):
    n = max(len(text), 1)
    base = 118 if orient == 'landscape' else 112
    if n <= 8: return base
    if n <= 12: return int(base * 0.82)
    if n <= 16: return int(base * 0.68)
    if n <= 22: return int(base * 0.56)
    return int(base * 0.46)



# ================= V7 FULL-FRAME VISUAL SYSTEM =================
# No card container. ~34 large SVG elements composed 3-per-scene from the
# scene's own Visual Idea, 6 layout variants, background fills whole frame.

PALETTES = [('#38BDF8','#EF4444','#FACC15'), ('#EF4444','#38BDF8','#22C55E'),
            ('#22C55E','#38BDF8','#FACC15'), ('#FACC15','#EF4444','#38BDF8'),
            ('#38BDF8','#22C55E','#EF4444'), ('#EF4444','#FACC15','#38BDF8')]

def _lbl(text, y=150):
    if not text:
        return ''
    words = text.split()
    lines = [text]
    if len(text) > 14 and len(words) > 1:
        mid = (len(words) + 1) // 2
        lines = [' '.join(words[:mid]), ' '.join(words[mid:])]
    fs = 34 if max(len(l) for l in lines) <= 12 else (28 if max(len(l) for l in lines) <= 16 else 23)
    tsp = ''.join(f'<tspan x="0" dy="{0 if k==0 else fs+6}">{html.escape(l)}</tspan>' for k, l in enumerate(lines))
    return (f'<text x="0" y="{y}" text-anchor="middle" font-family="SansB" font-size="{fs}" '
            f'font-weight="bold" letter-spacing="2" fill="#F8FAFC" '
            f'style="paint-order:stroke" stroke="#020617" stroke-width="7">{tsp}</text>')

def el_phone(c, c2, label):
    return f'''<rect x="-78" y="-135" width="156" height="270" rx="30" fill="#0B1226" stroke="{c}" stroke-width="9"/>
<rect x="-58" y="-100" width="116" height="185" rx="14" fill="{c}" opacity=".22"/>
<path d="M-42 55 L-12 -5 L18 28 L48 -55" fill="none" stroke="#22C55E" stroke-width="11" stroke-linecap="round"/>
<circle cx="0" cy="112" r="11" fill="{c2}"/><rect x="-28" y="-122" width="56" height="10" rx="5" fill="{c}"/>''' + _lbl(label)

def el_graph(c, c2, label):
    bars = ''.join(f'<rect x="{-105+k*56}" y="{70-h}" width="40" height="{h}" rx="9" fill="{c if k<3 else c2}" opacity=".85"><animate attributeName="height" values="24;{h};{h}" dur="2.4s" begin="{k*0.25}s" repeatCount="indefinite"/><animate attributeName="y" values="46;{70-h};{70-h}" dur="2.4s" begin="{k*0.25}s" repeatCount="indefinite"/></rect>' for k, h in enumerate([70, 110, 88, 150]))
    return f'''<path d="M-125 78 H125 M-125 78 V-105" stroke="{c}" stroke-width="8" stroke-linecap="round"/>{bars}
<path d="M-105 30 L-35 -25 L25 8 L105 -85" fill="none" stroke="#22C55E" stroke-width="12" stroke-linecap="round" stroke-dasharray="340"><animate attributeName="stroke-dashoffset" values="340;0;0" dur="2.6s" repeatCount="indefinite"/></path>
<path d="M105 -85 L66 -82 M105 -85 L100 -46" stroke="#22C55E" stroke-width="12" stroke-linecap="round"/>''' + _lbl(label, 128)

def el_chains(c, c2, label):
    links = ''.join(f'<ellipse cx="{-105+k*42}" cy="{-40+(k%2)*70}" rx="34" ry="22" fill="none" stroke="{c2}" stroke-width="11" transform="rotate({-32 if k%2 else 32} {-105+k*42} {-40+(k%2)*70})"/>' for k in range(6))
    links2 = ''.join(f'<ellipse cx="{-105+k*42}" cy="{65-(k%2)*55}" rx="34" ry="22" fill="none" stroke="{c}" stroke-width="11" transform="rotate({28 if k%2 else -28} {-105+k*42} {65-(k%2)*55})"/>' for k in range(6))
    return links + links2 + _lbl(label, 150)

def el_lock(c, c2, label):
    return f'''<path d="M-58 -18 v-42 a58 58 0 0 1 116 0 v42" fill="none" stroke="{c}" stroke-width="22"/>
<rect x="-92" y="-18" width="184" height="138" rx="28" fill="{c2}" opacity=".30" stroke="{c2}" stroke-width="9"/>
<circle cx="0" cy="38" r="26" fill="#FDE047"/><rect x="-10" y="52" width="20" height="44" rx="10" fill="#FDE047"/>''' + _lbl(label, 172)

def el_key(c, c2, label):
    return f'''<circle cx="-62" cy="-38" r="56" fill="none" stroke="#FACC15" stroke-width="20"/>
<path d="M-22 2 L92 116 M52 76 L92 46 M78 102 L116 74" stroke="#FACC15" stroke-width="20" stroke-linecap="round"/>
<circle cx="-62" cy="-38" r="20" fill="{c}"/>''' + _lbl(label, 172)

def el_stamp(c, c2, label):
    return f'''<g transform="rotate(-13)"><rect x="-128" y="-62" width="256" height="124" rx="18" fill="none" stroke="{c2}" stroke-width="13"/>
<rect x="-112" y="-46" width="224" height="92" rx="12" fill="{c2}" opacity=".18"/>
<text x="0" y="24" text-anchor="middle" font-family="Cond" font-size="64" font-weight="bold" letter-spacing="4" fill="{c2}">FRAUD</text></g>''' + _lbl(label, 130)

def el_chat(c, c2, label):
    return f'''<path d="M-120 -88 h240 v132 h-150 l-62 62 v-62 h-28 Z" fill="{c}" opacity=".24" stroke="{c}" stroke-width="9" stroke-linejoin="round"/>
<circle cx="-58" cy="-22" r="17" fill="#FDE047"><animate attributeName="cy" values="-22;-40;-22" dur="1.5s" repeatCount="indefinite"/></circle>
<circle cx="0" cy="-22" r="17" fill="{c2}"><animate attributeName="cy" values="-22;-40;-22" dur="1.5s" begin=".25s" repeatCount="indefinite"/></circle>
<circle cx="58" cy="-22" r="17" fill="#22C55E"><animate attributeName="cy" values="-22;-40;-22" dur="1.5s" begin=".5s" repeatCount="indefinite"/></circle>''' + _lbl(label, 158)

def el_target(c, c2, label):
    rings = ''.join(f'<circle r="{r}" fill="none" stroke="{c2 if k%2==0 else "#F8FAFC"}" stroke-width="13" opacity="{1-k*0.18}"><animate attributeName="r" values="{r-7};{r+7};{r-7}" dur="2s" begin="{k*0.3}s" repeatCount="indefinite"/></circle>' for k, r in enumerate([112, 78, 44]))
    return rings + f'<circle r="17" fill="{c2}"/><path d="M-140 0 H-118 M118 0 H140 M0 -140 V-118 M0 118 V140" stroke="{c}" stroke-width="10" stroke-linecap="round"/>' + _lbl(label, 178)

def el_ghost(c, c2, label):
    return f'''<path d="M-82 105 V-30 a82 82 0 0 1 164 0 V105 L46 66 L12 105 L-22 66 L-52 105 Z" fill="#E2E8F0" opacity=".92" stroke="{c2}" stroke-width="8" stroke-linejoin="round"/>
<circle cx="-34" cy="-28" r="15" fill="{c2}"><animate attributeName="opacity" values=".35;1;.35" dur="1.5s" repeatCount="indefinite"/></circle>
<circle cx="34" cy="-28" r="15" fill="{c2}"><animate attributeName="opacity" values="1;.35;1" dur="1.5s" repeatCount="indefinite"/></circle>
<ellipse cx="0" cy="24" rx="17" ry="26" fill="#0B1226"/>''' + _lbl(label, 160)

def el_sword(c, c2, label):
    return f'''<g transform="rotate(38)"><path d="M0 -140 L26 -52 V62 H-26 V-52 Z" fill="#CBD5E1" stroke="{c}" stroke-width="7" stroke-linejoin="round"/>
<path d="M0 -140 V62" stroke="{c2}" stroke-width="7"/><rect x="-62" y="62" width="124" height="20" rx="10" fill="#FACC15"/>
<rect x="-13" y="82" width="26" height="52" rx="12" fill="{c2}"/><circle cx="0" cy="148" r="17" fill="#FACC15"/></g>''' + _lbl(label, 185)

def el_eye(c, c2, label):
    return f'''<path d="M-135 0 C-70 -88 70 -88 135 0 C70 88 -70 88 -135 0 Z" fill="{c}" opacity=".20" stroke="{c}" stroke-width="10"/>
<circle r="52" fill="none" stroke="{c2}" stroke-width="11"/><circle r="26" fill="{c2}"><animate attributeName="r" values="19;32;19" dur="1.8s" repeatCount="indefinite"/></circle>
<path d="M-90 -62 L-108 -98 M0 -80 V-118 M90 -62 L108 -98" stroke="{c}" stroke-width="10" stroke-linecap="round"/>''' + _lbl(label, 135)

def el_otp(c, c2, label):
    boxes = ''.join(f'<rect x="{-118+k*62}" y="-42" width="52" height="84" rx="13" fill="#0B1226" stroke="{c}" stroke-width="7"/><text x="{-92+k*62}" y="20" text-anchor="middle" font-family="Cond" font-size="56" font-weight="bold" fill="#FDE047">{d}</text>' for k, d in enumerate('7392'))
    return boxes + f'<rect x="-118" y="-88" width="236" height="30" rx="15" fill="{c2}" opacity=".85"/>' + _lbl(label, 100)

def el_tunnel(c, c2, label):
    rings = ''.join(f'<ellipse rx="{rx}" ry="{ry}" fill="none" stroke="{c2 if k%2 else c}" stroke-width="12" opacity="{1-k*0.17}"><animate attributeName="rx" values="{rx-12};{rx+12};{rx-12}" dur="2.6s" begin="{k*0.32}s" repeatCount="indefinite"/></ellipse>' for k, (rx, ry) in enumerate([(132, 96), (100, 72), (68, 48), (38, 27)]))
    return rings + '<circle r="15" fill="#FDE047"/>' + _lbl(label, 150)

def el_wallet(c, c2, label):
    return f'''<rect x="-122" y="-78" width="244" height="156" rx="30" fill="{c}" opacity=".24" stroke="{c}" stroke-width="9"/>
<path d="M-122 -26 H122" stroke="{c}" stroke-width="8"/>
<rect x="28" y="8" width="94" height="52" rx="24" fill="#0B1226" stroke="{c2}" stroke-width="7"/><circle cx="52" cy="34" r="12" fill="#FACC15"/>
<circle cx="-66" cy="34" r="30" fill="#FACC15" stroke="#F97316" stroke-width="7"/><text x="-66" y="47" text-anchor="middle" font-size="36" font-weight="bold" fill="#713F12">₹</text>''' + _lbl(label, 135)

def el_question(c, c2, label):
    return f'''<circle r="105" fill="{c}" opacity=".16" stroke="{c}" stroke-width="9" stroke-dasharray="16 13"><animateTransform attributeName="transform" type="rotate" values="0;360" dur="16s" repeatCount="indefinite"/></circle>
<text x="0" y="72" text-anchor="middle" font-family="Cond" font-size="185" font-weight="bold" fill="#FDE047">?</text>''' + _lbl(label, 162)

def el_shield(c, c2, label):
    return f'''<path d="M0 -125 L98 -88 V18 C98 84 54 122 0 142 C-54 122 -98 84 -98 18 V-88 Z" fill="#22C55E" opacity=".22" stroke="#22C55E" stroke-width="11" stroke-linejoin="round"/>
<path d="M-48 2 L-12 40 L58 -48" fill="none" stroke="#F8FAFC" stroke-width="24" stroke-linecap="round" stroke-linejoin="round"/>''' + _lbl(label, 195)

def el_stop(c, c2, label):
    return f'''<circle r="104" fill="{c2}" opacity=".20" stroke="{c2}" stroke-width="15"/>
<path d="M-62 -62 L62 62 M62 -62 L-62 62" stroke="{c2}" stroke-width="24" stroke-linecap="round"><animate attributeName="opacity" values=".55;1;.55" dur="1.6s" repeatCount="indefinite"/></path>''' + _lbl(label, 158)

def el_store(c, c2, label):
    tiles = ''.join(f'<rect x="{-108+(k%3)*76}" y="{-70+(k//3)*82}" width="62" height="62" rx="17" fill="{c2 if k==4 else c}" opacity=".88"/><circle cx="{-77+(k%3)*76}" cy="{-39+(k//3)*82}" r="15" fill="#F8FAFC"/>' for k in range(6))
    return f'<path d="M-128 -92 L128 -92 L104 -128 H-104 Z" fill="{c2}" opacity=".85"/>' + tiles + _lbl(label, 140)

def el_browser(c, c2, label):
    return f'''<rect x="-128" y="-96" width="256" height="192" rx="22" fill="#0B1226" stroke="{c}" stroke-width="9"/>
<path d="M-128 -48 H128" stroke="{c}" stroke-width="7"/>
<circle cx="-98" cy="-72" r="11" fill="#EF4444"/><circle cx="-62" cy="-72" r="11" fill="#FACC15"/><circle cx="-26" cy="-72" r="11" fill="#22C55E"/>
<rect x="-96" y="-18" width="140" height="20" rx="10" fill="{c}" opacity=".8"/><rect x="-96" y="22" width="192" height="20" rx="10" fill="{c2}" opacity=".8"><animate attributeName="width" values="60;192;192" dur="2.4s" repeatCount="indefinite"/></rect>
<rect x="-96" y="60" width="105" height="20" rx="10" fill="#FDE047" opacity=".85"/>''' + _lbl(label, 150)

def el_download(c, c2, label):
    return f'''<g><animateTransform attributeName="transform" type="translate" values="0 -14;0 14;0 -14" dur="1.7s" repeatCount="indefinite"/>
<path d="M0 -118 V52 M-58 -8 L0 58 L58 -8" fill="none" stroke="#FDE047" stroke-width="27" stroke-linecap="round" stroke-linejoin="round"/></g>
<path d="M-112 92 H112" stroke="{c}" stroke-width="14" stroke-linecap="round"/>
<path d="M-112 92 H112" stroke="{c2}" stroke-width="14" stroke-linecap="round" stroke-dasharray="70 160"><animate attributeName="stroke-dashoffset" values="0;-460" dur="2.2s" repeatCount="indefinite"/></path>''' + _lbl(label, 152)

def el_update(c, c2, label):
    return f'''<path d="M82 -72 A108 108 0 1 0 96 42" fill="none" stroke="#22C55E" stroke-width="26" stroke-linecap="round" stroke-dasharray="620"><animate attributeName="stroke-dashoffset" values="620;0;0" dur="2.6s" repeatCount="indefinite"/></path>
<path d="M96 -18 L142 44 L58 58 Z" fill="#22C55E"/>
<path d="M-42 4 L-8 40 L52 -42" fill="none" stroke="#F8FAFC" stroke-width="22" stroke-linecap="round" stroke-linejoin="round"/>''' + _lbl(label, 168)

def el_popup(c, c2, label):
    return f'''<rect x="-132" y="-102" width="264" height="204" rx="26" fill="#0B1226" stroke="{c2}" stroke-width="10"/>
<circle cx="0" cy="-52" r="27" fill="{c2}"/><text x="0" y="-34" text-anchor="middle" font-size="42" font-weight="bold" fill="#fff">!</text>
<rect x="-88" y="-4" width="176" height="19" rx="9" fill="{c}" opacity=".85"/><rect x="-64" y="28" width="128" height="19" rx="9" fill="{c}" opacity=".55"/>
<rect x="-96" y="62" width="82" height="32" rx="16" fill="#22C55E"/><rect x="14" y="62" width="82" height="32" rx="16" fill="{c2}"/>''' + _lbl(label, 158)

def el_admin(c, c2, label):
    return f'''<path d="M0 -118 L92 -84 V14 C92 76 50 112 0 132 C-50 112 -92 76 -92 14 V-84 Z" fill="{c2}" opacity=".24" stroke="{c2}" stroke-width="10" stroke-linejoin="round"/>
<circle cx="0" cy="-34" r="31" fill="#FDE047"/><path d="M0 -3 V58 M-34 26 H34" stroke="#FDE047" stroke-width="17" stroke-linecap="round"/>''' + _lbl(label, 185)

def el_bank(c, c2, label):
    cols = ''.join(f'<rect x="{-92+k*52}" y="-18" width="30" height="104" fill="{c}"/>' for k in range(4))
    return f'''<path d="M-132 -28 L0 -118 L132 -28 Z" fill="{c2}" opacity=".75" stroke="{c2}" stroke-width="7" stroke-linejoin="round"/>
<circle cx="0" cy="-58" r="19" fill="#FDE047"/>{cols}<rect x="-126" y="86" width="252" height="22" rx="10" fill="{c}"/>''' + _lbl(label, 160)

def el_coin(c, c2, label):
    return f'''<circle r="92" fill="#FACC15" stroke="#F97316" stroke-width="12"/><circle r="70" fill="none" stroke="#F97316" stroke-width="6" stroke-dasharray="10 9"/>
<text x="0" y="42" text-anchor="middle" font-size="112" font-weight="bold" fill="#713F12">₹</text>
<circle cx="-112" cy="-72" r="30" fill="#FACC15" stroke="#F97316" stroke-width="7" opacity=".9"/>
<circle cx="112" cy="66" r="36" fill="#FACC15" stroke="#F97316" stroke-width="7" opacity=".9"/>''' + _lbl(label, 155)

def el_call(c, c2, label):
    return f'''<path d="M-78 -92 C-98 -30 -52 62 22 96 L58 62 L8 28 L-22 52 C-52 28 -70 -8 -70 -42 L-42 -66 Z" fill="#22C55E" stroke="#22C55E" stroke-width="9" stroke-linejoin="round" transform="rotate(-14)"/>
<path d="M38 -78 a88 88 0 0 1 62 62 M38 -112 a128 128 0 0 1 96 96" fill="none" stroke="{c}" stroke-width="13" stroke-linecap="round"><animate attributeName="opacity" values=".3;1;.3" dur="1.7s" repeatCount="indefinite"/></path>''' + _lbl(label, 158)

def el_trap(c, c2, label):
    net = ''.join(f'<path d="M{-120+k*40} -96 L{-60+k*40} 96 M{-120+k*40} 96 L{-60+k*40} -96" stroke="{c2}" stroke-width="5" opacity=".75"/>' for k in range(7))
    return f'<circle r="122" fill="{c2}" opacity=".12" stroke="{c2}" stroke-width="10"/>' + net + f'<circle r="34" fill="#FACC15" stroke="#F97316" stroke-width="8"/><text x="0" y="14" text-anchor="middle" font-size="40" font-weight="bold" fill="#713F12">₹</text>' + _lbl(label, 178)

def el_video(c, c2, label):
    return f'''<rect x="-132" y="-88" width="264" height="176" rx="26" fill="#0B1226" stroke="{c}" stroke-width="10"/>
<path d="M-34 -48 L62 0 L-34 48 Z" fill="{c2}"><animate attributeName="opacity" values=".6;1;.6" dur="1.6s" repeatCount="indefinite"/></path>
<path d="M-132 58 H132" stroke="{c}" stroke-width="7"/><circle cx="-40" cy="58" r="13" fill="#FDE047"/>''' + _lbl(label, 145)

def el_robot(c, c2, label):
    return f'''<line x1="0" y1="-92" x2="0" y2="-128" stroke="{c}" stroke-width="10"/><circle cx="0" cy="-140" r="16" fill="#FDE047"/>
<rect x="-96" y="-92" width="192" height="158" rx="42" fill="{c}" opacity=".24" stroke="{c}" stroke-width="10"/>
<circle cx="-40" cy="-34" r="20" fill="{c2}"><animate attributeName="opacity" values=".35;1;.35" dur="1.4s" repeatCount="indefinite"/></circle>
<circle cx="40" cy="-34" r="20" fill="{c2}"><animate attributeName="opacity" values="1;.35;1" dur="1.4s" repeatCount="indefinite"/></circle>
<rect x="-42" y="18" width="84" height="16" rx="8" fill="#FDE047"/>
<path d="M-96 6 L-138 58 M96 6 L138 58" stroke="{c}" stroke-width="17" stroke-linecap="round"/>
<rect x="-58" y="66" width="116" height="52" rx="18" fill="{c2}" opacity=".55"/>''' + _lbl(label, 172)

def el_terminal(c, c2, label):
    lines = ''.join(f'<rect x="-102" y="{-28+k*40}" width="{w}" height="21" rx="10" fill="{c2 if k==1 else c}"><animate attributeName="width" values="34;{w};{w}" dur="2.3s" begin="{k*0.3}s" repeatCount="indefinite"/></rect>' for k, w in enumerate([168, 118, 196, 88]))
    return f'''<rect x="-134" y="-104" width="268" height="208" rx="24" fill="#020617" stroke="{c}" stroke-width="9"/>
<circle cx="-102" cy="-72" r="11" fill="#EF4444"/><circle cx="-66" cy="-72" r="11" fill="#FACC15"/><circle cx="-30" cy="-72" r="11" fill="#22C55E"/>
<text x="72" y="-54" text-anchor="middle" font-family="Cond" font-size="42" font-weight="bold" fill="#FDE047">&lt;/&gt;</text>{lines}''' + _lbl(label, 158)

def el_script(c, c2, label):
    lines = ''.join(f'<rect x="-66" y="{-52+k*36}" width="{w}" height="18" rx="9" fill="{c2 if k==2 else c}" opacity=".9"/>' for k, w in enumerate([132, 96, 140, 74]))
    return f'''<path d="M-88 -122 h118 l58 58 v186 h-176 Z" fill="#0B1226" stroke="{c}" stroke-width="9" stroke-linejoin="round"/>
<path d="M30 -122 v58 h58" fill="{c}" opacity=".4"/>{lines}
<path d="M38 58 L96 116 M96 58 L38 116" stroke="{c2}" stroke-width="15" stroke-linecap="round"/>''' + _lbl(label, 178)

def el_counter(c, c2, label):
    txt = label or '0'
    fs = 96 if len(txt) <= 5 else (76 if len(txt) <= 7 else (58 if len(txt) <= 10 else 46))
    return f'''<rect x="-142" y="-86" width="284" height="172" rx="34" fill="{c2}" opacity=".20" stroke="{c2}" stroke-width="11"/>
<text x="0" y="{fs*0.36:.0f}" text-anchor="middle" font-family="Cond" font-size="{fs}" font-weight="bold" fill="#FDE047">{html.escape(txt)}</text>
<path d="M-104 112 H104" stroke="{c}" stroke-width="10" stroke-linecap="round" stroke-dasharray="34 22"><animate attributeName="stroke-dashoffset" values="0;-224" dur="2s" repeatCount="indefinite"/></path>'''

def el_grid(c, c2, label):
    tiles = ''.join(f'<rect x="{-124+(k%4)*66}" y="{-96+(k//4)*66}" width="54" height="54" rx="14" fill="{c2 if k%5==2 else c}" opacity="{0.95 if k%5==2 else 0.55}"><animate attributeName="opacity" values=".35;.95;.35" dur="2.4s" begin="{k*0.14}s" repeatCount="indefinite"/></rect>' for k in range(12))
    return tiles + _lbl(label, 142)

def el_repolist(c, c2, label):
    rows = ''.join(f'<rect x="-128" y="{-104+k*56}" width="256" height="42" rx="15" fill="#0B1226" stroke="{c2 if k==1 else c}" stroke-width="6"/><circle cx="-94" cy="{-83+k*56}" r="13" fill="{c2 if k==1 else c}"/><rect x="-66" y="{-92+k*56}" width="{w}" height="17" rx="8" fill="{c}" opacity=".85"/>' for k, w in enumerate([128, 164, 104, 142]))
    return rows + _lbl(label, 158)

def el_document(c, c2, label):
    lines = ''.join(f'<rect x="-70" y="{-58+k*38}" width="{w}" height="19" rx="9" fill="{c2 if k==1 else c}"><animate attributeName="width" values="40;{w};{w}" dur="2.4s" begin="{k*0.28}s" repeatCount="indefinite"/></rect>' for k, w in enumerate([140, 148, 104, 128]))
    return f'''<path d="M-92 -126 h124 l56 56 v196 h-180 Z" fill="#F1F5F9" opacity=".94" stroke="{c}" stroke-width="8" stroke-linejoin="round"/>
<path d="M32 -126 v56 h56" fill="{c}" opacity=".55"/>{lines}
<path d="M-70 92 l26 26 l52 -56" fill="none" stroke="#16A34A" stroke-width="17" stroke-linecap="round" stroke-linejoin="round"/>''' + _lbl(label, 182)

def el_play(c, c2, label):
    return f'''<circle r="108" fill="{c2}" opacity=".20" stroke="{c2}" stroke-width="12"/>
<path d="M-36 -58 L72 0 L-36 58 Z" fill="{c2}"><animateTransform attributeName="transform" type="scale" values="1;1.13;1" dur="1.6s" repeatCount="indefinite"/></path>''' + _lbl(label, 162)

def el_agentcard(c, c2, label):
    cards = ''.join(f'<g transform="translate({-92+k*92} {18-abs(k-1)*34}) rotate({(k-1)*9})"><rect x="-62" y="-92" width="124" height="184" rx="24" fill="#0B1226" stroke="{c2 if k==1 else c}" stroke-width="8"/><rect x="-34" y="-62" width="68" height="54" rx="18" fill="{c}" opacity=".35"/><circle cx="-16" cy="-35" r="9" fill="{c2}"/><circle cx="16" cy="-35" r="9" fill="{c2}"/><rect x="-38" y="22" width="76" height="16" rx="8" fill="{c}"/><rect x="-26" y="52" width="52" height="16" rx="8" fill="{c2}"/></g>' for k in range(3))
    return cards + _lbl(label, 168)

def el_shadow(c, c2, label):
    return f'''<circle cx="0" cy="-62" r="52" fill="#1E293B" stroke="{c2}" stroke-width="8"/>
<path d="M-96 122 a96 96 0 0 1 192 0 Z" fill="#1E293B" stroke="{c2}" stroke-width="8"/>
<circle cx="-22" cy="-66" r="10" fill="{c2}"><animate attributeName="opacity" values=".4;1;.4" dur="1.5s" repeatCount="indefinite"/></circle>
<circle cx="22" cy="-66" r="10" fill="{c2}"><animate attributeName="opacity" values="1;.4;1" dur="1.5s" repeatCount="indefinite"/></circle>
<path d="M-52 -104 a62 62 0 0 1 104 0 l-14 22 a48 48 0 0 0 -76 0 Z" fill="{c2}"/>''' + _lbl(label, 172)

def el_windows(c, c2, label):
    return f'''<rect x="-118" y="-104" width="108" height="96" fill="{c}" opacity=".9"/><rect x="10" y="-104" width="108" height="96" fill="{c}" opacity=".65"/>
<rect x="-118" y="8" width="108" height="96" fill="{c}" opacity=".65"/><rect x="10" y="8" width="108" height="96" fill="{c2}" opacity=".9"/>''' + _lbl(label, 158)

def el_exe(c, c2, label):
    return f'''<rect x="-92" y="-118" width="184" height="236" rx="26" fill="#0B1226" stroke="{c2}" stroke-width="10"/>
<rect x="-92" y="-118" width="184" height="58" rx="26" fill="{c2}" opacity=".85"/>
<text x="0" y="-76" text-anchor="middle" font-family="Cond" font-size="44" font-weight="bold" fill="#fff">.EXE</text>
<circle cx="-34" cy="8" r="17" fill="{c2}"/><circle cx="34" cy="8" r="17" fill="{c2}"/>
<path d="M-44 66 h88" stroke="#FDE047" stroke-width="15" stroke-linecap="round"/>''' + _lbl(label, 172)

def el_cookie(c, c2, label):
    chips = ''.join(f'<circle cx="{x}" cy="{y}" r="{r}" fill="#451A03"/>' for x, y, r in [(-38, -34, 15), (28, -52, 12), (48, 22, 16), (-16, 44, 13), (-58, 28, 10)])
    return f'<circle r="96" fill="#D97706" stroke="#92400E" stroke-width="10"/><circle cx="76" cy="-70" r="34" fill="#020617"/>' + chips + _lbl(label, 150)

def el_gamepad(c, c2, label):
    return f'''<path d="M-78 -52 h156 a58 58 0 0 1 58 58 l8 42 a34 34 0 0 1 -58 28 l-28 -30 h-112 l-28 30 a34 34 0 0 1 -58 -28 l8 -42 a58 58 0 0 1 58 -58 Z" fill="{c}" opacity=".26" stroke="{c}" stroke-width="10" stroke-linejoin="round"/>
<path d="M-72 -12 v48 M-96 12 h48" stroke="#F8FAFC" stroke-width="15" stroke-linecap="round"/>
<circle cx="58" cy="-16" r="15" fill="{c2}"/><circle cx="92" cy="16" r="15" fill="#FDE047"/><circle cx="58" cy="44" r="15" fill="#22C55E"/>''' + _lbl(label, 158)

def el_clipboard(c, c2, label):
    lines = ''.join(f'<rect x="-62" y="{-34+k*40}" width="{w}" height="19" rx="9" fill="{c2 if k==1 else c}"/>' for k, w in enumerate([124, 96, 132]))
    return f'''<rect x="-94" y="-108" width="188" height="238" rx="24" fill="#0B1226" stroke="{c}" stroke-width="10"/>
<rect x="-48" y="-132" width="96" height="48" rx="18" fill="{c2}"/>
<circle cx="0" cy="-108" r="13" fill="#F8FAFC"/>{lines}''' + _lbl(label, 182)

def el_screen(c, c2, label):
    return f'''<rect x="-132" y="-88" width="264" height="168" rx="22" fill="#0B1226" stroke="{c}" stroke-width="10"/>
<rect x="-104" y="-60" width="208" height="112" rx="13" fill="{c}" opacity=".22"/>
<circle cx="82" cy="-38" r="14" fill="{c2}"><animate attributeName="opacity" values=".25;1;.25" dur="1.3s" repeatCount="indefinite"/></circle>
<path d="M-78 28 L-24 -22 L22 12 L74 -42" fill="none" stroke="#22C55E" stroke-width="11" stroke-linecap="round"/>
<path d="M0 80 v34 M-58 122 h116" stroke="{c}" stroke-width="13" stroke-linecap="round"/>''' + _lbl(label, 172)

def el_magnifier(c, c2, label):
    return f'''<circle cx="-28" cy="-32" r="88" fill="{c}" opacity=".14" stroke="{c}" stroke-width="15"/>
<path d="M36 32 L118 114" stroke="{c2}" stroke-width="27" stroke-linecap="round"/>
<path d="M-78 -32 h100 M-28 -82 v100" stroke="{c}" stroke-width="9" opacity=".7"/>''' + _lbl(label, 178)

def el_scanner(c, c2, label):
    return f'''<path d="M-112 118 V-96 h34 v214 M112 118 V-96 h-34 v214" fill="none" stroke="{c}" stroke-width="16"/>
<rect x="-52" y="-58" width="104" height="140" rx="20" fill="{c2}" opacity=".30" stroke="{c2}" stroke-width="8"/>
<path d="M-96 0 H96" stroke="#22C55E" stroke-width="12" stroke-linecap="round"><animateTransform attributeName="transform" type="translate" values="0 -72;0 72;0 -72" dur="2.2s" repeatCount="indefinite"/></path>''' + _lbl(label, 172)

def el_trash(c, c2, label):
    return f'''<path d="M-78 -62 h156 l-16 182 h-124 Z" fill="{c}" opacity=".26" stroke="{c}" stroke-width="10" stroke-linejoin="round"/>
<rect x="-98" y="-92" width="196" height="30" rx="15" fill="{c2}"/><rect x="-34" y="-124" width="68" height="32" rx="14" fill="{c2}"/>
<path d="M-36 -22 v102 M0 -22 v102 M36 -22 v102" stroke="{c}" stroke-width="11" stroke-linecap="round"/>''' + _lbl(label, 175)

def el_token(c, c2, label):
    return f'''<circle r="96" fill="{c}" opacity=".20" stroke="{c}" stroke-width="11"/>
<circle r="62" fill="none" stroke="{c}" stroke-width="7" stroke-dasharray="12 11"/>
<text x="0" y="30" text-anchor="middle" font-family="Cond" font-size="76" font-weight="bold" fill="#FDE047">TKN</text>
<path d="M-72 -72 L72 72 M72 -72 L-72 72" stroke="{c2}" stroke-width="16" stroke-linecap="round"><animate attributeName="opacity" values=".45;1;.45" dur="1.6s" repeatCount="indefinite"/></path>''' + _lbl(label, 152)

def el_folder(c, c2, label):
    return f'''<path d="M-128 -72 h96 l34 42 h126 v142 h-256 Z" fill="{c}" opacity=".28" stroke="{c}" stroke-width="10" stroke-linejoin="round"/>
<rect x="-88" y="-104" width="176" height="112" rx="16" fill="#0B1226" stroke="#FDE047" stroke-width="7"/>
<path d="M-58 -62 h116 M-58 -26 h82" stroke="{c2}" stroke-width="15" stroke-linecap="round"/>''' + _lbl(label, 165)

def el_calendar(c, c2, label):
    cells = ''.join(f'<rect x="{-96+(k%4)*52}" y="{-8+(k//4)*48}" width="38" height="34" rx="9" fill="{c2 if k==9 else c}" opacity="{1 if k==9 else .5}"/>' for k in range(12))
    return f'''<rect x="-118" y="-112" width="236" height="224" rx="24" fill="#0B1226" stroke="{c}" stroke-width="10"/>
<rect x="-118" y="-112" width="236" height="52" rx="24" fill="{c2}" opacity=".9"/>
<circle cx="-64" cy="-112" r="13" fill="#F8FAFC"/><circle cx="64" cy="-112" r="13" fill="#F8FAFC"/>{cells}''' + _lbl(label, 165)

def el_handshake(c, c2, label):
    return f'''<path d="M-132 -34 L-52 34 a30 30 0 0 0 42 0 l18 -18 a30 30 0 0 1 42 0 l82 -50" fill="none" stroke="{c}" stroke-width="24" stroke-linecap="round" stroke-linejoin="round"/>
<path d="M-132 -34 l44 -44 l52 52 M132 -34 l-44 -44 l-52 52" fill="none" stroke="{c2}" stroke-width="22" stroke-linecap="round" stroke-linejoin="round"/>
<circle cx="0" cy="-96" r="24" fill="#FDE047"/>''' + _lbl(label, 120)

def el_hook(c, c2, label):
    return f'''<path d="M28 -132 v128 a62 62 0 1 1 -62 -62" fill="none" stroke="{c2}" stroke-width="19" stroke-linecap="round"/>
<path d="M28 -132 l-34 42 M28 -132 l38 34" stroke="{c2}" stroke-width="16" stroke-linecap="round"/>
<circle cx="-66" cy="66" r="38" fill="#FACC15" stroke="#F97316" stroke-width="8"/><text x="-66" y="80" text-anchor="middle" font-size="42" font-weight="bold" fill="#713F12">₹</text>''' + _lbl(label, 168)

def el_crown(c, c2, label):
    return f'''<path d="M-118 72 L-92 -58 L-30 16 L0 -92 L34 16 L94 -58 L118 72 Z" fill="#FACC15" stroke="#F97316" stroke-width="9" stroke-linejoin="round"/>
<rect x="-118" y="72" width="236" height="34" rx="14" fill="#F97316"/>
<circle cx="-92" cy="-78" r="17" fill="{c2}"/><circle cx="0" cy="-112" r="19" fill="{c}"/><circle cx="94" cy="-78" r="17" fill="{c2}"/>''' + _lbl(label, 160)

def el_toggles(c, c2, label):
    rows = ''
    for k in range(3):
        y = -78 + k * 78; on = k != 1
        rows += f'<rect x="-122" y="{y}" width="244" height="56" rx="28" fill="{c2 if on else "#1E293B"}" opacity="{.85 if on else .9}" stroke="{c}" stroke-width="6"/><circle cx="{82 if on else -82}" cy="{y+28}" r="22" fill="#F8FAFC"><animate attributeName="cx" values="{-82 if on else 82};{82 if on else -82};{82 if on else -82}" dur="2.6s" begin="{k*0.35}s" repeatCount="indefinite"/></circle>'
    return rows + _lbl(label, 158)

def el_vault(c, c2, label):
    return f'''<rect x="-118" y="-118" width="236" height="236" rx="34" fill="{c}" opacity=".20" stroke="{c}" stroke-width="11"/>
<circle r="72" fill="none" stroke="#FDE047" stroke-width="13"/>
<path d="M0 -72 V72 M-72 0 H72 M-51 -51 L51 51 M51 -51 L-51 51" stroke="#FDE047" stroke-width="10"/>
<circle r="24" fill="{c2}"/>''' + _lbl(label, 172)

def el_map(c, c2, label):
    dots = ''.join(f'<circle cx="{x}" cy="{y}" r="{r}" fill="{c2 if k%2 else c}"><animate attributeName="opacity" values=".3;1;.3" dur="2s" begin="{k*0.3}s" repeatCount="indefinite"/></circle>' for k, (x, y, r) in enumerate([(-88, -38, 15), (-30, 28, 19), (42, -58, 14), (88, 30, 17), (8, 74, 12)]))
    return f'''<path d="M-132 -78 C-70 -116 -34 -34 24 -66 C74 -94 104 -58 132 -78 V86 C84 112 44 44 -16 78 C-66 106 -102 72 -132 86 Z" fill="{c}" opacity=".16" stroke="{c}" stroke-width="9" stroke-linejoin="round"/>
<path d="M-88 -38 L-30 28 L42 -58 L88 30 L8 74" fill="none" stroke="{c}" stroke-width="6" stroke-dasharray="11 11"/>''' + dots + _lbl(label, 152)

def el_scale(c, c2, label):
    return f'''<path d="M0 -116 V96 M-104 -78 H104" stroke="{c}" stroke-width="13" stroke-linecap="round"/>
<circle cx="0" cy="-116" r="17" fill="#FDE047"/>
<path d="M-104 -78 L-142 12 M-104 -78 L-66 12 M104 -78 L66 12 M104 -78 L142 12" stroke="{c}" stroke-width="8"/>
<path d="M-152 12 a48 26 0 0 0 96 0 Z M56 12 a48 26 0 0 0 96 0 Z" fill="{c2}" opacity=".8"/>
<rect x="-62" y="96" width="124" height="22" rx="11" fill="{c}"/>''' + _lbl(label, 168)

def el_clock(c, c2, label):
    return f'''<circle r="106" fill="#0B1226" stroke="{c}" stroke-width="12"/>
<path d="M0 0 V-72 M0 0 L52 30" stroke="#FDE047" stroke-width="15" stroke-linecap="round"><animateTransform attributeName="transform" type="rotate" values="0;360" dur="7s" repeatCount="indefinite"/></path>
<circle r="15" fill="{c2}"/>
<path d="M-128 58 A142 142 0 0 0 128 58" fill="none" stroke="{c2}" stroke-width="10" stroke-dasharray="18 14"/>''' + _lbl(label, 168)

def el_plant(c, c2, label):
    return f'''<path d="M0 118 V-18" stroke="#22C55E" stroke-width="15" stroke-linecap="round"/>
<path d="M0 -6 C-74 -22 -98 -78 -92 -126 C-40 -118 -4 -76 0 -6 Z" fill="#22C55E" opacity=".85"/>
<path d="M0 -34 C66 -52 92 -102 88 -146 C40 -136 4 -96 0 -34 Z" fill="#4ADE80" opacity=".9"/>
<path d="M-72 118 h144 l-18 44 h-108 Z" fill="{c2}" opacity=".85"/>
<path d="M-118 84 C-60 40 60 40 118 -52" fill="none" stroke="{c}" stroke-width="8" stroke-dasharray="13 12"/>''' + _lbl(label, 212)

def el_moon(c, c2, label):
    return f'''<path d="M62 -112 a116 116 0 1 0 62 172 a92 92 0 1 1 -62 -172 Z" fill="#FDE047" opacity=".92"/>
<circle cx="88" cy="-72" r="13" fill="{c}"><animate attributeName="opacity" values=".3;1;.3" dur="1.8s" repeatCount="indefinite"/></circle>
<circle cx="116" cy="18" r="10" fill="{c2}"><animate attributeName="opacity" values="1;.3;1" dur="1.8s" repeatCount="indefinite"/></circle>
<circle cx="52" cy="92" r="11" fill="{c}"/>''' + _lbl(label, 168)

def el_checklist(c, c2, label):
    rows = ''
    for k in range(3):
        y = -84 + k * 78
        rows += f'<rect x="-122" y="{y}" width="52" height="52" rx="14" fill="#0B1226" stroke="{c}" stroke-width="7"/><path d="M{-112} {y+26} l15 15 l26 -32" fill="none" stroke="#22C55E" stroke-width="11" stroke-linecap="round"/><rect x="-46" y="{y+14}" width="{[150, 112, 136][k]}" height="22" rx="11" fill="{c2 if k==1 else c}" opacity=".88"/>'
    return rows + _lbl(label, 168)

def el_share(c, c2, label):
    return f'''<path d="M-104 42 C-30 42 36 -6 78 -72" fill="none" stroke="{c}" stroke-width="14" stroke-linecap="round" stroke-dasharray="22 16"><animate attributeName="stroke-dashoffset" values="0;-228" dur="2.2s" repeatCount="indefinite"/></path>
<path d="M78 -118 L112 -52 L40 -62 Z" fill="{c2}"/>
<circle cx="-104" cy="42" r="34" fill="{c}"/><circle cx="-104" cy="30" r="13" fill="#F8FAFC"/><path d="M-128 66 a26 20 0 0 1 48 0" fill="#F8FAFC"/>''' + _lbl(label, 118)

def el_warning(c, c2, label):
    return f'''<path d="M0 -122 L126 96 H-126 Z" fill="{c2}" opacity=".24" stroke="{c2}" stroke-width="13" stroke-linejoin="round"/>
<text x="0" y="68" text-anchor="middle" font-family="Cond" font-size="142" font-weight="bold" fill="#FDE047">!</text>''' + _lbl(label, 158)

def el_steps(c, c2, label):
    blocks = ''.join(f'<rect x="{-126+k*66}" y="{72-k*52}" width="62" height="{44+k*52}" rx="13" fill="{c2 if k==3 else c}" opacity="{.55+k*0.14}"><animate attributeName="opacity" values=".4;1;.4" dur="2.4s" begin="{k*0.3}s" repeatCount="indefinite"/></rect>' for k in range(4))
    return blocks + f'<path d="M-112 44 L-46 -8 L22 -58 L96 -112" fill="none" stroke="#FDE047" stroke-width="10" stroke-dasharray="16 13"/>' + _lbl(label, 158)

def el_door(c, c2, label):
    return f'''<rect x="-78" y="-128" width="156" height="256" rx="20" fill="{c}" opacity=".22" stroke="{c}" stroke-width="10"/>
<path d="M-78 -128 L-118 -96 V96 L-78 128" fill="{c2}" opacity=".55"/>
<circle cx="42" cy="0" r="15" fill="#FDE047"/>
<path d="M-40 -76 h80 M-40 76 h80" stroke="{c}" stroke-width="9" opacity=".7"/>''' + _lbl(label, 180)

ELEMENTS = {k[3:]: v for k, v in list(globals().items()) if k.startswith('el_')}

# keyword -> (element, label). Order in Visual Idea decides scene order.
OBJ_RULES = [
 ('counter', ['counter', '5,000', '3,778', '1,200', '4,980', '101.4', '10 crore', '150+', '133 exploit', '33 sites', '33 website', 'zero counter']),
 ('ghost', ['ghostbroker', 'ghost-shaped', 'ghost badge', 'ghostly']),
 ('sword', ['darksword', 'talwaar', 'sword icon', 'sword badge', 'neon sword', 'red sword', 'sword sliding']),
 ('stamp', ['stamp', 'fraud seal', 'stamped']),
 ('chains', ['chains', 'chain']),
 ('hook', ['hook', 'pig-butchering', 'romance-baiting']),
 ('handshake', ['handshake', 'bharosa banao']),
 ('trap', ['trap', 'jaal mein', 'jaal ki', 'trap ring', 'trap net', 'neon trap']),
 ('otp', ['otp']),
 ('eye', ['aankh', 'eye', 'dekh raha', 'dekh rahe', 'mirrored']),
 ('tunnel', ['vpn', 'tunnel', 'auratunnel']),
 ('wallet', ['wallet']),
 ('bank', ['bank']),
 ('coin', ['coin', 'paisa', 'munafa', 'ameer', 'laalach', 'purse', 'money bag']),
 ('graph', ['graph', 'chart', 'profit', 'trading', 'dashboard', 'plant chart']),
 ('chat', ['chat', 'message', 'dost ne link', 'online dost']),
 ('target', ['target', 'nishana', 'nishane', 'reticle']),
 ('question', ['question mark', 'sawal ka nishan', 'sawaal', 'clear nahi', 'saaf nahi', 'pakka nahi', 'tay nahi']),
 ('shield', ['shield', 'bachav', 'bachaav', 'surakshit', 'safe device', 'saaf device', 'saaf phone', 'clean phone', 'clean second']),
 ('stop', ['stop badge', 'stop sign', 'install mat', 'mat karo', 'mat do', 'ruk jao', 'ruko', 'pause hand', 'crossed out', 'red x', 'bada laal x']),
 ('store', ['official store', 'store card', 'store page', 'skills.sh', 'app store', 'store shelf']),
 ('browser', ['browser', 'website window', 'website card', 'web par', 'surge.sh']),
 ('download', ['download', 'install button', 'install-time', 'bina soche install', 'app install', 'install tak', 'install kiya']),
 ('update', ['update', 'patch']),
 ('popup', ['popup', 'permission popup', 'permission request', 'permission list', 'permission maang', 'permission?']),
 ('admin', ['device-admin', 'admin badge', 'admin permission', 'admin keys', 'admin shield']),
 ('call', ['call card', 'phone call', 'turant batao', 'bank ko']),
 ('video', ['long video', 'video card', 'video dekho']),
 ('robot', ['robot', 'ai agent', 'agent robot', 'coding agent']),
 ('agentcard', ['agent cards', 'claude code', 'cursor', 'codex', 'windsurf', 'cline', 'opencode', 'teen coding', 'teen aur agent']),
 ('terminal', ['terminal', 'code lines', 'laal code', 'code terminal']),
 ('script', ['script file', 'script khud', 'doctor.mjs', 'hacker ka script', 'script chala', 'script dikhe']),
 ('grid', ['grid', 'tiles', 'cards ki baadh', 'skill cards', 'wallet cards', 'profile tiles', 'app tiles', 'hazaaron cards', 'cards mein se']),
 ('repolist', ['repo cards', 'repo list', 'github', 'lambi list', 'victim list', 'list mein judte', 'poori list']),
 ('document', ['skill.md', 'document', 'instruction card', 'hidayat', 'hidayaton', 'kagaz']),
 ('play', ['play button']),
 ('shadow', ['hacker ki parchaai', 'chor badge', 'chor file', 'infostealer', 'stealer']),
 ('windows', ['windows window', 'windows infostealer']),
 ('exe', ['.exe', 'dxgibudget', 'icmhost', 'graphics tool']),
 ('cookie', ['cookie']),
 ('gamepad', ['game controller', 'steam', 'roblox', 'game account']),
 ('clipboard', ['clipboard']),
 ('screen', ['screen capture', 'screen snapshot', 'screen live', 'live-stream', 'screen record', 'screen dikh', 'dusri screen', 'screen par', 'screen ke', 'screen mein', 'screen uthata', 'screen bhi']),
 ('magnifier', ['magnifying', 'search mein', 'khojo', 'jaanch', 'check karo', 'naam aur company']),
 ('scanner', ['scanner']),
 ('trash', ['trash', 'skill hata', 'app hatao', 'hata do', 'dragged']),
 ('token', ['token', 'revoke', 'session']),
 ('folder', ['folder', 'localappdata', 'node_modules']),
 ('calendar', ['calendar', '29 october', 'roz ka']),
 ('crown', ['crown', 'root matlab', 'sabse badi chaabi', 'sabse gehri']),
 ('toggles', ['toggle', 'accessibility on', 'accessibility maange', 'accessibility ki', 'accessibility?', 'niyam badal', 'settings toggles', 'switch flipping']),
 ('vault', ['vault', 'tijori', 'keychain', 'gupt chaabi']),
 ('key', ['chaabi', 'root-key', 'key turning', 'password chaabi', 'keys', 'chaabiyon', 'chaabi badalti', 'password badlo', 'password aur']),
 ('lock', ['lock', 'root le', 'temporary root', 'locking shut', 'band karo', 'lock kholti']),
 ('map', ['world map', 'kitna phaila']),
 ('scale', ['balance scale', 'imaandari']),
 ('clock', ['clock', 'countdown', 'jaldi', 'samay lagta', 'deadline']),
 ('plant', ['plant', 'asli investment', 'slow-growing']),
 ('moon', ['moon', 'raaton-raat', 'raat-raat']),
 ('checklist', ['checklist', 'practical demo', 'demo samjho', 'check,', 'pehla check', 'doosra check', 'teesra check', 'chautha check', 'paanchva check']),
 ('share', ['share arrow', 'dost ko bhejo', 'video apne']),
 ('comment', ['comment']),
 ('warning', ['warning', 'khatra', 'khatarnak', 'danger ring', 'warning triangles', 'warning frame', 'warning glow', 'warning rings', 'alert badge']),
 ('steps', ['kadam', 'footstep', 'steps', 'pehla kadam', 'doosra kadam']),
 ('door', ['door', 'darwaza', 'cracked door']),
 ('phone', ['phone', 'iphone', 'android', 'smartphone', 'mobile']),
]
# comment reuses chat element
ELEMENTS['comment'] = el_chat

LABELS = {'phone':'PHONE','graph':'MUNAFA GRAPH','chains':'KABZA CHAINS','lock':'LOCK','key':'CHAABI',
 'stamp':'FAKE STAMP','chat':'CHAT','target':'NISHANA','ghost':'GHOSTBROKER','sword':'DARKSWORD',
 'eye':'KOI DEKH RAHA','otp':'OTP CODE','tunnel':'FREE VPN','wallet':'WALLET','question':'SAWAL',
 'shield':'BACHAV','stop':'RUKO','store':'OFFICIAL STORE','browser':'WEBSITE','download':'DOWNLOAD',
 'update':'UPDATE','popup':'PERMISSION?','admin':'DEVICE-ADMIN','call':'BANK CALL','video':'LONG VIDEO',
 'robot':'AI AGENT','terminal':'TERMINAL','script':'SCRIPT FILE','grid':'CARDS GRID','repolist':'REPO LIST',
 'document':'SKILL.MD','play':'RUN KARO','agentcard':'AGENT CARDS','shadow':'CHOR','windows':'WINDOWS',
 'exe':'FAKE .EXE','cookie':'COOKIES','gamepad':'GAME ACCOUNT','clipboard':'CLIPBOARD','screen':'SCREEN',
 'magnifier':'JAANCH','scanner':'SCANNER','trash':'HATAO','token':'TOKEN','folder':'FOLDER',
 'calendar':'CALENDAR','handshake':'BHAROSA','hook':'JAAL HOOK','crown':'ROOT POWER','toggles':'SETTINGS',
 'vault':'TIJORI','map':'KITNA PHAILA?','scale':'SACH KI HADD','clock':'SAMAY','plant':'ASLI GROWTH',
 'moon':'RAATON-RAAT','checklist':'CHECKLIST','share':'DOST KO BHEJO','comment':'COMMENT',
 'warning':'KHATRA','steps':'KADAM','door':'KHULA DARWAZA','counter':''}

def scene_objects(s, i):
    visual = (s.get('visual') or '').lower()
    core = visual.split('animation:')[-1] if 'animation:' in visual else visual
    core = core.split('. red-blue')[0].split('. animation sentence')[0]
    extra = (s.get('key', '') + ' ' + s.get('roman', '') + ' ' + (s.get('keyword') or '')).lower()
    found = []  # (pos, element)
    for elem, kws in OBJ_RULES:
        pos = None
        for kw in kws:
            p = core.find(kw)
            if p >= 0:
                pos = p if pos is None else min(pos, p)
        if pos is not None:
            found.append((pos, elem))
    found.sort()
    objs = [e for _, e in found]
    # then key/roman matches not already present
    for elem, kws in OBJ_RULES:
        if elem not in objs and any(kw in extra for kw in kws):
            objs.append(elem)
    # number counter text: prefer explicit big number in visual/key/roman
    num = None
    hay = core + ' ' + extra
    m = (re.search(r'(\d+\.\d+[Mm])', hay)
         or re.search(r'(\d[\d,]*\+?)', s.get('key', '').lower())
         or re.search(r'(\d[\d,]*\+)', hay)
         or re.search(r'(\d[\d,]{2,})', core))
    if 'zero counter' in core:
        num = '0'
    elif m and int(re.sub(r'\D', '', m.group(1)) or 0) >= 29:
        num = m.group(1).upper()
        if '29 october' in hay:
            num = '29 OCT'
    elif 'counter' in objs:
        num = 'INSTALLS'
    if num:
        if 'counter' in objs:
            objs.remove('counter')
        objs.insert(0, 'counter')
    # companions: related secondary objects, not generic filler
    COMP = {'stamp':['warning','document'],'ghost':['warning','eye'],'sword':['tunnel','warning'],
     'question':['eye','magnifier'],'shield':['checklist','lock'],'store':['download','checklist'],
     'tunnel':['eye','warning'],'robot':['terminal','document'],'document':['magnifier','shield'],
     'counter':['grid','warning'],'scale':['question','shield'],'map':['question','eye'],
     'plant':['clock','graph'],'moon':['coin','warning'],'video':['share','checklist'],
     'comment':['checklist','share'],'share':['video','chat'],'call':['bank','warning'],
     'otp':['eye','screen'],'vault':['key','lock'],'calendar':['coin','warning'],
     'handshake':['chat','download'],'hook':['coin','chat'],'crown':['key','lock'],
     'scanner':['document','shield'],'trash':['document','stop'],'token':['lock','key'],
     'windows':['shadow','terminal'],'exe':['shadow','folder'],'cookie':['key','browser'],
     'gamepad':['wallet','target'],'clipboard':['eye','screen'],'agentcard':['target','document'],
     'repolist':['grid','magnifier'],'grid':['target','magnifier'],'play':['script','terminal'],
     'popup':['stop','toggles'],'admin':['stop','shield'],'steps':['shield','phone'],
     'door':['lock','warning'],'trap':['coin','graph'],'chains':['lock','phone'],
     'bank':['coin','call'],'wallet':['coin','target'],'browser':['download','warning'],
     'download':['warning','store'],'update':['shield','phone'],'stop':['warning','shield'],
     'eye':['screen','warning'],'target':['warning','eye'],'chat':['phone','warning'],
     'graph':['coin','warning'],'phone':['eye','warning'],'key':['lock','shield'],
     'lock':['key','shield'],'screen':['eye','phone'],'terminal':['script','warning'],
     'script':['terminal','warning'],'magnifier':['document','checklist'],
     'checklist':['shield','magnifier'],'folder':['document','magnifier'],
     'toggles':['popup','warning'],'clock':['warning','graph'],'warning':['eye','shield'],
     'coin':['wallet','graph'],'shadow':['eye','warning']}
    for e in list(objs) + ['shield', 'eye', 'warning']:
        if len(objs) >= 3:
            break
        for c in COMP.get(e, []):
            if len(objs) >= 3:
                break
            if c not in objs:
                objs.append(c)
    fallbacks = [['eye', 'warning'], ['magnifier', 'shield'], ['checklist', 'shield']]
    for e in fallbacks[i % len(fallbacks)]:
        if len(objs) >= 3:
            break
        if e not in objs:
            objs.append(e)
    objs = objs[:3]
    return objs, num

LAYOUTS_P = [
 [(300, 760, 1.55), (790, 1080, 1.35), (360, 1560, 1.65)],          # diagonal
 [(540, 700, 1.75), (270, 1180, 1.30), (810, 1520, 1.45)],          # triangle
 [(245, 800, 1.30), (540, 1120, 1.55), (835, 800, 1.30)],            # horizontal flow arc
 [(540, 650, 1.45), (540, 1080, 1.60), (540, 1560, 1.50)],          # vertical flow
 [(540, 1080, 2.05), (235, 650, 1.05), (845, 1560, 1.25)],          # center big + sides
 [(270, 720, 1.35), (810, 720, 1.35), (540, 1520, 1.75)],           # arc / grid
]
LAYOUTS_L = [
 [(420, 430, 1.45), (1000, 620, 1.30), (1560, 430, 1.45)],
 [(960, 420, 1.65), (420, 760, 1.25), (1500, 760, 1.25)],
 [(360, 600, 1.30), (960, 600, 1.50), (1560, 600, 1.30)],
 [(620, 400, 1.35), (960, 680, 1.45), (1300, 400, 1.35)],
 [(960, 600, 1.95), (380, 400, 1.05), (1540, 820, 1.15)],
 [(480, 420, 1.30), (1440, 420, 1.30), (960, 820, 1.45)],
]
LAYOUT_NAMES = ['diagonal', 'triangle', 'horizontal-flow', 'vertical-flow', 'center-big', 'arc-grid']

def bg_svg(W, H, i, pal):
    c, c2, c3 = pal
    grid = ''.join(f'<path d="M{x} 0 V{H}" stroke="{c}" stroke-width="2" opacity=".10"/>' for x in range(0, W + 1, 135))
    grid += ''.join(f'<path d="M0 {y} H{W}" stroke="{c}" stroke-width="2" opacity=".10"/>' for y in range(0, H + 1, 135))
    parts = ''
    seed = [(0.08, 0.30), (0.90, 0.24), (0.16, 0.62), (0.86, 0.58), (0.50, 0.88), (0.06, 0.90), (0.94, 0.86), (0.34, 0.16)]
    for k, (fx, fy) in enumerate(seed):
        x = int(((fx + (i % 5) * 0.03) % 1.0) * W); y = int(fy * H)
        parts += f'<circle cx="{x}" cy="{y}" r="{7 + (k % 3) * 4}" fill="{[c, c2, c3][k % 3]}" opacity=".7"><animate attributeName="cy" values="{y};{y-46};{y}" dur="{3+k*0.4}s" repeatCount="indefinite"/><animate attributeName="opacity" values=".25;.85;.25" dur="{3+k*0.4}s" repeatCount="indefinite"/></circle>'
    bars = ''
    n = 26
    for k in range(n):
        x = int(W * k / n); bw = int(W / n * 0.55); h = 80 + ((k * 37 + i * 53) % 175)
        bars += f'<rect x="{x}" y="{H-h}" width="{bw}" height="{h}" rx="8" fill="{c if k % 3 else c2}" opacity=".38"><animate attributeName="height" values="{h};{max(24, h-52)};{h}" dur="{1.8 + (k % 5) * 0.3}s" repeatCount="indefinite"/><animate attributeName="y" values="{H-h};{H-max(24, h-52)};{H-h}" dur="{1.8 + (k % 5) * 0.3}s" repeatCount="indefinite"/></rect>'
    beams = f'''<path d="M{-80} {int(H*0.78)} L{W+80} {int(H*0.30)}" stroke="{c2}" stroke-width="4" opacity=".28" stroke-dasharray="26 20"><animate attributeName="stroke-dashoffset" values="0;-368" dur="7s" repeatCount="indefinite"/></path>
<path d="M{-80} {int(H*0.36)} L{W+80} {int(H*0.92)}" stroke="{c}" stroke-width="4" opacity=".28" stroke-dasharray="26 20"><animate attributeName="stroke-dashoffset" values="0;368" dur="8s" repeatCount="indefinite"/></path>
<circle cx="{int(W*0.92)}" cy="{int(H*0.82)}" r="{int(W*0.30)}" fill="none" stroke="{c2}" stroke-width="5" stroke-dasharray="20 16" opacity=".35"><animateTransform attributeName="transform" type="rotate" values="0 {int(W*0.92)} {int(H*0.82)};360 {int(W*0.92)} {int(H*0.82)}" dur="40s" repeatCount="indefinite"/></circle>
<circle cx="{int(W*0.06)}" cy="{int(H*0.52)}" r="{int(W*0.22)}" fill="none" stroke="{c}" stroke-width="5" stroke-dasharray="20 16" opacity=".35"><animateTransform attributeName="transform" type="rotate" values="360 {int(W*0.06)} {int(H*0.52)};0 {int(W*0.06)} {int(H*0.52)}" dur="34s" repeatCount="indefinite"/></circle>'''
    return f'<svg class="bgsvg" viewBox="0 0 {W} {H}" preserveAspectRatio="none">{grid}{beams}{parts}{bars}</svg>'

def scene_svg(s, i, orient, W, H, objs, num):
    pal = PALETTES[i % len(PALETTES)]
    layout = (LAYOUTS_P if orient == 'portrait' else LAYOUTS_L)[i % 6]
    # rotate object order on some layouts so main object position varies
    order = list(range(3))
    if i % 6 in (1, 4):
        order = [1, 2, 0] if i % 12 < 6 else [2, 0, 1]
    placed = [None] * 3
    for slot, oi in enumerate(order):
        placed[slot] = objs[oi]
    arrows = ''
    pts = [(x, y) for x, y, _ in layout]
    for a, b in [(0, 1), (1, 2)]:
        x1, y1 = pts[a]; x2, y2 = pts[b]
        arrows += f'''<line x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}" stroke="#FDE047" stroke-width="7" stroke-dasharray="24 18" opacity=".75"><animate attributeName="stroke-dashoffset" values="0;-336" dur="3.2s" repeatCount="indefinite"/></line>
<circle cx="{x2}" cy="{y2}" r="17" fill="#FDE047" opacity=".9"><animate attributeName="r" values="11;21;11" dur="1.7s" repeatCount="indefinite"/></circle>'''
    groups = ''
    for slot, elem in enumerate(placed):
        x, y, sc = layout[slot]
        sc = sc * (1.16 if orient == 'portrait' else 1.10)
        label = num if elem == 'counter' else LABELS.get(elem, elem.upper())
        if elem == 'document' and 'skill' not in ((s.get('visual') or '') + (s.get('roman') or '')).lower():
            label = 'DOCUMENT'
        c, c2 = pal[slot % 3], pal[(slot + 1) % 3]
        glow = f'<circle r="{int(150*sc)}" fill="{c}" opacity=".13"><animate attributeName="r" values="{int(138*sc)};{int(164*sc)};{int(138*sc)}" dur="3s" repeatCount="indefinite"/></circle>'
        groups += (f'<g transform="translate({x} {y})"><g class="el" id="el{i+1}_{slot}">{glow}'
                   f'<g transform="scale({sc})">{ELEMENTS[elem](c, c2, label)}</g></g></g>')
    return f'<svg class="scenesvg" viewBox="0 0 {W} {H}" preserveAspectRatio="none">{arrows}{groups}</svg>', placed

def title_fs(text, orient):
    width = 980 if orient == 'portrait' else 1640
    n = max(len(text), 1)
    return max(52, min(124 if orient == 'portrait' else 108, int(width / (n * 0.47))))

def stage_html(name, cfg, only=None):
    d = proj_dir(name)
    scenes = json.load(open(os.path.join(d, 'scenes.json')))
    t = json.load(open(os.path.join(d, 'timings.json')))
    starts, ends, total = t['starts'], t['ends'], t['total']
    orient = cfg['orient']
    W, H = (1920, 1080) if orient == 'landscape' else (1080, 1920)
    # dedupe compositions: if same 3-object set repeats, swap 3rd with rotated accent
    seen = {}
    accents = ['eye', 'warning', 'target', 'magnifier', 'shield', 'coin', 'checklist', 'clock']
    plan = []
    for i, s in enumerate(scenes):
        objs, num = scene_objects(s, i)
        key = tuple(sorted(objs))
        if key in seen:
            for acc in accents:
                if acc not in objs:
                    cand = objs[:2] + [acc]
                    if tuple(sorted(cand)) not in seen:
                        objs = cand; key = tuple(sorted(objs)); break
        seen[key] = i
        plan.append((objs, num))
    json.dump([{'scene': i + 1, 'objects': p[0], 'layout': LAYOUT_NAMES[i % 6], 'number': p[1]}
               for i, p in enumerate(plan)], open(os.path.join(d, 'v7-objects.json'), 'w'), indent=1)
    idxs = only if only is not None else list(range(len(scenes)))
    html_scenes, anim = [], []
    clock = 0.0
    for pos, i in enumerate(idxs):
        s = scenes[i]
        if only is not None:
            st, dur = clock, 2.4; clock += 2.4; en = st + dur
        else:
            st, en = starts[i], ends[i]; dur = en - st
        objs, num = plan[i]
        svg, placed = scene_svg(s, i, orient, W, H, objs, num)
        fs1, fs2 = title_fs(s['b1'], orient), title_fs(s['b2'], orient) if s['b2'] else 0
        cap = s['cap']
        cap_plain = re.sub(r'<[^>]+>', '', cap)
        cap_fs = 47 if len(cap_plain) <= 52 else (41 if len(cap_plain) <= 78 else 36)
        html_scenes.append(f'''
<section class="scene clip" id="sc{i+1}" data-start="{st:.2f}" data-duration="{dur:.2f}" data-track-index="0">
  {bg_svg(W, H, i, PALETTES[i % len(PALETTES)])}
  {svg}
  <div class="scenenum">{i+1}</div>
  <div class="textside">
    <div class="serif kick" id="k{i+1}">{html.escape(s['kicker'])}</div>
    <div class="big" id="b{i+1}a" style="font-size:{fs1}px">{html.escape(s['b1'])}</div>
    {f'<div class="big" id="b{i+1}b" style="font-size:{fs2}px;color:{COL[s["color"]]}">{html.escape(s["b2"])}</div>' if s['b2'] else ''}
  </div>
  <div class="caption"><span style="font-size:{cap_fs}px">{cap}</span></div>
</section>''')
        dirs = [(-260, 0), (260, 0), (0, 300), (-200, -200), (200, 200), (0, -280)]
        el_anim = ''
        for slot in range(3):
            dx, dy = dirs[(i + slot * 2) % len(dirs)]
            el_anim += f'tl.fromTo("#el{i+1}_{slot}",{{x:{dx},y:{dy},opacity:0,scale:.6,transformOrigin:"center"}},{{x:0,y:0,opacity:1,scale:1,duration:.6,ease:"back.out(1.7)"}},{st+0.25+slot*0.22:.2f});\n'
            el_anim += f'tl.to("#el{i+1}_{slot}",{{y:{-16 if slot%2==0 else 16},duration:1.25,yoyo:true,repeat:{max(2, int((dur-1.2)/1.25)+1)},ease:"sine.inOut"}},{st+1.15+slot*0.2:.2f});\n'
        anim.append(f'''
tl.fromTo("#sc{i+1}",{{opacity:0,scale:1.025}},{{opacity:1,scale:1,duration:.4,ease:"power2.out"}},{max(0, st-0.2):.2f});
slam("#k{i+1}",{st+0.02:.2f}); slam("#b{i+1}a",{st+0.12:.2f}); {f'slam("#b{i+1}b",{st+0.28:.2f});' if s['b2'] else ''}
{el_anim}''')
        if pos < len(idxs) - 1:
            anim.append(f'tl.to("#sc{i+1}",{{opacity:0,scale:.985,duration:.3,ease:"power2.in"}},{en-0.3:.2f});')
    if only is not None:
        total = clock
    if orient == 'landscape':
        layout = '''
.textside{position:absolute;left:0;top:118px;width:1920px;text-align:center;z-index:20}
.kick{font-size:44px}
.caption{position:absolute;top:767px;left:0;right:0;text-align:center;z-index:40;padding:0 220px}
.scenenum{position:absolute;right:56px;top:104px;font-family:Cond;font-size:58px;color:#38BDF8;z-index:20}
#topic{position:absolute;top:40px;right:60px;z-index:50;font-family:SansB;font-size:29px;color:#FCA5A5;background:rgba(127,29,29,.55);border:2px solid #EF4444;padding:11px 27px;border-radius:999px}'''
    else:
        layout = '''
.textside{position:absolute;left:40px;top:196px;width:1000px;text-align:center;z-index:20}
.caption{position:absolute;top:1305px;left:0;right:0;text-align:center;z-index:40;padding:0 44px}
.scenenum{position:absolute;right:52px;top:150px;font-family:Cond;font-size:66px;color:#38BDF8;z-index:20}
#topic{position:absolute;top:128px;left:56px;z-index:50;font-family:SansB;font-size:29px;color:#FCA5A5;background:rgba(127,29,29,.55);border:2px solid #EF4444;padding:11px 27px;border-radius:999px}'''
    doc = f'''<!doctype html>
<html lang="hi" data-resolution="{orient}"><head><meta charset="UTF-8"/>
<meta name="viewport" content="width={W}, height={H}"/>
<script src="https://cdn.jsdelivr.net/npm/gsap@3.15.0/dist/gsap.min.js"></script>
<style>
@font-face{{font-family:Cond;src:url(fonts/NotoSansDisplay-CondensedBold.ttf)}}
@font-face{{font-family:SerifIt;src:url(fonts/NotoSerifDisplay-Italic.ttf)}}
@font-face{{font-family:Sans;src:url(fonts/NotoSans-Regular.ttf)}}
@font-face{{font-family:SansB;src:url(fonts/NotoSans-Bold.ttf)}}
*{{margin:0;padding:0;box-sizing:border-box}}
html,body{{width:{W}px;height:{H}px;overflow:hidden;background:#020617;font-family:Sans,sans-serif}}
#root{{position:relative;width:{W}px;height:{H}px;overflow:hidden;background:radial-gradient(1150px 850px at 90% 4%,rgba(239,68,68,.34) 0%,rgba(2,6,23,0) 56%),radial-gradient(1050px 950px at 4% 96%,rgba(37,99,235,.42) 0%,rgba(2,6,23,0) 56%),#020617;color:#F8FAFC}}
.clip{{position:absolute;inset:0}}
#progress{{position:absolute;top:0;left:0;height:12px;width:{W}px;background:linear-gradient(90deg,#EF4444,#38BDF8);box-shadow:0 0 24px #EF4444;transform-origin:left;z-index:60}}
#badge{{position:absolute;top:48px;left:58px;z-index:60;font-family:SansB;font-size:36px;letter-spacing:2px;color:#F8FAFC;text-shadow:0 0 18px #38BDF8}}
#badge i{{display:inline-block;width:22px;height:22px;border-radius:50%;background:#EF4444;box-shadow:0 0 18px #EF4444;margin-right:14px}}
.scene{{position:absolute;inset:0;opacity:0}}
.bgsvg,.scenesvg{{position:absolute;inset:0;width:{W}px;height:{H}px}}
.scenesvg{{z-index:10}}
.kick{{font-size:58px;color:#38BDF8;text-shadow:0 0 22px rgba(56,189,248,.85);margin-bottom:8px}}
.big{{font-family:Cond,sans-serif;line-height:1.03;letter-spacing:1px;color:#F8FAFC;text-shadow:0 0 28px rgba(56,189,248,.65),0 0 62px rgba(239,68,68,.38),0 4px 0 rgba(2,6,23,.8)}}
.serif{{font-family:SerifIt,serif;font-style:italic}}
.caption span{{display:inline-block;background:rgba(2,6,23,.92);border:2px solid rgba(56,189,248,.65);color:#F8FAFC;font-family:SansB;line-height:1.3;padding:17px 38px;border-radius:28px;max-width:{W-120}px;box-shadow:0 0 34px rgba(37,99,235,.45)}}
.caption b{{color:#FDE047}}
{layout}
</style></head><body>
<div id="root" data-composition-id="main" data-start="0" data-duration="{total}" data-width="{W}" data-height="{H}">
<div id="progress"></div><div id="badge"><i></i>AIVI DARKNET</div><div id="topic">{cfg['topic']}</div>
{''.join(html_scenes)}
</div>
<script>
window.__timelines=window.__timelines||{{}};
const tl=gsap.timeline({{paused:true}});
tl.fromTo("#progress",{{scaleX:0}},{{scaleX:1,duration:{total},ease:"none"}},0);
function slam(s,t){{tl.fromTo(s,{{y:76,opacity:0,scale:.72}},{{y:0,opacity:1,scale:1,duration:.55,ease:"back.out(1.9)"}},t);}}
{''.join(anim)}
window.__timelines["main"]=tl;tl.seek(0);
</script></body></html>'''
    open(os.path.join(d, 'index.html'), 'w').write(doc)
    print(name, len(idxs), 'scenes html v7, total', total)

def stage_setup(name, cfg):
    """Copy scenes/timings/audio/transcript from batch6 (Voice 1 reuse, no TTS)."""
    d = proj_dir(name)
    src = os.path.join(STUDIO, 'scenes', 'batch6-' + name)
    for f in ['scenes.json', 'timings.json', 'transcript.txt']:
        if os.path.exists(os.path.join(src, f)):
            shutil.copy(os.path.join(src, f), os.path.join(d, f))
    for f in os.listdir(os.path.join(src, 'audio')):
        shutil.copy(os.path.join(src, 'audio', f), os.path.join(d, 'audio', f))
    print(name, 'setup copied from batch6')


def stage_render(name, cfg):
    d = proj_dir(name)
    env = dict(os.environ, TMPDIR=os.path.join(STUDIO, '.tmp'), HYPERFRAMES_CACHE_DIR=os.environ.get('HYPERFRAMES_CACHE_DIR','/hf-cache-aivi'))
    os.makedirs(env['TMPDIR'], exist_ok=True)
    r = subprocess.run(['npx', '-y', 'hyperframes@0.10.56', 'render', '--fps', '24', '--workers', '2', '--output', 'silent.mp4'],
                       cwd=d, env=env, capture_output=True, text=True, timeout=7200)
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
    img = Image.new('RGB', (W, H), (2, 6, 23)); dr = ImageDraw.Draw(img, 'RGBA')
    for (cx, cy, r) in [(W - 60, 80, 250), (40, H - 60, 200)]:
        for a in range(0, 360, 12):
            x1 = cx + r * math.cos(math.radians(a)); y1 = cy + r * math.sin(math.radians(a))
            x2 = cx + r * math.cos(math.radians(a + 6)); y2 = cy + r * math.sin(math.radians(a + 6))
            dr.line([x1, y1, x2, y2], fill=(56, 189, 248), width=6)
    F = os.path.join(d, 'fonts')
    cond = lambda s: ImageFont.truetype(os.path.join(F, 'NotoSansDisplay-CondensedBold.ttf'), s)
    serif = lambda s: ImageFont.truetype(os.path.join(F, 'NotoSerifDisplay-Italic.ttf'), s)
    sansb = lambda s: ImageFont.truetype(os.path.join(F, 'NotoSans-Bold.ttf'), s)
    dr.ellipse([56, 48, 88, 80], fill=(239, 68, 68))
    dr.text((104, 44), 'AIVI DARKNET', font=sansb(36), fill=(248, 250, 252))
    if land:
        dr.text((56, 140), cfg['thumb_kick'], font=serif(56), fill=(56, 189, 248))
        y = 215
        for txt, col in cfg['thumb_lines']:
            fs = 150 if len(txt) <= 10 else 118
            dr.text((52, y), txt, font=cond(fs), fill=tuple(int(col[i:i+2], 16) for i in (1, 3, 5)))
            y += fs + 18
        card = Image.new('RGBA', (460, 520), (0, 0, 0, 0)); cd = ImageDraw.Draw(card)
        cd.rounded_rectangle([10, 10, 450, 510], radius=42, fill=(15, 23, 42, 255), outline=(56,189,248,255), width=4)
        cd.text((230, 55), cfg['thumb_emoji'], font=ImageFont.truetype('/usr/share/fonts/truetype/noto/NotoColorEmoji.ttf', 109), anchor='ma', embedded_color=True)
        cd.text((230, 215), cfg['thumb_label'], font=sansb(40), fill=(248, 250, 252), anchor='ma')
        cd.text((230, 272), cfg['thumb_sub'], font=serif(42), fill=(203, 213, 225), anchor='ma')
        cd.rounded_rectangle([60, 400, 400, 472], radius=36, fill=(239, 68, 68))
        cd.text((230, 416), cfg['thumb_pill'], font=sansb(36), fill=(255, 255, 255), anchor='ma')
        card = card.rotate(4, expand=True, resample=Image.BICUBIC)
        img.paste(card, (760, 105), card)
    else:
        dr.rounded_rectangle([64, 150, 64 + 34 * len(cfg['topic']), 228], radius=39, fill=(127, 29, 29))
        dr.text((102, 168), cfg['topic'], font=sansb(38), fill=(252, 165, 165))
        dr.text((64, 300), cfg['thumb_kick'], font=serif(82), fill=(56, 189, 248))
        y = 415
        for txt, col in cfg['thumb_lines']:
            fs = 210 if len(txt) <= 8 else 168
            dr.text((60, y), txt, font=cond(fs), fill=tuple(int(col[i:i+2], 16) for i in (1, 3, 5)))
            y += fs + 22
        card = Image.new('RGBA', (780, 620), (0, 0, 0, 0)); cd = ImageDraw.Draw(card)
        cd.rounded_rectangle([10, 10, 770, 610], radius=48, fill=(15, 23, 42, 255), outline=(56,189,248,255), width=4)
        cd.text((390, 50), cfg['thumb_emoji'], font=ImageFont.truetype('/usr/share/fonts/truetype/noto/NotoColorEmoji.ttf', 109), anchor='ma', embedded_color=True)
        cd.text((390, 250), cfg['thumb_label'], font=sansb(50), fill=(248, 250, 252), anchor='ma')
        cd.text((390, 325), cfg['thumb_sub'], font=serif(50), fill=(203, 213, 225), anchor='ma')
        cd.rounded_rectangle([140, 440, 640, 535], radius=48, fill=(239, 68, 68))
        cd.text((390, 462), cfg['thumb_pill'], font=sansb(46), fill=(255, 255, 255), anchor='ma')
        card = card.rotate(3, expand=True, resample=Image.BICUBIC)
        img.paste(card, (140, 1010), card)
        pass  # footer band removed (user lock 21 Dec)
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

STAGES = dict(setup=stage_setup, data=stage_data, voice=stage_voice, build=stage_build, html=stage_html,
              render=stage_render, mix=stage_mix, thumb=stage_thumb, frames=stage_frames)

if __name__ == '__main__':
    name, stage = sys.argv[1], sys.argv[2]
    # STOPPED 22 Dec 2026: all three projects are Final Check APPROVED.
    # By the Boss's decision the AuroraEx Long will not be remade; overwriting APPROVED files is banned.
    print(f'STOPPED: {name} is APPROVED — batch7 duplicate chain stopped, do not touch the file.')
    sys.exit(0)
    cfg = PROJECTS[name]
    if stage == 'all':
        for st in ['data', 'voice', 'build', 'html', 'render', 'mix', 'thumb', 'frames']:
            print('===', name, st, flush=True)
            STAGES[st](name, cfg)
    else:
        STAGES[stage](name, cfg)
