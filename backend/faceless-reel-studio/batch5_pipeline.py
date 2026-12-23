# -*- coding: utf-8 -*-
"""AIVI Batch 5 (21 Dec 2026) production pipeline.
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
    d = os.path.join(STUDIO, 'scenes', 'batch5-' + name)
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
    base = 118 if orient == 'landscape' else 158
    if n <= 8: return base
    if n <= 12: return int(base * 0.82)
    if n <= 16: return int(base * 0.68)
    if n <= 22: return int(base * 0.56)
    return int(base * 0.46)


def concept_svg(s, i):
    txt = (s['visual'] + ' ' + s['roman'] + ' ' + s['key']).lower()
    kw = html.escape((s.get('keyword') or s['key']).upper()[:26])
    def has(*ws): return any(w in txt for w in ws)
    # base network backdrop (full frame)
    base = ''.join(f'<circle cx="{x}" cy="{y}" r="7" fill="#38BDF8" opacity=".55"><animate attributeName="opacity" values=".25;.85;.25" dur="2.2s" begin="{(x+y)%5*0.3}s" repeatCount="indefinite"/></circle>' for x,y in [(70,60),(180,330),(830,70),(760,340),(450,40),(90,200),(820,210)])
    base += '<path d="M70 60 L450 40 L830 70 M90 200 L180 330 L760 340 L820 210" stroke="#2563EB" stroke-width="3" fill="none" opacity=".45" stroke-dasharray="10 12"><animate attributeName="stroke-dashoffset" values="0;-220" dur="6s" repeatCount="indefinite"/></path>'
    if has('permission','accessibility','device-admin','device admin'):
        body='<rect x="345" y="175" width="250" height="185" rx="34" fill="rgba(220,38,38,.35)" stroke="#F87171" stroke-width="9"/><path d="M400 175 v-45 a70 70 0 0 1 140 0 v45" fill="none" stroke="#38BDF8" stroke-width="24"/><circle cx="470" cy="255" r="34" fill="#FDE047"/><rect x="458" y="270" width="24" height="55" rx="12" fill="#FDE047"/><rect x="600" y="95" width="230" height="56" rx="16" fill="rgba(220,38,38,.9)"/><text x="715" y="134" text-anchor="middle" font-size="29" font-weight="bold" fill="#fff">PERMISSION?</text>'
    elif has('bank','exchange ko','turant batao'):
        body='<rect x="300" y="110" width="340" height="220" rx="30" fill="rgba(37,99,235,.30)" stroke="#38BDF8" stroke-width="8"/><path d="M285 110 L470 35 L655 110 Z" fill="rgba(220,38,38,.45)" stroke="#F87171" stroke-width="7"/>'+''.join(f'<rect x="{340+k*80}" y="150" width="42" height="130" fill="#7DD3FC"/>' for k in range(4))+'<rect x="620" y="80" width="200" height="56" rx="16" fill="rgba(220,38,38,.9)"/><text x="720" y="119" text-anchor="middle" font-size="30" font-weight="bold" fill="#fff">TURANT BATAO</text>'
    elif has('phone','smartphone','iphone','android','mobile'):
        body='<rect x="370" y="35" width="200" height="350" rx="34" fill="#0F172A" stroke="#38BDF8" stroke-width="8"/><rect x="392" y="80" width="156" height="240" rx="16" fill="rgba(37,99,235,.35)"/><path d="M405 280 L455 210 L495 245 L540 150" fill="none" stroke="#22C55E" stroke-width="13" stroke-linecap="round"/><path d="M340 120 L600 300 M600 120 L340 300" stroke="#EF4444" stroke-width="15" stroke-linecap="round" opacity=".9"><animate attributeName="opacity" values=".35;1;.35" dur="1.6s" repeatCount="indefinite"/></path><circle cx="470" cy="350" r="16" fill="#FDE047"/><rect x="610" y="80" width="190" height="58" rx="16" fill="rgba(220,38,38,.9)"/><text x="705" y="120" text-anchor="middle" font-size="31" font-weight="bold" fill="#fff">KABZA?</text>'
    elif has('graph','profit','investment','paisa','ameer','trading','dashboard','graph'):
        body='<path d="M300 340 H680 M330 340 V80" stroke="#38BDF8" stroke-width="8" stroke-linecap="round"/><path d="M340 300 L450 230 L540 265 L660 110" fill="none" stroke="#22C55E" stroke-width="16" stroke-linecap="round"><animate attributeName="stroke-dasharray" values="0 700;700 0" dur="2.4s" repeatCount="indefinite"/></path><path d="M660 110 L600 115 M660 110 L650 175" stroke="#22C55E" stroke-width="16" stroke-linecap="round"/>'+''.join(f'<circle cx="{x}" cy="{y}" r="34" fill="#FACC15" stroke="#F97316" stroke-width="7"/><text x="{x}" y="{y+12}" text-anchor="middle" font-size="36" font-weight="bold" fill="#713F12">₹</text>' for x,y in [(360,120),(470,85),(585,140)])
    elif has('wallet','crypto','coin','bank','payment','exchange'):
        body='<rect x="300" y="120" width="340" height="210" rx="36" fill="rgba(37,99,235,.30)" stroke="#38BDF8" stroke-width="8"/><path d="M300 185 H640" stroke="#38BDF8" stroke-width="7"/><circle cx="560" cy="260" r="42" fill="#FACC15" stroke="#F97316" stroke-width="8"/><text x="560" y="276" text-anchor="middle" font-size="44" font-weight="bold" fill="#713F12">₹</text><path d="M350 90 L620 360" stroke="#EF4444" stroke-width="14" stroke-linecap="round"><animate attributeName="opacity" values=".35;1;.35" dur="1.5s" repeatCount="indefinite"/></path>'
    elif has('app','store','install','download','skill'):
        tiles=''
        for r in range(2):
            for c in range(3):
                x=320+c*115; y=85+r*135; col='#EF4444' if (r==0 and c==1) else '#2563EB'
                tiles+=f'<rect x="{x}" y="{y}" width="92" height="92" rx="24" fill="{col}" opacity=".85"/><circle cx="{x+46}" cy="{y+46}" r="22" fill="#F8FAFC" opacity=".9"/>'
        body=tiles+'<path d="M470 330 V255 M425 300 L470 345 L515 300" fill="none" stroke="#FDE047" stroke-width="20" stroke-linecap="round" stroke-linejoin="round"><animateTransform attributeName="transform" type="translate" values="0 -12;0 12;0 -12" dur="1.7s" repeatCount="indefinite"/></path><text x="470" y="70" text-anchor="middle" font-size="40" font-weight="bold" fill="#F87171">ANJAAN APP?</text>'
    elif has('permission','accessibility','admin','root','chaabi','key','lock','taala'):
        body='<rect x="345" y="175" width="250" height="185" rx="34" fill="rgba(220,38,38,.35)" stroke="#F87171" stroke-width="9"/><path d="M400 175 v-45 a70 70 0 0 1 140 0 v45" fill="none" stroke="#38BDF8" stroke-width="24"/><circle cx="470" cy="255" r="34" fill="#FDE047"/><rect x="458" y="270" width="24" height="55" rx="12" fill="#FDE047"/><rect x="620" y="95" width="200" height="56" rx="16" fill="rgba(220,38,38,.9)"/><text x="720" y="134" text-anchor="middle" font-size="30" font-weight="bold" fill="#fff">PERMISSION?</text>'
    elif has('chain','jaal','trap','fraud','farzi','scam','dhokha'):
        body='<path d="M300 300 L470 90 L640 300 Z" fill="rgba(220,38,38,.22)" stroke="#EF4444" stroke-width="9" stroke-linejoin="round"/><path d="M365 300 L470 170 L575 300 M410 300 L470 225 L530 300" fill="none" stroke="#F87171" stroke-width="7"/><circle cx="470" cy="300" r="34" fill="#FDE047"/><text x="470" y="80" text-anchor="middle" font-size="44" font-weight="bold" fill="#F87171">JAAL!</text>'
    elif has('agent','robot','ai ','script','doctor','command','terminal','code'):
        body='<rect x="330" y="70" width="280" height="230" rx="48" fill="rgba(37,99,235,.30)" stroke="#38BDF8" stroke-width="8"/><circle cx="415" cy="165" r="28" fill="#EF4444"><animate attributeName="opacity" values=".4;1;.4" dur="1.4s" repeatCount="indefinite"/></circle><circle cx="525" cy="165" r="28" fill="#EF4444"><animate attributeName="opacity" values="1;.4;1" dur="1.4s" repeatCount="indefinite"/></circle><rect x="420" y="235" width="100" height="18" rx="9" fill="#FDE047"/><line x1="470" y1="70" x2="470" y2="30" stroke="#38BDF8" stroke-width="9"/><circle cx="470" cy="26" r="15" fill="#FDE047"/><rect x="285" y="320" width="370" height="52" rx="16" fill="#020617" stroke="#EF4444" stroke-width="5"/><text x="470" y="356" text-anchor="middle" font-size="31" font-weight="bold" fill="#F87171">SCRIPT CHALAYA!</text>'
    elif has('ranking','leaderboard','star','install count','number','5000','5,000','hazaar'):
        bars=''
        for k,h in enumerate([110,180,260]):
            x=330+k*130; bars+=f'<rect x="{x}" y="{340-h}" width="92" height="{h}" rx="16" fill="{"#EF4444" if k==2 else "#2563EB"}"><animate attributeName="height" values="30;{h}" dur="1.8s" begin="{k*0.3}s" repeatCount="indefinite"/></rect>'
        body=bars+'<text x="470" y="70" text-anchor="middle" font-size="46" font-weight="bold" fill="#F87171">NAKLI RANKING?</text>'
    elif has('photo','tasveer','image','metadata','exiftool'):
        body = '<rect x="300" y="55" width="300" height="240" rx="22" fill="#0F172A" stroke="#38BDF8" stroke-width="7"/><circle cx="375" cy="125" r="34" fill="#FDE047"/><path d="M315 280 L425 165 L500 235 L545 195 L590 280 Z" fill="#2563EB"/><path d="M330 90 L570 270" stroke="#EF4444" stroke-width="10" stroke-linecap="round" opacity=".9"><animate attributeName="opacity" values=".35;1;.35" dur="1.6s" repeatCount="indefinite"/></path><rect x="620" y="90" width="170" height="52" rx="14" fill="rgba(220,38,38,.85)"/><text x="705" y="126" text-anchor="middle" font-size="30" font-weight="bold" fill="#fff">CHHUPA CODE</text>'
    elif has('gauge','score','10/10','10.0','critical','khatarnak','danger'):
        body = '<path d="M300 300 A170 170 0 0 1 640 300" fill="none" stroke="#38BDF8" stroke-width="34"/><path d="M520 165 A170 170 0 0 1 640 300" fill="none" stroke="#EF4444" stroke-width="34"/><line x1="470" y1="300" x2="600" y2="185" stroke="#FDE047" stroke-width="14" stroke-linecap="round"><animateTransform attributeName="transform" type="rotate" values="-18 470 300;8 470 300;-18 470 300" dur="2.4s" repeatCount="indefinite"/></line><circle cx="470" cy="300" r="26" fill="#F8FAFC"/><text x="470" y="120" text-anchor="middle" font-size="72" font-weight="bold" fill="#F87171">10.0</text>'
    elif has('wall','firewall','brick'):
        bricks=''
        for r in range(4):
            for c in range(5):
                x=265+c*78+(38 if r%2 else 0); y=80+r*62
                bricks+=f'<rect x="{x}" y="{y}" width="70" height="52" rx="8" fill="rgba(37,99,235,.35)" stroke="#38BDF8" stroke-width="4"/>'
        body=bricks+'<path d="M470 70 L430 150 L500 205 L445 285 L490 340" stroke="#EF4444" stroke-width="13" fill="none" stroke-linecap="round"><animate attributeName="opacity" values=".4;1;.4" dur="1.5s" repeatCount="indefinite"/></path><circle cx="470" cy="205" r="46" fill="rgba(239,68,68,.35)"><animate attributeName="r" values="30;58;30" dur="1.8s" repeatCount="indefinite"/></circle>'
    elif has('darwaza','gate','door','signup'):
        body='<rect x="350" y="45" width="240" height="320" rx="110" fill="rgba(37,99,235,.25)" stroke="#38BDF8" stroke-width="8"/><line x1="470" y1="45" x2="470" y2="365" stroke="#38BDF8" stroke-width="6"/><circle cx="520" cy="215" r="17" fill="#FDE047"/><rect x="430" y="150" width="80" height="70" rx="14" fill="#DC2626"/><path d="M448 150 v-22 a22 22 0 0 1 44 0 v22" fill="none" stroke="#F87171" stroke-width="12"/><circle cx="470" cy="182" r="12" fill="#fff"/>'
    elif has('vpn','tunnel','remote'):
        body=''.join(f'<ellipse cx="470" cy="205" rx="{rx}" ry="{ry}" fill="none" stroke="{"#EF4444" if k%2 else "#38BDF8"}" stroke-width="9" opacity="{0.95-k*0.16}"><animate attributeName="rx" values="{rx-14};{rx+14};{rx-14}" dur="2.6s" begin="{k*0.35}s" repeatCount="indefinite"/></ellipse>' for k,(rx,ry) in enumerate([(300,155),(235,118),(170,82),(105,48)]))+'<circle cx="470" cy="205" r="30" fill="#FDE047"/>'
    elif has('update','patch','version','fix','19.','13.68','theek'):
        body='<path d="M610 130 A165 165 0 1 0 635 255" fill="none" stroke="#22C55E" stroke-width="30" stroke-linecap="round" stroke-dasharray="900"><animate attributeName="stroke-dashoffset" values="900;0" dur="2.2s" repeatCount="indefinite"/></path><path d="M635 190 L700 255 L600 275 Z" fill="#22C55E"/><path d="M400 215 L455 270 L560 150" fill="none" stroke="#F8FAFC" stroke-width="30" stroke-linecap="round" stroke-linejoin="round"/>'
    elif has('server','asa','ftd','device','rack','gitlab'):
        rows=''
        for r in range(3):
            y=75+r*95
            rows+=f'<rect x="285" y="{y}" width="370" height="74" rx="16" fill="#0F172A" stroke="#38BDF8" stroke-width="6"/><circle cx="330" cy="{y+37}" r="13" fill="{"#EF4444" if r==0 else "#22C55E"}"><animate attributeName="opacity" values=".3;1;.3" dur="1.4s" begin="{r*0.4}s" repeatCount="indefinite"/></circle><rect x="375" y="{y+24}" width="210" height="24" rx="12" fill="rgba(56,189,248,.5)"/>'
        body=rows
    elif has('code','script','terminal','command'):
        lines=''.join(f'<rect x="330" y="{105+r*42}" width="{[260,190,300,150][r]}" height="22" rx="11" fill="{"#EF4444" if r==1 else "#38BDF8"}" opacity=".9"><animate attributeName="width" values="40;{[260,190,300,150][r]}" dur="1.8s" begin="{r*0.35}s" repeatCount="indefinite"/></rect>' for r in range(4))
        body='<rect x="285" y="55" width="370" height="300" rx="24" fill="#020617" stroke="#38BDF8" stroke-width="7"/><circle cx="325" cy="88" r="11" fill="#EF4444"/><circle cx="360" cy="88" r="11" fill="#FACC15"/><circle cx="395" cy="88" r="11" fill="#22C55E"/>'+lines+'<text x="470" y="345" text-anchor="middle" font-size="44" font-weight="bold" fill="#FDE047">&lt;/&gt;</text>'
    elif has('upload','cloud'):
        body='<path d="M330 285 a75 75 0 0 1 12-148 a95 95 0 0 1 180-28 a70 70 0 0 1 88 70 a62 62 0 0 1-35 106 Z" fill="rgba(37,99,235,.30)" stroke="#38BDF8" stroke-width="8"/><path d="M470 330 V185 M405 245 L470 180 L535 245" fill="none" stroke="#EF4444" stroke-width="26" stroke-linecap="round" stroke-linejoin="round"><animateTransform attributeName="transform" type="translate" values="0 18;0 -18;0 18" dur="1.8s" repeatCount="indefinite"/></path>'
    elif has('lock','taala','password','key','chaabi','login'):
        body='<rect x="345" y="175" width="250" height="185" rx="34" fill="rgba(220,38,38,.35)" stroke="#F87171" stroke-width="9"/><path d="M400 175 v-45 a70 70 0 0 1 140 0 v45" fill="none" stroke="#38BDF8" stroke-width="24"/><circle cx="470" cy="255" r="34" fill="#FDE047"/><rect x="458" y="270" width="24" height="55" rx="12" fill="#FDE047"/>'
    elif has('user','account','khaata','team','company','admin'):
        people=''
        for (x,y,col) in [(350,190,'#38BDF8'),(470,150,'#F87171'),(590,190,'#38BDF8')]:
            people+=f'<circle cx="{x}" cy="{y}" r="52" fill="{col}"/><path d="M{x-78} {y+150} a78 78 0 0 1 156 0 Z" fill="{col}" opacity=".75"/>'
        body=people+'<path d="M300 110 L640 330 M640 110 L300 330" stroke="#EF4444" stroke-width="12" stroke-linecap="round" opacity=".8"/>'
    elif has('backup','data','file','folder'):
        body='<path d="M300 130 h150 l45 55 h165 v175 h-360 Z" fill="rgba(37,99,235,.30)" stroke="#38BDF8" stroke-width="8"/><rect x="345" y="90" width="250" height="180" rx="18" fill="#0F172A" stroke="#FDE047" stroke-width="6"/><path d="M385 150 h170 M385 195 h130 M385 240 h155" stroke="#7DD3FC" stroke-width="16" stroke-linecap="round"/>'
    elif has('log','check','list','search','jaanch','shak','version check'):
        lines=''.join(f'<rect x="320" y="{95+r*52}" width="{[250,300,210,270][r]}" height="24" rx="12" fill="{"#EF4444" if r==2 else "rgba(56,189,248,.65)"}"/>' for r in range(4))
        body='<rect x="285" y="55" width="370" height="300" rx="24" fill="#0F172A" stroke="#38BDF8" stroke-width="7"/>'+lines+'<circle cx="610" cy="285" r="72" fill="rgba(253,224,71,.18)" stroke="#FDE047" stroke-width="16"/><line x1="662" y1="338" x2="735" y2="405" stroke="#FDE047" stroke-width="26" stroke-linecap="round"/>'
    elif has('shield','safe','bachaav','surakshit','bachao'):
        body='<path d="M470 45 L640 105 V225 C640 310 565 360 470 390 C375 360 300 310 300 225 V105 Z" fill="rgba(34,197,94,.25)" stroke="#22C55E" stroke-width="10"/><path d="M390 215 L450 275 L565 150" fill="none" stroke="#F8FAFC" stroke-width="30" stroke-linecap="round" stroke-linejoin="round"/>'
    elif has('comment','subscribe','aivi'):
        body='<path d="M300 80 h340 v190 h-210 l-85 85 v-85 h-45 Z" fill="rgba(37,99,235,.35)" stroke="#38BDF8" stroke-width="8"/><circle cx="395" cy="175" r="24" fill="#FDE047"/><circle cx="470" cy="175" r="24" fill="#F87171"/><circle cx="545" cy="175" r="24" fill="#22C55E"/>'
    elif has('warning','khatra','hamla','exploit','hack','chor'):
        body='<path d="M470 55 L665 355 H275 Z" fill="rgba(220,38,38,.28)" stroke="#EF4444" stroke-width="11" stroke-linejoin="round"/><text x="470" y="305" text-anchor="middle" font-size="170" font-weight="bold" fill="#FDE047">!</text>'
    else:
        nodes=''.join(f'<circle cx="{x}" cy="{y}" r="{r}" fill="{c}"><animate attributeName="r" values="{r-8};{r+10};{r-8}" dur="2.2s" begin="{k*0.3}s" repeatCount="indefinite"/></circle>' for k,(x,y,r,c) in enumerate([(330,200,52,'#38BDF8'),(470,120,64,'#F87171'),(610,200,52,'#38BDF8'),(470,300,58,'#22C55E')]))
        body='<path d="M330 200 L470 120 L610 200 L470 300 Z M330 200 L610 200 M470 120 L470 300" stroke="#7DD3FC" stroke-width="7" fill="none" opacity=".8"/>'+nodes
    return f'<svg class="scene-svg" viewBox="0 0 940 420" xmlns="http://www.w3.org/2000/svg">{base}{body}<text x="470" y="408" text-anchor="middle" font-size="34" font-weight="bold" letter-spacing="3" fill="#FDE047">{kw}</text></svg>'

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
        cap_len = len(s['sub']) if False else 60
        cap_fs = 46 if cap_len <= 55 else (40 if cap_len <= 90 else 35)
        _words = s['roman'].split(); _n = max(1, len(_words)//3)
        _chunks = [' '.join(_words[k*_n:(k+1)*_n]) if k < 2 else ' '.join(_words[2*_n:]) for k in range(3)]
        flow_chips = '<span class="farrow">➜</span>'.join(f'<span class="fchip" id="fc{i+1}{c}">{html.escape(ch)}</span>' for c, ch in zip('abc', _chunks) if ch)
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
    <div class="termbar"><span class="dot" style="background:#EF4444"></span><span class="dot" style="background:#FACC15"></span><span class="dot" style="background:#22C55E"></span><span class="termtitle">{html.escape(s['label'])}</span></div>
    {concept_svg(s, i)}
    <div class="flow">{flow_chips}</div>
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
slam("#k{i+1}",{st+0.02:.2f}); slam("#b{i+1}a",{st+0.12:.2f}); slam("#b{i+1}b",{st+0.28:.2f});
pop("#card{i+1}",{st+0.35:.2f}); slam("#fc{i+1}a",{st+0.6:.2f}); slam("#fc{i+1}b",{st+0.9:.2f}); slam("#fc{i+1}c",{st+1.2:.2f});
tl.fromTo("#pill{i+1}",{{scale:2,opacity:0,rotate:-14}},{{scale:1,opacity:1,rotate:-4,duration:.38,ease:"power4.in"}},{st+0.9:.2f});
tl.to("#card{i+1}",{{y:-18,duration:1.15,yoyo:true,repeat:{max(3, int((dur-1.8)/1.15)+1)},ease:"sine.inOut"}},{st+1.8:.2f});
tl.to("#pill{i+1}",{{scale:1.09,duration:.55,yoyo:true,repeat:{max(3, int((dur-2.2)/.55)+1)},ease:"sine.inOut"}},{st+2.2:.2f});
tl.fromTo("#beatbar{i+1}",{{scaleX:0}},{{scaleX:1,duration:{max(1.0, dur-2.4):.2f},ease:"none"}},{st+2.0:.2f});
{beats}
{mb}''')
        if i < len(scenes) - 1:
            anim.append(f'tl.to("#sc{i+1}",{{opacity:0,filter:"blur(12px)",scale:.98,duration:.32,ease:"power2.in"}},{en-0.32:.2f});')
    if orient == 'landscape':
        layout = '''
.textside{position:absolute;left:80px;top:250px;width:830px;text-align:left}
.card{position:absolute;left:960px;top:200px;width:880px;padding:14px 36px 16px}
.scene-svg{width:100%;height:340px}
.kick{font-size:52px}
.flow{display:flex;justify-content:center;align-items:center;gap:14px;margin-top:6px;flex-wrap:wrap}
.fchip{font-family:SansB;font-size:30px;color:#F8FAFC;background:rgba(37,99,235,.45);border:2px solid #38BDF8;border-radius:999px;padding:8px 22px}
.farrow{color:#FDE047;font-size:34px}
.cardsub{display:none}
.minibars{display:none}
.pill{margin-top:12px;padding:10px 32px;font-size:34px}
.emoji{font-size:150px}
.caption{position:absolute;top:765px;left:0;right:0;text-align:center;z-index:40;padding:0 120px}
.scenenum{position:absolute;right:64px;top:120px;font-family:Cond;font-size:64px;color:#38BDF8;z-index:5}
#topic{position:absolute;top:44px;right:64px;z-index:50;font-family:SansB,DevB;font-size:30px;color:#FCA5A5;background:rgba(127,29,29,.55);border:2px solid #EF4444;padding:12px 28px;border-radius:999px}
#footer{display:none}'''
    else:
        layout = '''
.textside{position:absolute;left:54px;top:215px;width:972px;text-align:center}
.card{position:absolute;left:44px;top:685px;width:992px;padding:18px 30px 20px}
.scene-svg{width:100%;height:450px}
.pill{display:none}
.flow{display:flex;justify-content:center;align-items:center;gap:12px;margin-top:8px;flex-wrap:wrap}
.fchip{font-family:SansB;font-size:30px;color:#F8FAFC;background:rgba(37,99,235,.45);border:2px solid #38BDF8;border-radius:999px;padding:8px 20px}
.farrow{color:#FDE047;font-size:32px}
.cardsub{display:none}
.minibars{display:none}
.pill{margin-top:14px;padding:12px 34px;font-size:36px}
.emoji{font-size:170px}
.minibars{margin-top:16px}
.pill{margin-top:20px}
.caption{position:absolute;top:1305px;left:0;right:0;text-align:center;z-index:40;padding:0 48px}
.scenenum{position:absolute;right:56px;top:150px;font-family:Cond;font-size:72px;color:#38BDF8;z-index:5}
#topic{position:absolute;top:132px;left:56px;z-index:50;font-family:SansB,DevB;font-size:30px;color:#FCA5A5;background:rgba(127,29,29,.55);border:2px solid #EF4444;padding:12px 28px;border-radius:999px}
#footer{display:none}'''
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
html,body{{width:{W}px;height:{H}px;overflow:hidden;background:#020617;font-family:Sans,Dev,sans-serif}}
#root{{position:relative;width:{W}px;height:{H}px;overflow:hidden;background:radial-gradient(1100px 800px at 88% 5%,rgba(239,68,68,.35) 0%,rgba(2,6,23,0) 55%),radial-gradient(1000px 900px at 5% 95%,rgba(37,99,235,.40) 0%,rgba(2,6,23,0) 55%),#020617;color:#F8FAFC}}
.clip{{position:absolute;inset:0}}
#progress{{position:absolute;top:0;left:0;height:12px;width:{W}px;background:linear-gradient(90deg,#EF4444,#38BDF8);box-shadow:0 0 24px #EF4444;transform-origin:left;z-index:50}}
#badge{{position:absolute;top:52px;left:60px;z-index:50;font-family:SansB;font-size:36px;letter-spacing:2px;color:#F8FAFC;text-shadow:0 0 18px #38BDF8}}
#badge i{{display:inline-block;width:22px;height:22px;border-radius:50%;background:#EF4444;box-shadow:0 0 18px #EF4444;margin-right:14px}}
.decor{{position:absolute;border:5px dashed rgba(56,189,248,.55);border-radius:50%;opacity:.65}}
.scene{{position:absolute;inset:0;opacity:0}}
.kick{{font-size:64px;color:#38BDF8;text-shadow:0 0 22px rgba(56,189,248,.8);margin-bottom:12px}}
.big{{font-family:Cond,DevCond,DevB,sans-serif;line-height:1.04;letter-spacing:0;color:#F8FAFC;text-shadow:0 0 28px rgba(56,189,248,.65),0 0 60px rgba(239,68,68,.35)}}
.serif{{font-family:SerifIt,Dev,serif;font-style:italic}}
.card{{background:rgba(15,23,42,.92);border:3px solid rgba(56,189,248,.75);border-radius:42px;box-shadow:0 0 55px rgba(37,99,235,.55),0 0 90px rgba(239,68,68,.30),inset 0 0 40px rgba(56,189,248,.12);text-align:center;position:absolute}}
.emoji{{font-size:150px;line-height:1.12}}
.cardlabel{{font-family:SansB,DevB;font-size:52px;color:#F8FAFC;text-shadow:0 0 20px rgba(239,68,68,.8);margin-top:16px;letter-spacing:1px}}
.cardsub{{font-family:Sans,Dev;font-size:38px;color:#CBD5E1;margin-top:10px;line-height:1.3}}
.minibars{{margin-top:24px;display:flex;flex-direction:column;gap:12px;align-items:center}}
.minibar{{display:block;height:14px;width:62%;border-radius:999px;background:linear-gradient(90deg,#EF4444,#38BDF8);transform-origin:left}}
.minibar:nth-child(2){{width:48%;background:linear-gradient(90deg,#FACC15,#22C55E)}}
.minibar:nth-child(3){{width:56%;background:linear-gradient(90deg,#EF4444,#F97316)}}
.pill{{display:inline-block;border-radius:999px;padding:15px 38px;font-family:SansB,DevB;color:#fff;font-size:40px;margin-top:28px}}
.beats{{display:flex;align-items:center;justify-content:center;gap:22px;margin-top:30px}}
.beat{{width:34px;height:34px;border-radius:50%;background:#38BDF8;box-shadow:0 0 18px #38BDF8;opacity:.25;display:inline-block}}
.beatbar{{height:14px;width:470px;border-radius:999px;background:linear-gradient(90deg,#EF4444,#38BDF8);transform-origin:left;display:inline-block}}
.caption span{{display:inline-block;background:rgba(2,6,23,.88);border:2px solid rgba(56,189,248,.6);color:#F8FAFC;font-family:SansB,DevB;line-height:1.3;padding:18px 40px;border-radius:28px;max-width:{W-160}px}}
.caption b{{color:#FDE047}}
.termbar{{display:flex;align-items:center;gap:14px;border-bottom:2px solid rgba(56,189,248,.45);padding-bottom:16px;margin-bottom:10px}}
.dot{{width:24px;height:24px;border-radius:50%;display:inline-block}}
.termtitle{{font-family:SansB,DevB;font-size:34px;letter-spacing:2px;color:#7DD3FC;margin-left:14px}}
.visualrow{{display:flex;align-items:center;justify-content:center;gap:44px}}
.diagram{{display:flex;align-items:center;gap:26px}}
.node{{font-family:Cond,DevCond,DevB,sans-serif;font-size:64px;color:#F8FAFC;background:rgba(37,99,235,.28);border:3px solid #38BDF8;border-radius:24px;padding:22px 34px;box-shadow:0 0 34px rgba(56,189,248,.55);max-width:460px}}
.node.hot{{background:rgba(220,38,38,.30);border-color:#F87171;box-shadow:0 0 34px rgba(239,68,68,.6)}}
.arrow{{font-size:64px;color:#FDE047;text-shadow:0 0 22px rgba(253,224,71,.8)}}
{layout}
</style></head><body>
<div id="root" data-composition-id="main" data-start="0" data-duration="{total}" data-width="{W}" data-height="{H}">
<div id="progress"></div><div id="badge"><i></i>AIVI DARKNET</div><div id="topic">{cfg['topic']}</div>
<div class="decor" id="decor1" style="width:560px;height:560px;right:-260px;top:150px"></div>
<div class="decor" id="decor2" style="width:420px;height:420px;left:-210px;bottom:90px"></div>
{''.join(html_scenes)}
<div id="footer"></div>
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
