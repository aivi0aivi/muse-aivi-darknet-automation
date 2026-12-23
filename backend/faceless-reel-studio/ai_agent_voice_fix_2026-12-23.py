# -*- coding: utf-8 -*-
"""AI Agents Part1-5 voice fix — Boss order 23 Dec 2026.
New natural voice: paragraph-wise continuous TTS (4 sentences/paragraph),
conversational connectors, varied speed 93-97, varied paragraph gaps,
loudnorm. Scene timings synced inside the paragraph via silence-detect.
Tool panels per the plan (Burp Part3, MCP hub, remaining word panels).
Rendering is NOT in this script — the render lock queue is separate.
Usage: python3 ai_agent_voice_fix_2026-12-23.py <part1..part5|all>"""
import json, os, re, shutil, subprocess, sys, concurrent.futures

STUDIO = os.path.expanduser('~/workspace/faceless-reel-studio')
VOICE = 'avocado_v2:vdc_31875_hi_in_0c994afa'
CONNECTORS = ['देखो, ', 'अब ', 'मतलब, ', 'और ', 'तो ', 'सुनो, ', 'अच्छा, ']
SPEEDS = [95, 94, 96, 93, 97, 95, 94]
GAPS = [0.42, 0.30, 0.52, 0.36, 0.48, 0.33, 0.45]

CSS = """
.tp{position:absolute;background:rgba(2,6,23,.94);border:4px solid #38BDF8;border-radius:28px;box-shadow:0 0 44px rgba(56,189,248,.35);overflow:hidden}
.tp .tpbar{position:absolute;top:0;left:0;right:0;height:56px;background:rgba(15,23,42,.97);border-bottom:3px solid rgba(56,189,248,.5);font-family:SansB;font-size:29px;color:#7DD3FC;letter-spacing:2px;padding:11px 0 0 150px}
.tp .tpdot{position:absolute;top:18px;width:20px;height:20px;border-radius:50%}
.tprow{position:absolute;left:44px;right:44px;height:58px;background:rgba(15,23,42,.95);border:3px solid rgba(56,189,248,.45);border-radius:16px;font-family:monospace;font-size:31px;color:#E2E8F0;padding:10px 26px;white-space:nowrap;overflow:hidden}
.tprow b{color:#FDE047}.tprow i{color:#22C55E;font-style:normal}.tprow u{color:#F87171;text-decoration:none}
.tpnode{position:absolute;width:340px;height:150px;background:rgba(15,23,42,.96);border:4px solid #38BDF8;border-radius:26px;text-align:center;font-family:SansB;font-size:38px;color:#F8FAFC;padding-top:34px;box-shadow:0 0 36px rgba(56,189,248,.4)}
.tpnode small{display:block;font-size:26px;color:#7DD3FC;margin-top:6px;letter-spacing:2px}
.tphub{position:absolute;width:380px;height:190px;background:rgba(30,27,75,.96);border:5px solid #FACC15;border-radius:50%;text-align:center;font-family:SansB;font-size:52px;color:#FDE047;padding-top:52px;box-shadow:0 0 54px rgba(250,204,21,.45)}
.tphub small{display:block;font-size:25px;color:#F8FAFC;letter-spacing:3px}
.tpcable{position:absolute;height:10px;border-radius:5px;background:repeating-linear-gradient(90deg,#38BDF8 0 34px,transparent 34px 56px);transform-origin:left}
.tppacket{position:absolute;width:38px;height:38px;border-radius:50%;background:#FDE047;box-shadow:0 0 26px #FDE047;z-index:3}
.tpdoc{position:absolute;background:rgba(248,250,252,.97);border-radius:22px;box-shadow:0 0 44px rgba(56,189,248,.35);overflow:hidden}
.tpdoc .tpdhead{height:64px;background:#1D4ED8;color:#fff;font-family:SansB;font-size:32px;padding:14px 34px;letter-spacing:1px}
.tpdoc .tpdline{height:26px;margin:30px 44px 0;border-radius:13px;background:rgba(15,23,42,.28)}
.tpchip{position:absolute;background:rgba(20,83,45,.95);border:3px solid #22C55E;color:#BBF7D0;font-family:SansB;font-size:32px;border-radius:999px;padding:14px 34px;box-shadow:0 0 30px rgba(34,197,94,.4)}
"""

def burp_panel(title, rows):
    r = ''.join(f'<div class="tprow" style="top:{86+i*72}px">{x}</div>' for i, x in enumerate(rows))
    return (f'<div class="tp" style="inset:0"><div class="tpbar">'
            f'<span class="tpdot" style="left:34px;background:#EF4444"></span>'
            f'<span class="tpdot" style="left:72px;background:#FACC15"></span>'
            f'<span class="tpdot" style="left:110px;background:#22C55E"></span>{title}</div>{r}</div>')

def hub_panel(center, nodes):
    # nodes: (label, sub, left, top)
    n = ''.join(f'<div class="tpnode" style="left:{l}px;top:{t}px">{a}<small>{b}</small></div>' for a, b, l, t in nodes)
    cables = ('<div class="tpcable" style="left:360px;top:96px;width:250px"></div>'
              '<div class="tpcable" style="left:970px;top:96px;width:250px"></div>'
              '<div class="tpcable" style="left:360px;top:300px;width:250px"></div>'
              '<div class="tpcable" style="left:970px;top:300px;width:250px"></div>'
              '<div class="tppacket" style="left:360px;top:82px"></div>'
              '<div class="tppacket" style="left:1180px;top:286px"></div>')
    return (f'{cables}<div class="tphub" style="left:600px;top:100px">{center}<small>TOOL PLUG</small></div>{n}')

def doc_panel(head, left=390, width=800, chip=None):
    lines = ''.join(f'<div class="tpdline" style="width:{w}%"></div>' for w in (78, 62, 84, 52))
    c = f'<div class="tpchip" style="left:{left+width-330}px;top:300px">{chip}</div>' if chip else ''
    return (f'<div class="tpdoc" style="left:{left}px;top:8px;width:{width}px;height:376px">'
            f'<div class="tpdhead">{head}</div>{lines}</div>{c}')

def two_panels(a, asub, b, bsub, chip=None):
    c = f'<div class="tpchip" style="left:640px;top:300px">{chip}</div>' if chip else ''
    return (f'<div class="tpnode" style="left:90px;top:60px;width:560px;height:230px;font-size:52px;padding-top:56px">{a}<small>{asub}</small></div>'
            f'<div class="tpcable" style="left:660px;top:170px;width:260px"></div>'
            f'<div class="tppacket" style="left:660px;top:156px"></div>'
            f'<div class="tpnode" style="left:930px;top:60px;width:560px;height:230px;font-size:52px;padding-top:56px;border-color:#EF4444">{b}<small>{bsub}</small></div>{c}')

# (part, scene) -> inner html of .mv  (plan: AIVI-AI-Agents-Series-Tool-Image-Plan-2026-12-23.md)
PANELS = {
 (3, 1): burp_panel('BURP SUITE &bull; PROXY', ['<b>GET</b> /lab/login &nbsp;<i>200 OK</i>', '<b>POST</b> /lab/search &nbsp;<i>200 OK</i>', 'agent &rarr; Burp connect &nbsp;<i>&#10003;</i>', '<u>scope: sirf apna lab</u>']),
 (3, 3): two_panels('SKILL FILE', 'METHOD WALI COPY', 'MCP', 'TOOL KA PLUG'),
 (3, 19): hub_panel('MCP', [('BURP', 'PROXY TOOL', 20, 20), ('BROWSER', 'WEBSITE TOOL', 1220, 20), ('FILE', 'PADHNA-LIKHNA', 20, 232), ('REPORT', 'NATIZA TOOL', 1220, 232)]),
 (3, 23): burp_panel('TOOLS KI LIST', ['1. <b>Burp</b> &mdash; proxy history', '2. <b>Browser</b> &mdash; website kholo', '3. <b>File</b> &mdash; padho / likho', '4. <b>Report</b> &mdash; natija banao']),
 (3, 24): burp_panel('BURP &bull; PROXY HISTORY', ['<b>GET</b> /lab/home &nbsp;<i>200</i>', '<b>GET</b> /lab/profile?id=7 &nbsp;<i>200</i>', '<b>POST</b> /lab/comment &nbsp;<i>302</i>', 'agent history padh raha hai&hellip;']),
 (3, 25): two_panels('AGENT', 'DIMAAG', 'BURP', 'ASLI TOOL', chip='haath mil gaya &#10003;'),
 (3, 32): doc_panel('SKILL FILE &mdash; METHOD', chip='agent padh raha hai'),
 (3, 33): two_panels('MCP', 'PLUG LAGA', 'BURP', 'CONNECT &#10003;', chip='status: green &#10003;'),
 (3, 35): doc_panel('REPORT &mdash; SAAF NATIJA', chip='report ready &#10003;'),
 (1, 9): two_panels('LLM', 'BADA LANGUAGE MODEL', 'DIMAAG', 'SOCHNE WALA HISSA'),
 (1, 10): two_panels('LLM', 'MODEL', 'DIMAAG', 'AASAN BOLI MEIN'),
 (1, 13): hub_panel('TOOLS', [('FILE', 'PADHNA', 20, 20), ('BROWSER', 'WEBSITE', 1220, 20), ('SCAN', 'LAB CHECK', 20, 232), ('REPORT', 'NATIJA', 1220, 232)]),
 (1, 14): burp_panel('TOOL KI MISAL', ['<b>File</b> padhna &nbsp;<i>&#10003;</i>', '<b>Website</b> kholna &nbsp;<i>&#10003;</i>', '<b>Lab scan</b> chalana &nbsp;<i>&#10003;</i>', 'ye sab <b>tool</b> hai']),
 (1, 15): two_panels('DIMAAG', 'ORDER DETA HAI', 'TOOL', 'KAAM KARTA HAI'),
 (1, 16): two_panels('TOOL', 'NATIJA LATA HAI', 'DIMAAG', 'AGLA STEP SOCHTA HAI'),
 (1, 27): burp_panel('LAB TERMINAL &bull; PEHLA TOOL', ['$ agent tool chalao', '&gt; lab page khula &nbsp;<i>OK</i>', '&gt; bunyadi jaankari mili &nbsp;<i>&#10003;</i>', '&gt; natija dimaag ko gaya']),
 (1, 30): doc_panel('REPORT &mdash; HAR NATIJA JUDA', chip='saaf report &#10003;'),
 (1, 56): doc_panel('REPORT PADHNA SEEKHO', chip='samjho, phir maano'),
 (2, 4): doc_panel('SCOPE &mdash; SEEMA LIKHI HUI', chip='andar hi test allowed'),
 (2, 35): doc_panel('ACHHI REPORT', chip='team turant samjhe'),
 (2, 40): doc_panel('REPORT DRAFT &mdash; AGENT', chip='draft ready, check baki'),
 (2, 53): burp_panel('APNI LAB &bull; PRACTICE', ['$ lab start', '&gt; apna system, apna data', '&gt; galti = seekh, nuksaan nahi', '&gt; practice <i>safe</i> &#10003;']),
 (4, 6): two_panels('CHHOTA MODEL', 'TEZ &bull; AASAN KAAM', 'BADA MODEL', 'GEHARI SOCH'),
 (4, 7): two_panels('BADA MODEL', 'MUSHKIL SOCH', 'GEHARA JAWAB', 'SAMAY + PAISA ZYADA'),
 (4, 16): hub_panel('API', [('APP', 'SAWAAL BHEJTA', 20, 20), ('MODEL', 'JAWAB DETA', 1220, 20), ('TOKEN', 'SHABD GINTI', 20, 232), ('COST', 'KHARCHA', 1220, 232)]),
 (4, 17): burp_panel('API KHARCHA &bull; TOKEN', ['token use &uarr; &nbsp;&rarr;&nbsp; kharcha &uarr;', '<b>chhota kaam</b> = chhota model', '<b>bada kaam</b> = bada model', 'counter: <b>1,240 tokens</b>']),
 (4, 32): two_panels('LOCAL MODEL', 'APNA COMPUTER', 'PRIVACY', 'DATA GHAR PAR'),
 (4, 33): two_panels('CLOUD MODEL', 'TAKATWAR SERVER', 'INTERNET', 'CHAHIYE HI CHAHIYE'),
 (5, 7): burp_panel('APNI LAB &bull; SAFE SHURUAAT', ['$ lab alag network par', '&gt; galti yahin, nuksaan nahi', '&gt; fake data, asli data kabhi nahi', '&gt; seekhna <i>safe</i> &#10003;']),
 (5, 9): two_panels('SNAPSHOT', 'PEHLE LO', 'WAPAS AAO', 'KHARAB HAAL FIX'),
 (5, 25): burp_panel('TOOL PERMISSION &bull; SIRF ZAROORI', ['<b>File read</b> &nbsp;<i>allowed &#10003;</i>', '<b>Browser</b> &nbsp;<i>allowed &#10003;</i>', '<b>Delete / bahar bhejna</b> &nbsp;<u>band &#10007;</u>', 'khuli access kabhi nahi']),
 (5, 39): doc_panel('AGENT REPORT = PEHLA DRAFT', chip='final sach mat maano'),
 (5, 46): doc_panel('REPORT CHECK &mdash; 5 BAATEIN', chip='saboot &bull; check &bull; retest'),
}

def dur(path):
    r = subprocess.run(['ffprobe', '-v', 'error', '-show_entries', 'format=duration',
                        '-of', 'csv=p=0', path], capture_output=True, text=True)
    return float(r.stdout.strip())

def silence_gaps(path):
    r = subprocess.run(['ffmpeg', '-i', path, '-af', 'silencedetect=noise=-35dB:d=0.12',
                        '-f', 'null', '-'], capture_output=True, text=True)
    starts = [float(x) for x in re.findall(r'silence_start: ([\d.]+)', r.stderr)]
    ends = [float(x) for x in re.findall(r'silence_end: ([\d.]+)', r.stderr)]
    return [(s + e) / 2 for s, e in zip(starts, ends) if s > 0.25]

def fix(part):
    name = f'ai-agent-part{part}'
    d = os.path.join(STUDIO, 'scenes', name)
    scenes = json.load(open(os.path.join(d, 'scenes.json'), encoding='utf-8'))
    sents = [s['sentence'].strip() for s in scenes]
    n = len(sents)
    # back up the old one (once)
    for f in ['index.html', 'timings.json']:
        bak = os.path.join(d, f + '.bak-pre-voicefix-2026-12-23')
        if not os.path.exists(bak):
            shutil.copy(os.path.join(d, f), bak)
    adir = os.path.join(d, 'audio-natural')
    os.makedirs(adir, exist_ok=True)
    # paragraphs of 4
    paras = [list(range(i, min(i + 4, n))) for i in range(0, n, 4)]
    if len(paras[-1]) == 1 and len(paras) > 1:
        paras[-2].append(paras[-1].pop()); paras.pop()
    def para_text(pi, idxs):
        parts = []
        for j, i in enumerate(idxs):
            s = sents[i]
            if not s.endswith(('।', '?', '!', '…')):
                s += '।'
            parts.append(s)
        text = ' '.join(parts)
        if pi > 0:
            c = CONNECTORS[(pi - 1) % len(CONNECTORS)]
            first = text.split(' ')[0]
            if not text.startswith(c.strip().rstrip(',')):
                text = c + text[0].lower() + text[1:] if c.endswith(', ') else c + text
        return text
    def tts_one(pi):
        idxs = paras[pi]
        out = os.path.join(adir, f'p{pi+1:02d}.mp3')
        text = para_text(pi, idxs)
        open(os.path.join(adir, f'p{pi+1:02d}.txt'), 'w', encoding='utf-8').write(text)
        if os.path.exists(out) and os.path.getsize(out) > 8000:
            return pi, 'cached'
        for attempt in range(3):
            r = subprocess.run(['/opt/hatch/bin/tts', 'speak', '--voice', VOICE, '--language', 'hi',
                                '--speed', str(SPEEDS[pi % len(SPEEDS)]), '--output', out, '--text-stdin'],
                               input=text.encode(), capture_output=True, timeout=300)
            if r.returncode == 0 and os.path.exists(out) and os.path.getsize(out) > 8000:
                return pi, 'ok'
        return pi, 'FAIL ' + (r.stdout + r.stderr).decode(errors='ignore')[-200:]
    with concurrent.futures.ThreadPoolExecutor(max_workers=5) as ex:
        for pi, st in ex.map(tts_one, range(len(paras))):
            print(name, 'para', pi + 1, '/', len(paras), st, flush=True)
            if st.startswith('FAIL'):
                raise SystemExit(f'{name} TTS FAIL para {pi+1}: {st}')
    # timings: silence-synced scene boundaries inside the paragraph
    starts = [0.0] * n
    t = 0.0
    para_durs = []
    for pi, idxs in enumerate(paras):
        path = os.path.join(adir, f'p{pi+1:02d}.mp3')
        pd = dur(path); para_durs.append(pd)
        weights = [max(len(sents[i]), 8) for i in idxs]
        total_w = sum(weights)
        gaps = [g for g in silence_gaps(path) if 0.3 < g < pd - 0.3]
        used = set(); bounds = []
        acc = 0
        for k in range(len(idxs) - 1):
            acc += weights[k]
            expect = pd * acc / total_w
            cand = [(abs(g - expect), gi, g) for gi, g in enumerate(gaps) if gi not in used]
            if cand and min(cand)[0] < 1.4:
                _, gi, g = min(cand); used.add(gi); bounds.append(g)
            else:
                bounds.append(expect)
        bounds = sorted(bounds)
        for k, i in enumerate(idxs):
            starts[i] = round(t + (bounds[k - 1] if k > 0 else 0.0), 2)
        t += pd + GAPS[pi % len(GAPS)]
    total = round(t - GAPS[(len(paras) - 1) % len(GAPS)] + 1.2, 2)
    ends = [round(starts[i + 1], 2) if i + 1 < n else total for i in range(n)]
    durs = [round(ends[i] - starts[i], 2) for i in range(n)]
    json.dump({'starts': starts, 'ends': ends, 'total': total, 'durs': durs,
               'voice': 'natural paragraph-wise Voice 1, speed 93-97 varied, connectors',
               'paras': [len(p) for p in paras]},
              open(os.path.join(d, 'timings.json'), 'w'), ensure_ascii=False)
    # voice.mp3: paragraphs + varied gaps + loudnorm
    inputs, filters, labels = [], [], []
    for pi in range(len(paras)):
        inputs += ['-i', os.path.join(adir, f'p{pi+1:02d}.mp3')]
        filters.append(f'[{pi}:a]aresample=44100,apad=pad_dur={GAPS[pi % len(GAPS)]}[a{pi}]')
        labels.append(f'[a{pi}]')
    filters.append(''.join(labels) + f'concat=n={len(paras)}:v=0:a=1,loudnorm=I=-16:TP=-1.5:LRA=11,apad=pad_dur=1.2[voice]')
    subprocess.run(['ffmpeg', '-y', '-v', 'error'] + inputs + ['-filter_complex', ';'.join(filters),
                    '-map', '[voice]', '-t', str(total), '-c:a', 'libmp3lame', '-b:a', '160k',
                    os.path.join(d, 'audio', 'voice.mp3')], check=True)
    # final.m4a: voice + music + soft whoosh at scene starts
    inputs = ['-i', os.path.join(d, 'audio', 'voice.mp3'), '-stream_loop', '-1',
              '-i', os.path.join(STUDIO, 'assets/music/soft-pad-calm.mp3')]
    filters = ['[0:a]volume=1.0[voice]',
               f'[1:a]atrim=0:{total},volume=0.08,afade=t=in:d=2,afade=t=out:st={total-3}:d=3[music]']
    labels = ['[voice]', '[music]']; idx = 2
    for i, st in enumerate(starts):
        if i > 0:
            inputs += ['-i', os.path.join(STUDIO, 'assets/sfx/whoosh.mp3')]
            filters.append(f'[{idx}:a]adelay={int(st*1000)}|{int(st*1000)},volume=0.16[w{i}]')
            labels.append(f'[w{i}]'); idx += 1
    filters.append(''.join(labels) + f'amix=inputs={len(labels)}:duration=first:normalize=0,alimiter=limit=0.95[aout]')
    subprocess.run(['ffmpeg', '-y', '-v', 'error'] + inputs + ['-filter_complex', ';'.join(filters),
                    '-map', '[aout]', '-t', str(total), '-c:a', 'aac', '-b:a', '160k',
                    os.path.join(d, 'final.m4a')], check=True)
    # transcript (paragraph text = the spoken narration)
    tr = '\n'.join(open(os.path.join(adir, f'p{pi+1:02d}.txt'), encoding='utf-8').read()
                   for pi in range(len(paras)))
    open(os.path.join(d, 'transcript-natural.txt'), 'w', encoding='utf-8').write(tr)
    # ---- index.html retime + tool panels ----
    idx_path = os.path.join(d, 'index.html')
    doc = open(os.path.join(d, 'index.html.bak-pre-voicefix-2026-12-23'), encoding='utf-8').read()
    old = json.load(open(os.path.join(d, 'timings.json.bak-pre-voicefix-2026-12-23')))
    old_starts = old['starts']
    doc = re.sub(r'(id="root"[^>]*data-duration=")[\d.]+(")', rf'\g<1>{total}\2', doc, count=1)
    def sec_repl(m):
        i = int(m.group(2)) - 1
        return f'{m.group(1)}{starts[i]:.2f}" data-duration="{ends[i]-starts[i]:.2f}"'
    doc = re.sub(r'(<section class="scene clip" id="sc(\d+)" data-start=")[\d.]+" data-duration="[\d.]+"',
                 lambda m: f'{m.group(1)}{starts[int(m.group(2))-1]:.2f}" data-duration="{ends[int(m.group(2))-1]-starts[int(m.group(2))-1]:.2f}"', doc)
    # shift GSAP absolute times by the scene delta
    def tl_repl(m):
        sel, num, when = m.group(1), int(m.group(2)), float(m.group(3))
        delta = starts[num - 1] - old_starts[num - 1]
        return m.group(0)[:m.start(3) - m.start(0)] + f'{max(when + delta, 0):.2f});'
    doc = re.sub(r'tl\.\w+\("(#(?:mv|ti|lb|vi|sc)(\d+))[^"]*".*?,\s*([\d.]+)\);', tl_repl, doc)
    doc = re.sub(r'(tl\.fromTo\("#progress".*?duration:)[\d.]+', rf'\g<1>{total}', doc)
    # tool panels
    if '.tprow{' not in doc:
        doc = doc.replace('</style>', CSS + '</style>', 1)
    anims = []
    for (p, sc), inner in PANELS.items():
        if p != part:
            continue
        pat = re.compile(r'(<div class="visual" id="vi%d"><div class="mv" id="mv%d">).*?(</div></div>\s*<div class="vlabel")' % (sc, sc), re.S)
        doc2, cnt = pat.subn(lambda m: m.group(1) + inner + m.group(2), doc, count=1)
        assert cnt == 1, (name, sc, 'panel replace fail')
        doc = doc2
        # remove the old mv animations, add the new ones
        doc = re.sub(r'tl\.\w+\("#mv%d [^"]*".*?,\s*[\d.]+\);\n' % sc, '', doc)
        s = starts[sc - 1]
        anims += [
            f'tl.fromTo("#mv{sc} .tp, #mv{sc} .tpdoc",{{y:60,opacity:0}},{{y:0,opacity:1,duration:.55,ease:"power2.out"}},{s:.2f});',
            f'tl.fromTo("#mv{sc} .tprow",{{x:-90,opacity:0}},{{x:0,opacity:1,duration:.5,stagger:.42,ease:"power2.out"}},{s+0.25:.2f});',
            f'tl.fromTo("#mv{sc} .tpnode, #mv{sc} .tphub",{{y:70,scale:.75,opacity:0}},{{y:0,scale:1,opacity:1,duration:.55,stagger:.4,ease:"back.out(1.7)"}},{s+0.15:.2f});',
            f'tl.fromTo("#mv{sc} .tpcable",{{scaleX:0}},{{scaleX:1,duration:1.1,stagger:.25,ease:"power2.inOut"}},{s+0.55:.2f});',
            f'tl.fromTo("#mv{sc} .tppacket",{{x:0}},{{x:230,duration:1.3,yoyo:true,repeat:5,ease:"sine.inOut"}},{s+0.8:.2f});',
            f'tl.fromTo("#mv{sc} .tpdline",{{scaleX:0,transformOrigin:"left"}},{{scaleX:1,duration:.55,stagger:.35,ease:"power2.out"}},{s+0.4:.2f});',
            f'tl.fromTo("#mv{sc} .tpchip",{{scale:0,rotate:-8}},{{scale:1,rotate:0,duration:.5,ease:"back.out(2)"}},{s+1.5:.2f});',
            f'tl.fromTo("#mv{sc} .tpchip",{{scale:1}},{{scale:1.08,duration:.6,yoyo:true,repeat:6,ease:"sine.inOut"}},{s+2.1:.2f});',
        ]
    if anims:
        doc = doc.replace('window.__timelines["main"]=tl;', '\n'.join(anims) + '\nwindow.__timelines["main"]=tl;', 1)
    assert 'HINDI MEIN' not in doc, 'footer found'
    assert not re.search(r'[\u0900-\u097F]', doc), 'Devanagari on screen'
    open(idx_path, 'w', encoding='utf-8').write(doc)
    print(name, 'DONE total', total, 's =', round(total / 60, 2), 'min, scenes', n,
          'paras', len(paras), 'panels', sum(1 for p, _ in PANELS if p == part), flush=True)
    return total

if __name__ == '__main__':
    arg = sys.argv[1]
    parts = [1, 2, 3, 4, 5] if arg == 'all' else [int(arg.replace('part', ''))]
    for p in parts:
        fix(p)
