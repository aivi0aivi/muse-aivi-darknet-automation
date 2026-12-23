# -*- coding: utf-8 -*-
"""V2: a word-related animated graphic panel in every scene instead of a static icon —
3 keyword cards pop + connection line + growing counter + terminal lines scroll."""
import os, re, sys, json, html
STUDIO=os.path.expanduser('~/workspace/faceless-reel-studio')
for name in sys.argv[1:]:
    d=os.path.join(STUDIO,'scenes',name)
    p=os.path.join(d,'index.html')
    doc=open(p,encoding='utf-8').read()
    if 'motion-panel' in doc:
        print(name,'already v2'); continue
    portrait='data-height="1920"' in doc
    cream='data-style="cream"' in doc
    scenes_data=json.load(open(os.path.join(d,'scenes.json')))
    accent='#EA580C' if cream else '#38BDF8'
    accent2='#DC2626' if cream else '#EF4444'
    panel_bg='rgba(255,255,255,.92)' if cream else 'rgba(2,6,23,.88)'
    ink='#201713' if cream else '#F8FAFC'
    if portrait:
        panel_css='top:430px;left:40px;width:1000px;height:660px'
        card_w=280; term_h=150
    else:
        panel_css='top:266px;left:210px;width:1500px;height:420px'
        card_w=420; term_h=110
    css=f'''
.motion-panel{{position:absolute;z-index:18;{panel_css};background:{panel_bg};border:4px solid {accent};border-radius:36px;overflow:hidden}}
.mp-cards{{position:absolute;top:70px;left:0;right:0;display:flex;justify-content:center;gap:28px}}
.mp-card{{width:{card_w}px;padding:26px 14px;border-radius:24px;border:4px solid {accent};color:{ink};font-family:SansB,sans-serif;font-size:34px;text-align:center;background:linear-gradient(160deg,rgba(253,224,71,.28),rgba(249,115,22,.10))}}
.mp-card b{{color:{accent2};display:block;font-size:44px}}
.mp-conn{{position:absolute;top:215px;left:90px;right:90px;height:8px;border-radius:4px;background:repeating-linear-gradient(90deg,{accent} 0 30px,transparent 30px 50px);transform-origin:left}}
.mp-counter{{position:absolute;top:18px;right:34px;font-family:Cond,sans-serif;font-size:64px;color:{accent2}}}
.mp-term{{position:absolute;left:34px;right:34px;bottom:24px;height:{term_h}px;overflow:hidden;border-radius:18px;background:#0B1120;padding:14px 22px}}
.mp-term div{{color:#7DD3FC;font-family:monospace;font-size:27px;line-height:1.55;white-space:nowrap}}
.mp-term div b{{color:#FDE047}}
'''
    doc=doc.replace('</style>',css+'</style>',1)
    # fade the icon into the background so the animated graphic is the main visual
    doc=doc.replace('.vsvg{width:100%;height:100%}','.vsvg{width:100%;height:100%;opacity:.16}')
    secs=re.findall(r'<section class="scene clip" id="sc(\d+)" data-start="([\d.]+)" data-duration="([\d.]+)"',doc)
    tweens=[]
    for sid,start,dur in secs:
        i=int(sid); st=float(start); du=float(dur)
        s=scenes_data[i-1]
        sub=s.get('subtitle','')
        title=s.get('title','')
        words=[w for w in re.findall(r'[A-Za-z0-9@./-]+',sub) if len(w)>3]
        kws=[]
        for w in [title]+words:
            w=w.strip()
            if w and w.lower() not in [k.lower() for k in kws]: kws.append(w)
            if len(kws)>=3: break
        while len(kws)<3: kws.append('CHECK')
        cards=''.join(f'<div class="mp-card"><b>{j+1}</b>{html.escape(k[:22])}</div>' for j,k in enumerate(kws))
        term=''.join(f'<div>&gt; <b>{html.escape(k[:26])}</b> ... chal raha hai</div>' for k in kws)
        term+=f'<div>&gt; scene {i} <b>motion</b> update ...</div>'
        overlay=(f'<div class="motion-panel" id="mpn{i}"><div class="mp-counter" id="mpc{i}">0</div>'
                 f'<div class="mp-cards">{cards}</div><div class="mp-conn" id="mpn-conn{i}"></div>'
                 f'<div class="mp-term" id="mpt{i}">{term}</div></div>')
        pat=re.compile(r'(<section class="scene clip" id="sc'+sid+r'".*?)(</section>)',re.S)
        doc=pat.sub(lambda m: m.group(1)+overlay+m.group(2),doc,count=1)
        tweens.append(
          f'tl.fromTo("#mpn{i} .mp-card",{{y:90,scale:.7,opacity:0}},{{y:0,scale:1,opacity:1,duration:.55,stagger:.28,ease:"back.out(1.8)"}},{st:.2f});'
          f'tl.to("#mpn{i} .mp-card",{{y:-16,duration:.8,yoyo:true,repeat:{max(2,int(du/0.8))},stagger:.15,ease:"sine.inOut"}},{st+1.1:.2f});'
          f'tl.fromTo("#mpn-conn{i}",{{scaleX:0}},{{scaleX:1,duration:1.2,yoyo:true,repeat:{max(2,int(du/1.2))},ease:"power2.inOut"}},{st:.2f});'
          f'tl.fromTo("#mpt{i} div",{{x:-60,opacity:.2}},{{x:0,opacity:1,duration:.5,stagger:.35,ease:"power2.out"}},{st+0.3:.2f});'
          f'tl.to("#mpt{i}",{{y:-18,duration:.9,yoyo:true,repeat:{max(2,int(du/0.9))},ease:"sine.inOut"}},{st+1.4:.2f});'
          f'{{const o{{v:0}};tl.to(o,{{v:{i*7+13},duration:{max(1.2,du-0.6):.2f},ease:"power1.out",onUpdate:()=>{{const e=document.getElementById("mpc{i}");if(e)e.textContent=Math.round(o.v);}}}},{st:.2f});}}')
    doc=doc.replace('window.__timelines["main"]=tl;','\n'.join(tweens)+'\nwindow.__timelines["main"]=tl;',1)
    open(p,'w',encoding='utf-8').write(doc)
    print(name,'v2 patched',len(secs))
