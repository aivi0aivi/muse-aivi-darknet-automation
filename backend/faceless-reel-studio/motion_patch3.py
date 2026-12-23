# -*- coding: utf-8 -*-
"""V3: remove the panel-template; a DIFFERENT animated graphic per scene kind.
8 layouts: terminal/chat/checklist/packet/progress/scan/door/bars. No duplicate
title card; counters only where they mean something, in progress/bars."""
import os,re,sys,json,html,hashlib
STUDIO=os.path.expanduser('~/workspace/faceless-reel-studio')
def layout_for(kind,i):
    k=kind.split('+')[0]
    m={'mail':'chat','chat':'chat','phone':'chat','mic':'chat','download':'progress','update':'progress','clock':'progress',
       'shield':'checklist','check':'checklist','lock':'checklist','pin':'checklist','search':'scan','eye':'scan','target':'scan',
       'server':'terminal','globe':'terminal','browser':'terminal','code':'terminal','bug':'terminal','ghost':'terminal','hood':'terminal',
       'graph':'bars','card':'bars','tag':'bars','star':'bars','door':'door','key':'door','tunnel':'door','admin':'door','user':'door'}
    return m.get(k,['packet','terminal','chat','bars','scan','checklist','door','progress'][i%8])
for name in sys.argv[1:]:
    d=os.path.join(STUDIO,'scenes',name); p=os.path.join(d,'index.html')
    doc=open(p,encoding='utf-8').read()
    if 'v3g' in doc: print(name,'already v3'); continue
    # remove the v2 panel + its tweens
    doc=re.sub(r'<div class="motion-panel" id="mpn\d+">.*?</div></div></div>','',doc,flags=re.S)
    doc=re.sub(r'tl\.(?:fromTo|to)\("#mpn[^;]*;','',doc)
    doc=re.sub(r'tl\.fromTo\("#mpt[^;]*;','',doc)
    doc=re.sub(r'tl\.to\("#mpt[^;]*;','',doc)
    doc=re.sub(r'\{const o\{v:0\};tl\.to\(o,[^;]*;\}','',doc)
    doc=doc.replace('.vsvg{width:100%;height:100%;opacity:.16}','.vsvg{width:100%;height:100%;opacity:.30}')
    portrait='data-height="1920"' in doc; cream='data-style="cream"' in doc
    scenes=json.load(open(os.path.join(d,'scenes.json')))
    acc='#EA580C' if cream else '#38BDF8'; acc2='#DC2626' if cream else '#EF4444'
    ink='#201713' if cream else '#F8FAFC'; panel='rgba(255,255,255,.94)' if cream else 'rgba(2,6,23,.90)'
    W,H=(1080,1920) if portrait else (1920,1080)
    top=400 if portrait else 250; gh=680 if portrait else 440; gw=980 if portrait else 1560; left=(W-gw)//2
    css=f"""
.v3g{{position:absolute;z-index:18;top:{top}px;left:{left}px;width:{gw}px;height:{gh}px}}
.v3box{{position:absolute;inset:0;background:{panel};border:5px solid {acc};border-radius:34px;overflow:hidden}}
.v3bar{{position:absolute;left:40px;height:26px;border-radius:13px}}
.v3dot{{position:absolute;width:34px;height:34px;border-radius:50%}}
.v3node{{position:absolute;width:120px;height:120px;border-radius:28px;border:5px solid {acc};display:flex;align-items:center;justify-content:center;font-family:SansB,sans-serif;font-size:52px;color:{ink}}}
.v3tick{{position:absolute;width:74px;height:74px;border-radius:50%;border:5px solid #16A34A;color:#16A34A;font-size:48px;display:flex;align-items:center;justify-content:center;font-family:SansB,sans-serif}}
.v3row{{position:absolute;left:150px;height:34px;border-radius:17px;background:{acc};opacity:.75}}
.v3bub{{position:absolute;border-radius:30px;padding:22px 30px;font-family:SansB,sans-serif;font-size:40px;color:{ink};border:4px solid {acc}}}
.v3prog{{position:absolute;left:60px;right:60px;top:46%;height:64px;border-radius:32px;border:5px solid {acc};overflow:hidden}}
.v3fill{{height:100%;width:100%;background:linear-gradient(90deg,{acc},{acc2});transform-origin:left}}
.v3pct{{position:absolute;top:16%;left:0;right:0;text-align:center;font-family:Cond,sans-serif;font-size:150px;color:{acc2}}}
.v3col{{position:absolute;bottom:60px;width:110px;border-radius:20px 20px 0 0;transform-origin:bottom}}
.v3door{{position:absolute;top:40px;bottom:40px;width:42%;background:linear-gradient(160deg,{acc},{acc2});border-radius:24px}}
.v3scan{{position:absolute;left:0;right:0;height:14px;background:{acc2};box-shadow:0 0 34px {acc2}}}
.v3ring{{position:absolute;border:6px dashed {acc2};border-radius:50%}}
"""
    doc=doc.replace('</style>',css+'</style>',1)
    secs=re.findall(r'<section class="scene clip" id="sc(\d+)" data-start="([\d.]+)" data-duration="([\d.]+)"',doc)
    tweens=[]
    for sid,start,dur in secs:
        i=int(sid); st=float(start); du=float(dur); s=scenes[i-1]
        kind=s.get('kind',''); lay=layout_for(kind,i)
        rnd=int(hashlib.md5((name+str(i)).encode()).hexdigest()[:6],16)
        key=html.escape((s.get('key') or kind.split('+')[0]).upper()[:18])
        inner=''
        if lay=='terminal':
            bars=''.join(f'<div class="v3bar" style="top:{90+j*74}px;width:{35+(rnd>>j)%55}%;background:{"#FDE047" if j%3==0 else acc}"></div>' for j in range(5 if not portrait else 8))
            inner=f'<div class="v3box"></div><div class="v3dot" style="top:26px;left:36px;background:{acc2}"></div><div class="v3dot" style="top:26px;left:86px;background:#FDE047"></div><div class="v3dot" style="top:26px;left:136px;background:#16A34A"></div>{bars}'
            tw=f'tl.fromTo("#v3{i} .v3bar",{{scaleX:0,transformOrigin:"left"}},{{scaleX:1,duration:.7,stagger:.32,ease:"power2.out"}},{st:.2f});tl.to("#v3{i} .v3bar",{{x:26,duration:.8,yoyo:true,repeat:{max(2,int(du/.8))},stagger:.12,ease:"sine.inOut"}},{st+1.6:.2f});'
        elif lay=='chat':
            inner=(f'<div class="v3bub" style="top:{60 if portrait else 30}px;left:50px;background:{panel}">{key} ?</div>'
                   f'<div class="v3bub" style="top:{230 if portrait else 165}px;right:50px;background:{"#FEE2E2" if cream else "#450A0A"};border-color:{acc2}">&#9888; CHECK KARO</div>'
                   f'<div class="v3bub" style="top:{400 if portrait else 300}px;left:50px;background:{panel}">&#10003; VERIFY</div>')
            tw=f'tl.fromTo("#v3{i} .v3bub",{{y:80,scale:.7,opacity:0}},{{y:0,scale:1,opacity:1,duration:.5,stagger:.55,ease:"back.out(1.8)"}},{st:.2f});tl.to("#v3{i} .v3bub",{{y:-14,duration:.9,yoyo:true,repeat:{max(2,int(du/.9))},stagger:.18,ease:"sine.inOut"}},{st+1.8:.2f});'
        elif lay=='checklist':
            rows=''.join(f'<div class="v3tick" style="top:{60+j*150}px;left:50px">&#10003;</div><div class="v3row" style="top:{82+j*150}px;width:{45+(rnd>>j)%40}%"></div>' for j in range(3 if not portrait else 4))
            inner=f'<div class="v3box"></div>{rows}'
            tw=f'tl.fromTo("#v3{i} .v3tick",{{scale:0,rotation:-40}},{{scale:1,rotation:0,duration:.45,stagger:.6,ease:"back.out(2)"}},{st:.2f});tl.fromTo("#v3{i} .v3row",{{scaleX:0,transformOrigin:"left"}},{{scaleX:1,duration:.6,stagger:.6,ease:"power2.out"}},{st+.2:.2f});'
        elif lay=='packet':
            nodes=''.join(f'<div class="v3node" style="top:{gh//2-60}px;left:{60+j*(gw-240)//2}px">{["&#128187;","&#128225;","&#127919;"][j]}</div>' for j in range(3))
            inner=f'<div class="v3box"></div><div class="v3scan" style="top:{gh//2}px"></div>{nodes}<div class="v3dot" id="v3pk{i}" style="top:{gh//2-17}px;left:110px;background:{acc2};width:44px;height:44px"></div>'
            tw=f'tl.fromTo("#v3{i} .v3node",{{scale:.6,opacity:0}},{{scale:1,opacity:1,duration:.45,stagger:.35,ease:"back.out(1.7)"}},{st:.2f});tl.to("#v3pk{i}",{{x:{gw-300},duration:1.4,yoyo:true,repeat:{max(2,int(du/1.4))},ease:"power1.inOut"}},{st:.2f});'
        elif lay=='progress':
            inner=f'<div class="v3box"></div><div class="v3pct" id="v3pc{i}">0%</div><div class="v3prog"><div class="v3fill" id="v3fl{i}"></div></div>'
            tw=(f'tl.fromTo("#v3fl{i}",{{scaleX:0}},{{scaleX:1,duration:{max(1.4,du-.8):.2f},ease:"power1.inOut"}},{st:.2f});'
                f'{{const o{{v:0}};tl.to(o,{{v:100,duration:{max(1.4,du-.8):.2f},ease:"power1.inOut",onUpdate:()=>{{const e=document.getElementById("v3pc{i}");if(e)e.textContent=Math.round(o.v)+"%";}}}},{st:.2f});}}')
        elif lay=='scan':
            inner=f'<div class="v3box"></div><div class="v3ring" style="width:340px;height:340px;left:{gw//2-170}px;top:{gh//2-170}px"></div><div class="v3scan" id="v3sc{i}" style="top:30px"></div><div class="v3pct" style="font-size:90px;top:38%">&#128269;</div>'
            tw=f'tl.to("#v3sc{i}",{{y:{gh-80},duration:1.3,yoyo:true,repeat:{max(2,int(du/1.3))},ease:"sine.inOut"}},{st:.2f});tl.fromTo("#v3{i} .v3ring",{{scale:.7,rotation:0}},{{scale:1.12,rotation:25,duration:1.1,yoyo:true,repeat:{max(2,int(du/1.1))},ease:"sine.inOut"}},{st:.2f});'
        elif lay=='door':
            inner=f'<div class="v3box"></div><div class="v3pct" style="font-size:110px;top:34%">{key}</div><div class="v3door" id="v3dl{i}" style="left:40px"></div><div class="v3door" id="v3dr{i}" style="right:40px"></div>'
            tw=f'tl.to("#v3dl{i}",{{x:-{gw//3},duration:1.2,ease:"power3.out"}},{st+.3:.2f});tl.to("#v3dr{i}",{{x:{gw//3},duration:1.2,ease:"power3.out"}},{st+.3:.2f});tl.fromTo("#v3{i} .v3pct",{{scale:.6,opacity:0}},{{scale:1,opacity:1,duration:.6,ease:"back.out(1.8)"}},{st+1.0:.2f});'
        else: # bars
            cols=''.join(f'<div class="v3col" style="left:{90+j*(gw-220)//5}px;height:{30+(rnd>>(j*3))%60}%;background:linear-gradient(180deg,{acc2},{acc})"></div>' for j in range(6))
            inner=f'<div class="v3box"></div>{cols}'
            tw=f'tl.fromTo("#v3{i} .v3col",{{scaleY:.1}},{{scaleY:1,duration:.8,stagger:.22,ease:"back.out(1.4)"}},{st:.2f});tl.to("#v3{i} .v3col",{{scaleY:.72,duration:.9,yoyo:true,repeat:{max(2,int(du/.9))},stagger:.14,ease:"sine.inOut"}},{st+1.6:.2f});'
        overlay=f'<div class="v3g" id="v3{i}">{inner}</div>'
        pat=re.compile(r'(<section class="scene clip" id="sc'+sid+r'".*?)(</section>)',re.S)
        doc=pat.sub(lambda m:m.group(1)+overlay+m.group(2),doc,count=1)
        tweens.append(tw)
        # the original icon should also move strongly
        tweens.append(f'tl.to("#sc{i} .obj",{{x:{60 if i%2 else -60},rotation:{8 if i%2 else -8},duration:1.0,yoyo:true,repeat:{max(2,int(du))},ease:"sine.inOut"}},{st:.2f});')
    doc=doc.replace('window.__timelines["main"]=tl;','\n'.join(tweens)+'\nwindow.__timelines["main"]=tl;',1)
    open(p,'w',encoding='utf-8').write(doc)
    print(name,'v3 patched',len(secs))
