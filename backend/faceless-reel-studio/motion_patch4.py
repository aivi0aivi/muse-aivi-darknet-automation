# -*- coding: utf-8 -*-
"""V4: a different animated graphic for every scene (aiming for Redis demo level).
Archetype chosen from plan_kind/visual/key-word after removing the static icon:
terminal / flow / checklist / browser / chat / bars / shield / code / orbit / grid.
No panel-template repeats: the archetype follows the scene's meaning, max 2 alike in a row,
labels from the scene's own key words, no duplicate title, no meaningless counters.
Usage: python3 motion_patch4.py ai-agent-part1 [ai-agent-part2 ...]"""
import os, re, sys, json, html, shutil
STUDIO = os.path.expanduser('~/workspace/faceless-reel-studio')

CSS = """
.vlabel{display:none !important}
.mv{position:absolute;left:110px;top:6px;width:1580px;height:392px;z-index:15}
.mv .win{position:absolute;inset:0;background:rgba(2,6,23,.92);border:4px solid #38BDF8;border-radius:30px;overflow:hidden;box-shadow:0 0 44px rgba(56,189,248,.35)}
.mv .winbar{position:absolute;top:0;left:0;right:0;height:58px;background:rgba(15,23,42,.95);border-bottom:3px solid rgba(56,189,248,.5)}
.mv .dot{position:absolute;top:19px;width:20px;height:20px;border-radius:50%}
.mv .wintitle{position:absolute;top:12px;left:150px;font-family:SansB;font-size:30px;color:#7DD3FC;letter-spacing:2px}
.mv .tline{position:absolute;left:56px;font-family:monospace;font-size:36px;color:#E2E8F0;white-space:nowrap}
.mv .tline b{color:#FDE047}.mv .tline i{color:#22C55E;font-style:normal}.mv .tline u{color:#F87171;text-decoration:none}
.mv .pbar{position:absolute;left:56px;bottom:34px;width:1468px;height:18px;border-radius:9px;background:rgba(56,189,248,.18)}
.mv .pfill{height:100%;width:100%;border-radius:9px;background:linear-gradient(90deg,#38BDF8,#22C55E);transform-origin:left}
.mv .cursor{display:inline-block;width:20px;height:38px;background:#FDE047;vertical-align:-6px}
.mv .node{position:absolute;top:96px;width:300px;text-align:center}
.mv .node .circ{width:168px;height:168px;margin:0 auto;border-radius:50%;background:#0B1226;border:6px solid #38BDF8;display:flex;align-items:center;justify-content:center;font-family:Cond;font-size:64px;color:#FDE047;box-shadow:0 0 34px rgba(56,189,248,.5)}
.mv .node .nl{margin-top:16px;font-family:SansB;font-size:31px;color:#F8FAFC}
.mv .conn{position:absolute;top:200px;left:330px;width:920px;height:10px;border-radius:5px;background:repeating-linear-gradient(90deg,#38BDF8 0 34px,transparent 34px 56px);transform-origin:left}
.mv .packet{position:absolute;top:186px;left:330px;width:38px;height:38px;border-radius:50%;background:#FDE047;box-shadow:0 0 26px #FDE047;z-index:3}
.mv .row{position:absolute;left:190px;width:1200px;height:96px;background:rgba(15,23,42,.92);border:3px solid rgba(56,189,248,.55);border-radius:22px;overflow:hidden}
.mv .box{position:absolute;left:34px;top:22px;width:52px;height:52px;border:5px solid #38BDF8;border-radius:12px;color:#22C55E;font-size:48px;line-height:46px;text-align:center;font-family:SansB}
.mv .row .rl{position:absolute;left:126px;top:24px;font-family:SansB;font-size:40px;color:#F8FAFC}
.mv .sweep{position:absolute;left:0;top:0;width:190px;height:100%;background:linear-gradient(90deg,transparent,rgba(253,224,71,.30),transparent)}
.mv .url{position:absolute;top:11px;left:170px;width:980px;height:38px;border-radius:19px;background:rgba(56,189,248,.14);color:#BAE6FD;font-family:monospace;font-size:27px;padding:4px 26px}
.mv .skl{position:absolute;left:70px;height:30px;border-radius:15px;background:rgba(148,163,184,.35)}
.mv .scanline{position:absolute;left:40px;width:1500px;height:8px;border-radius:4px;background:#FDE047;box-shadow:0 0 24px #FDE047}
.mv .warnbadge{position:absolute;right:64px;bottom:52px;background:#7F1D1D;border:4px solid #EF4444;color:#FECACA;font-family:SansB;font-size:38px;padding:18px 34px;border-radius:22px}
.mv .bubble{position:absolute;width:640px;padding:34px 40px;border-radius:34px;font-family:SansB;font-size:42px;line-height:1.25}
.mv .bub-l{left:90px;top:56px;background:#0B1226;border:4px solid #38BDF8;color:#E0F2FE;border-bottom-left-radius:8px}
.mv .bub-r{right:90px;bottom:56px;background:#14532D;border:4px solid #22C55E;color:#DCFCE7;border-bottom-right-radius:8px}
.mv .tdots{position:absolute;left:150px;bottom:74px}
.mv .tdot{display:inline-block;width:26px;height:26px;margin-right:14px;border-radius:50%;background:#38BDF8}
.mv .barwrap{position:absolute;bottom:96px;width:220px;text-align:center}
.mv .bar{margin:0 auto;width:150px;border-radius:18px 18px 0 0;background:linear-gradient(180deg,#F87171,#38BDF8);transform-origin:bottom}
.mv .barlab{margin-top:18px;font-family:SansB;font-size:34px;color:#F8FAFC}
.mv .baseline{position:absolute;left:120px;right:120px;bottom:96px;height:6px;background:rgba(56,189,248,.6)}
.mv .pill{position:absolute;background:#0B1226;border:4px solid #22C55E;color:#BBF7D0;font-family:SansB;font-size:38px;padding:20px 36px;border-radius:999px}
.mv .cline{position:absolute;left:70px;font-family:monospace;font-size:37px;white-space:nowrap;color:#E2E8F0}
.mv .cline b{color:#F472B6}.mv .cline i{color:#7DD3FC;font-style:normal}.mv .cline u{color:#FDE047;text-decoration:none}
.mv .hl{position:absolute;left:36px;width:1508px;height:62px;border-radius:14px;background:rgba(253,224,71,.16);border-left:8px solid #FDE047}
.mv .orbit-ring{position:absolute;left:560px;top:-24px;width:460px;height:460px;border:5px dashed rgba(56,189,248,.65);border-radius:50%}
.mv .center-node{position:absolute;left:665px;top:86px;width:250px;height:250px;border-radius:50%;background:#0B1226;border:6px solid #FDE047;display:flex;align-items:center;justify-content:center;text-align:center;font-family:Cond;font-size:52px;color:#FDE047;padding:20px;box-shadow:0 0 40px rgba(253,224,71,.4)}
.mv .sat{position:absolute;background:#0B1226;border:4px solid #38BDF8;color:#E0F2FE;font-family:SansB;font-size:36px;padding:16px 30px;border-radius:999px;white-space:nowrap}
.mv .cell{position:absolute;width:300px;height:96px;border-radius:20px;background:rgba(15,23,42,.9);border:3px solid rgba(56,189,248,.4)}
.mv .cell .cl{position:absolute;left:0;right:0;top:26px;text-align:center;font-family:SansB;font-size:34px;color:#CBD5E1}
.mv .mag{position:absolute;width:190px;height:190px;border:9px solid #FDE047;border-radius:50%;box-shadow:0 0 30px rgba(253,224,71,.55);z-index:4}
.mv .mag:after{content:"";position:absolute;right:-64px;bottom:-30px;width:110px;height:20px;border-radius:10px;background:#FDE047;transform:rotate(42deg)}
"""

def esc(s): return html.escape(str(s).strip())

def labels(s):
    ks = [k.strip() for k in s.get('key','').split(',') if k.strip()]
    words = [w for w in re.findall(r'[A-Za-z][A-Za-z0-9/-]{2,}', s.get('subtitle',''))]
    out = []
    for w in ks + words:
        if w.lower() not in [x.lower() for x in out] and w.upper() != s.get('title','').strip().upper():
            out.append(w)
    while len(out) < 4:
        out.append(['check','verify','safe','step'][len(out) % 4])
    return [x[:26] for x in out[:4]]

def archetype(s, i, prev):
    t = (s.get('plan_kind','') + ' ' + s.get('visual','') + ' ' + s.get('key','')).lower()
    rules = [
        ('chat', r'chat|bubble|comment|question|why-|bolta|jawab'),
        ('shield', r'shield|lock|gate|vault|permission|suraksha|safety|fence|boundary|wall|prohibit|stop'),
        ('bars', r'cost|token|price|budget|meter|gauge|scale|balance|wallet|coin|bill|thermometer|severity'),
        ('browser', r'browser|website|window|site|login-panel|profile|url'),
        ('grid', r'map|grid|scan|search|magnif|recon|heat|pattern|eyes|read'),
        ('checklist', r'check|list|tick|steps|ladder|stair|pillar|foundation|board'),
        ('flow', r'flow|path|connect|packet|road|travel|router|split|merge|chain|bridge|handshake|plug|cable|hub'),
        ('code', r'code|skill|mcp|tool|gear|config|api|framework|wrench'),
        ('terminal', r'terminal|log|scroll|type|command|history|menu|stream'),
        ('orbit', r'loop|ring|orbit|brain|robot|agent|core|mind|dart|target'),
    ]
    pick = None
    for name, rx in rules:
        if re.search(rx, t):
            pick = name; break
    if pick is None:
        pick = ['flow','terminal','checklist','orbit','code','grid','browser','bars'][i % 8]
    if prev.count(pick) >= 2:
        alt = ['flow','checklist','terminal','orbit','code','grid','shield','chat']
        pick = next(a for a in alt if a != pick)
    return pick

def build(kind, i, s, st, du):
    L = labels(s)
    p = f'mv{i}'
    tw = []
    def T(sel, frm, to, at):
        tw.append(f'tl.fromTo("#{p} {sel}",{frm},{to},{at:.2f});')
    rep = max(2, int(du / 0.9))
    if kind == 'terminal':
        lines = ''.join(f'<div class="tline" style="top:{92+j*66}px">{"$" if j==0 else "&gt;"} <b>{esc(L[j])}</b> {"chalao" if j==0 else "..."} {"<i>OK</i>" if j==2 else ""}</div>' for j in range(3))
        h = f'<div class="win"><div class="winbar"><span class="dot" style="left:34px;background:#EF4444"></span><span class="dot" style="left:72px;background:#FACC15"></span><span class="dot" style="left:110px;background:#22C55E"></span><div class="wintitle">AGENT TERMINAL</div></div>{lines}<div class="tline" style="top:290px">&gt; <u>{esc(L[3])}</u> <span class="cursor"></span></div><div class="pbar"><div class="pfill"></div></div></div>'
        T('.tline', '{x:-34,opacity:.85}', '{x:0,opacity:1,duration:.45,stagger:.22,ease:"power2.out"}', st)
        T('.pfill', '{scaleX:0}', f'{{scaleX:1,duration:{max(1.4,du-1):.2f},ease:"power1.inOut"}}', st + .3)
        T('.cursor', '{opacity:1}', f'{{opacity:0,duration:.4,yoyo:true,repeat:{rep*2}}}', st)
        T('.win', '{y:26}', f'{{y:-10,duration:1.1,yoyo:true,repeat:{rep},ease:"sine.inOut"}}', st + .6)
    elif kind == 'flow':
        nodes = ''.join(f'<div class="node" style="left:{90+j*560}px"><div class="circ">{j+1}</div><div class="nl">{esc(L[j])}</div></div>' for j in range(3))
        h = f'<div class="conn"></div><div class="packet"></div>{nodes}'
        T('.node', '{y:34,scale:.88,opacity:.85}', '{y:0,scale:1,opacity:1,duration:.5,stagger:.24,ease:"back.out(1.7)"}', st)
        T('.conn', '{scaleX:0}', '{scaleX:1,duration:1.3,ease:"power2.inOut"}', st + .2)
        T('.packet', '{x:0}', f'{{x:920,duration:1.6,yoyo:true,repeat:{rep},ease:"sine.inOut"}}', st + .8)
        T('.circ', '{scale:1}', f'{{scale:1.12,duration:.7,yoyo:true,repeat:{rep},stagger:.3,ease:"sine.inOut"}}', st + 1.4)
    elif kind == 'checklist':
        rows = ''.join(f'<div class="row" style="top:{26+j*122}px"><div class="sweep"></div><div class="box">&#10003;</div><div class="rl">{esc(L[j])}</div></div>' for j in range(3))
        h = rows
        T('.row', '{x:-44,opacity:.85}', '{x:0,opacity:1,duration:.45,stagger:.2,ease:"power2.out"}', st)
        T('.box', '{scale:.55,rotate:-18}', '{scale:1,rotate:0,duration:.4,stagger:.2,ease:"back.out(2.2)"}', st + .3)
        T('.sweep', '{x:-220}', f'{{x:1250,duration:1.5,yoyo:true,repeat:{rep},stagger:.35,ease:"sine.inOut"}}', st + 1.2)
    elif kind == 'browser':
        sk = ''.join(f'<div class="skl" style="top:{120+j*62}px;width:{[980,760,1120,620][j]}px"></div>' for j in range(4))
        h = f'<div class="win"><div class="winbar"><span class="dot" style="left:34px;background:#EF4444"></span><span class="dot" style="left:72px;background:#FACC15"></span><span class="dot" style="left:110px;background:#22C55E"></span><div class="url">{esc(L[0].lower().replace(" ","-"))}.lab / {esc(L[1].lower())}</div></div>{sk}<div class="scanline" style="top:96px"></div><div class="warnbadge">{esc(L[2])}</div></div>'
        T('.skl', '{scaleX:.4,transformOrigin:"left"}', '{scaleX:1,duration:.55,stagger:.18,ease:"power2.out"}', st)
        T('.scanline', '{y:0}', f'{{y:262,duration:1.7,yoyo:true,repeat:{rep},ease:"sine.inOut"}}', st + .4)
        T('.warnbadge', '{scale:.7,rotate:-4}', '{scale:1,rotate:0,duration:.5,ease:"back.out(2)"}', st + 1.1)
        T('.warnbadge', '{scale:1}', f'{{scale:1.09,duration:.6,yoyo:true,repeat:{rep},ease:"sine.inOut"}}', st + 1.8)
    elif kind == 'chat':
        h = f'<div class="bubble bub-l">{esc(L[0])}?</div><div class="bubble bub-r">{esc(L[1])} &#10003;</div><div class="tdots"><span class="tdot"></span><span class="tdot"></span><span class="tdot"></span></div>'
        T('.bub-l', '{x:-46,opacity:.85}', '{x:0,opacity:1,duration:.5,ease:"power2.out"}', st)
        T('.tdot', '{y:0}', f'{{y:-24,duration:.38,yoyo:true,repeat:{rep*2},stagger:.14,ease:"sine.inOut"}}', st + .5)
        T('.bub-r', '{x:46,opacity:.85,scale:.92}', '{x:0,opacity:1,scale:1,duration:.55,ease:"back.out(1.6)"}', st + .75)
        T('.bubble', '{y:0,x:0}', f'{{y:-18,x:12,duration:.83,yoyo:true,repeat:{rep+4},stagger:.37,ease:"sine.inOut"}}', st + 1.4)
    elif kind == 'bars':
        hs = [120, 210, 160, 260]
        bars = ''.join(f'<div class="barwrap" style="left:{170+j*360}px"><div class="bar" style="height:{hs[j]}px"></div><div class="barlab">{esc(L[j])}</div></div>' for j in range(4))
        h = f'{bars}<div class="baseline"></div>'
        T('.bar', '{scaleY:.45}', '{scaleY:1,duration:.7,stagger:.2,ease:"back.out(1.4)"}', st)
        T('.bar', '{scaleY:1}', f'{{scaleY:.78,duration:.67,yoyo:true,repeat:{rep+4},stagger:.19,ease:"sine.inOut"}}', st + 1.5)
        T('.barwrap', '{y:0}', f'{{y:-18,duration:.79,yoyo:true,repeat:{rep+4},stagger:.23,ease:"sine.inOut"}}', st + 1.6)
        T('.barlab', '{y:24,opacity:0}', '{y:0,opacity:1,duration:.5,stagger:.32}', st + .3)
    elif kind == 'shield':
        h = (f'<svg style="position:absolute;left:600px;top:6px" width="380" height="380" viewBox="0 0 380 380">'
             f'<path class="shpath" d="M190 18 L330 70 V190 C330 285 268 340 190 364 C112 340 50 285 50 190 V70 Z" fill="rgba(56,189,248,.16)" stroke="#38BDF8" stroke-width="10"/>'
             f'<path class="shcheck" d="M118 196 L172 252 L272 128" fill="none" stroke="#22C55E" stroke-width="26" stroke-linecap="round" stroke-linejoin="round"/></svg>'
             f'<div class="pill" style="left:110px;top:70px">{esc(L[0])}</div>'
             f'<div class="pill" style="right:110px;top:70px;border-color:#38BDF8;color:#BAE6FD">{esc(L[1])}</div>'
             f'<div class="pill" style="left:110px;bottom:44px;border-color:#FDE047;color:#FEF08A">{esc(L[2])}</div>'
             f'<div class="pill" style="right:110px;bottom:44px">{esc(L[3])}</div>')
        T('.shpath', '{strokeDasharray:1200,strokeDashoffset:420}', '{strokeDashoffset:0,duration:1.2,ease:"power2.inOut"}', st)
        T('.shcheck', '{strokeDasharray:260,strokeDashoffset:130}', '{strokeDashoffset:0,duration:.7,ease:"power2.out"}', st + .7)
        T('.pill', '{scale:.7,opacity:.85}', '{scale:1,opacity:1,duration:.45,stagger:.2,ease:"back.out(2)"}', st + .4)
        T('.pill', '{y:0,x:0}', f'{{y:-16,x:14,duration:.73,yoyo:true,repeat:{rep+3},stagger:.25,ease:"sine.inOut"}}', st + 1.9)
        T('svg', '{scale:1,rotate:0}', f'{{scale:1.06,rotate:2.5,duration:.83,yoyo:true,repeat:{rep+3},ease:"sine.inOut"}}', st + 1.2)
    elif kind == 'code':
        lines = ''.join(f'<div class="cline" style="top:{86+j*68}px"><b>{["agent","tool","check","result"][j]}</b>.<i>{esc(L[j].lower().replace(" ","_"))}</i>(<u>lab</u>)</div>' for j in range(4))
        h = f'<div class="win"><div class="winbar"><span class="dot" style="left:34px;background:#EF4444"></span><span class="dot" style="left:72px;background:#FACC15"></span><span class="dot" style="left:110px;background:#22C55E"></span><div class="wintitle">SKILL / CODE</div></div><div class="hl" style="top:74px"></div>{lines}</div>'
        T('.cline', '{x:-36,opacity:.85}', '{x:0,opacity:1,duration:.45,stagger:.2,ease:"power2.out"}', st)
        T('.hl', '{y:0}', f'{{y:204,duration:1.8,yoyo:true,repeat:{rep},ease:"steps(3)"}}', st + .6)
        T('.win', '{y:22}', f'{{y:-8,duration:1.1,yoyo:true,repeat:{rep},ease:"sine.inOut"}}', st + .5)
    elif kind == 'orbit':
        sats = [(90, 40), (1210, 40), (90, 300), (1210, 300)]
        sh = ''.join(f'<div class="sat" style="left:{x}px;top:{y}px">{esc(L[j])}</div>' for j, (x, y) in enumerate(sats))
        h = f'<div class="orbit-ring"></div><div class="center-node">{esc(s.get("label","AGENT")[:18])}</div>{sh}'
        T('.orbit-ring', '{rotate:0}', f'{{rotate:180,duration:{max(2.2,du-1):.2f},ease:"none"}}', st)
        T('.sat', '{scale:.7,opacity:.85}', '{scale:1,opacity:1,duration:.45,stagger:.2,ease:"back.out(2)"}', st + .3)
        T('.center-node', '{scale:.8}', f'{{scale:1.07,duration:.85,yoyo:true,repeat:{rep},ease:"sine.inOut"}}', st + .5)
        T('.sat', '{y:0}', f'{{y:-18,duration:.95,yoyo:true,repeat:{rep},stagger:.28,ease:"sine.inOut"}}', st + 1.6)
    else:
        cells = ''
        gl = labels(s) + [w for w in re.findall(r'[A-Za-z][A-Za-z0-9/-]{2,}', s.get('subtitle','')) if w.lower() not in [x.lower() for x in labels(s)]]
        while len(gl) < 6: gl.append(['check','verify','safe','step','lab','rule'][len(gl)%6])
        for j in range(6):
            x = 150 + (j % 3) * 460; y = 40 + (j // 3) * 180
            cells += f'<div class="cell" style="left:{x}px;top:{y}px;width:400px"><div class="cl">{esc(gl[j][:22])}</div></div>'
        h = f'{cells}<div class="mag" style="left:120px;top:20px"></div>'
        T('.cell', '{scale:.92,opacity:.85}', '{scale:1,opacity:1,duration:.4,stagger:.14,ease:"back.out(1.6)"}', st)
        T('.mag', '{x:0,y:0}', f'{{x:1080,y:150,duration:2,yoyo:true,repeat:{rep},ease:"sine.inOut"}}', st + .7)
        T('.cell', '{borderColor:"rgba(56,189,248,.4)",y:0}', f'{{borderColor:"#FDE047",y:-16,duration:.71,yoyo:true,repeat:{rep+4},stagger:.27}}', st + 1.4)
    return f'<div class="mv" id="{p}">{h}</div>', tw

for name in sys.argv[1:]:
    d = os.path.join(STUDIO, 'scenes', name)
    p = os.path.join(d, 'index.html')
    doc = open(p, encoding='utf-8').read()
    if 'class="mv"' in doc:
        print(name, 'already v4'); continue
    shutil.copy(p, os.path.join(d, 'index-static-icon.html'))
    scenes = json.load(open(os.path.join(d, 'scenes.json'), encoding='utf-8'))
    doc = doc.replace('</style>', CSS + '</style>', 1)
    secs = re.findall(r'<section class="scene clip" id="sc(\d+)" data-start="([\d.]+)" data-duration="([\d.]+)"', doc)
    assert len(secs) == len(scenes), (name, len(secs), len(scenes))
    tweens, prev, kinds = [], [], []
    from collections import Counter as _C
    counts = _C()
    for sid, start, dur in secs:
        i = int(sid); s = scenes[i - 1]
        kind = archetype(s, i, prev[-2:])
        if counts[kind] >= {'bars':3,'shield':5}.get(kind,6):
            alt = ['flow','checklist','terminal','code','orbit','browser','chat','grid','bars','shield']
            kind = min((a for a in alt if a != kind and counts[a] < {'bars':3,'shield':5}.get(a,6)), key=lambda a: counts[a], default=kind)
        counts[kind] += 1
        prev.append(kind); kinds.append(kind)
        overlay, tw = build(kind, i, s, float(start), float(dur))
        tweens += tw
        pat = re.compile(r'(<div class="visual" id="vi' + sid + r'">).*?(</div>\s*<div class="vlabel")', re.S)
        doc2, n = pat.subn(lambda m: m.group(1) + overlay + m.group(2), doc, count=1)
        assert n == 1, (name, sid)
        doc = doc2
    # vlabel fix: replace the old icon label with the scene's own label
    for sid2, _, _ in secs:
        s2 = scenes[int(sid2) - 1]
        pat2 = re.compile(r'(<div class="vlabel" id="lb' + sid2 + r'"[^>]*>)[^<]*(</div>)')
        doc = pat2.sub(lambda m: m.group(1) + html.escape(s2.get('label','')) + m.group(2), doc, count=1)
    assert 'window.__timelines["main"]=tl;' in doc
    doc = doc.replace('window.__timelines["main"]=tl;', '\n'.join(tweens) + '\nwindow.__timelines["main"]=tl;', 1)
    assert 'HINDI MEIN' not in doc
    open(p, 'w', encoding='utf-8').write(doc)
    from collections import Counter
    print(name, 'v4 patched', len(secs), dict(Counter(kinds)))
