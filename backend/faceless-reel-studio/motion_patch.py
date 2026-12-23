# -*- coding: utf-8 -*-
"""Redis-demo level motion patch: terminal/code lines scroll in every scene,
a packet moves around, a connection line draws, counter bars grow — on the GSAP timeline.
Usage: python3 motion_patch.py <scene-dir> [more...]"""
import os, re, sys
STUDIO=os.path.expanduser('~/workspace/faceless-reel-studio')
for name in sys.argv[1:]:
    d=os.path.join(STUDIO,'scenes',name)
    p=os.path.join(d,'index.html')
    doc=open(p,encoding='utf-8').read()
    if 'motion-packet' in doc:
        print(name,'already patched'); continue
    portrait='data-height="1920"' in doc
    cream='data-style="cream"' in doc
    accent='#EA580C' if cream else '#38BDF8'
    accent2='#DC2626' if cream else '#EF4444'
    # overlay geometry inside the visual area, away from subtitle/title
    if portrait:
        code_css='top:470px;left:56px;width:300px'
        code2_css='top:470px;right:56px;width:300px'
        packet_top=820; line_top=900; line_left=140; line_w=800; bars_css='top:960px;left:56px'
    else:
        code_css='top:300px;left:120px;width:420px'
        code2_css='top:300px;right:120px;width:420px'
        packet_top=520; line_top=590; line_left=360; line_w=1200; bars_css='top:610px;left:120px'
    css=f'''
.motion-code{{position:absolute;z-index:15;{code_css};opacity:.85}}
.motion-code2{{position:absolute;z-index:15;{code2_css};opacity:.85}}
.motion-code i,.motion-code2 i{{display:block;height:16px;border-radius:8px;margin:14px 0;background:linear-gradient(90deg,{accent},{accent2})}}
.motion-packet{{position:absolute;z-index:16;top:{packet_top}px;left:{line_left}px;width:34px;height:34px;border-radius:50%;background:#FDE047;border:5px solid {accent2};box-shadow:0 0 22px {accent2}}}
.motion-line{{position:absolute;z-index:14;top:{line_top}px;left:{line_left}px;width:{line_w}px;height:6px;border-radius:3px;background:repeating-linear-gradient(90deg,{accent} 0 26px,transparent 26px 44px);transform-origin:left}}
.motion-bars{{position:absolute;z-index:15;{bars_css};display:flex;align-items:flex-end;gap:10px;height:110px}}
.motion-bars i{{display:block;width:26px;border-radius:8px 8px 0 0;background:linear-gradient(180deg,#FDE047,{accent})}}
'''
    doc=doc.replace('</style>',css+'</style>',1)
    scenes=re.findall(r'<section class="scene clip" id="sc(\d+)" data-start="([\d.]+)" data-duration="([\d.]+)"',doc)
    tweens=[]
    for sid,start,dur in scenes:
        i=int(sid); st=float(start); du=float(dur)
        widths=[(180+((i*37+j*53)%120)) for j in range(5)]
        code=''.join(f'<i style="width:{w}px"></i>' for w in widths)
        code2=''.join(f'<i style="width:{w}px"></i>' for w in reversed(widths))
        bars=''.join(f'<i style="height:{30+((i*29+j*41)%75)}px"></i>' for j in range(5))
        overlay=(f'<div class="motion-code" id="mc{i}">{code}</div>'
                 f'<div class="motion-code2" id="md{i}">{code2}</div>'
                 f'<div class="motion-line" id="ml{i}"></div>'
                 f'<div class="motion-packet" id="mp{i}"></div>'
                 f'<div class="motion-bars" id="mb{i}">{bars}</div>')
        # insert before closing section of this scene
        pat=re.compile(r'(<section class="scene clip" id="sc'+sid+r'".*?)(</section>)',re.S)
        doc=pat.sub(lambda m: m.group(1)+overlay+m.group(2),doc,count=1)
        rep=max(2,int(du/0.9))
        tweens.append(
          f'tl.fromTo("#mc{i} i",{{x:-70,opacity:.25}},{{x:70,opacity:1,duration:.8,yoyo:true,repeat:{rep},stagger:.12,ease:"sine.inOut"}},{st:.2f});'
          f'tl.fromTo("#md{i} i",{{x:70,opacity:.25}},{{x:-70,opacity:1,duration:.8,yoyo:true,repeat:{rep},stagger:.12,ease:"sine.inOut"}},{st:.2f});'
          f'tl.fromTo("#ml{i}",{{scaleX:0}},{{scaleX:1,duration:1.1,yoyo:true,repeat:{max(2,int(du/1.1))},ease:"power2.inOut"}},{st:.2f});'
          f'tl.fromTo("#mp{i}",{{x:0,y:0,scale:.8}},{{x:{line_w-34},y:-46,scale:1.25,duration:1.15,yoyo:true,repeat:{max(2,int(du/1.15))},ease:"sine.inOut"}},{st:.2f});'
          f'tl.fromTo("#mb{i} i",{{scaleY:.35,transformOrigin:"bottom"}},{{scaleY:1.25,duration:.65,yoyo:true,repeat:{max(2,int(du/0.65))},stagger:.1,ease:"sine.inOut"}},{st:.2f});')
    doc=doc.replace('window.__timelines["main"]=tl;','\n'.join(tweens)+'\nwindow.__timelines["main"]=tl;',1)
    assert 'CYBER SECURITY' not in doc or 'HINDI MEIN' not in doc
    open(p,'w',encoding='utf-8').write(doc)
    print(name,'motion patched scenes',len(scenes),'portrait',portrait,'cream',cream)
