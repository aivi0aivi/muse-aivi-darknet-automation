# -*- coding: utf-8 -*-
# FOOTER BAN (Boss 22 Dec 2026): never a footer. NOTE: the current index.html Dark Neon
# composition was made by qa_layout_fix.py (Style 2) — running this old cream generate.py would
# overwrite it, do not run it. Script/timings are in scenes_data.py + timings.json.
import json, html
from scenes_data import S
t=json.load(open('timings.json')); starts,ends,total=t['starts'],t['ends'],t['total']
PILL={"red":"#EF4444","orange":"#F97316","green":"#22C55E"}
COL={"red":"#EF4444","orange":"#F97316","green":"#16A34A"}
scenes=[]; anim=[]
for i,(s,st,en) in enumerate(zip(S,starts,ends)):
    sent,kick,b1,b2,c2,emoji,label,sub,pill,pc,cap=s
    dur=en-st; tilt=[-3,2,-2,3][i%4]
    scenes.append(f'<section class="scene clip" id="sc{i+1}" data-start="{st:.2f}" data-duration="{dur:.2f}" data-track-index="0">'
      f'<div class="textside"><div class="serif kick" id="k{i+1}">{html.escape(kick)}</div>'
      f'<div class="big" id="b{i+1}a">{html.escape(b1)}</div>'
      f'<div class="big" id="b{i+1}b" style="color:{COL[c2]}">{html.escape(b2)}</div>'
      f'<div class="beats"><span class="beat" id="beat{i+1}a"></span><span class="beat" id="beat{i+1}b"></span><span class="beat" id="beat{i+1}c"></span><span class="beatbar" id="beatbar{i+1}"></span></div></div>'
      f'<div class="card" id="card{i+1}" style="transform:rotate({tilt}deg)"><div class="emoji">{emoji}</div>'
      f'<div class="cardlabel">{html.escape(label)}</div><div class="cardsub">{html.escape(sub)}</div>'
      f'<div class="pill" id="pill{i+1}" style="background:{PILL[pc]}">{html.escape(pill)}</div></div>'
      f'<div class="caption"><span>{cap}</span></div></section>')
    bt=[round(st+2.0+(dur-2.6)*f,2) for f in (0.05,0.38,0.7)]
    beats="\n".join(f'tl.fromTo("#beat{i+1}{ch}",{{scale:.3,opacity:.25}},{{scale:1.35,opacity:1,duration:.38,yoyo:true,repeat:1,ease:"back.out(2.2)"}},{x:.2f});' for ch,x in zip("abc",bt))
    anim.append(f'''
tl.fromTo("#sc{i+1}",{{opacity:0,filter:"blur(14px)",scale:1.03}},{{opacity:1,filter:"blur(0px)",scale:1,duration:.45,ease:"power2.out"}},{max(0,st-0.25):.2f});
slam("#k{i+1}",{st+0.05:.2f});slam("#b{i+1}a",{st+0.35:.2f});slam("#b{i+1}b",{st+0.8:.2f});
pop("#card{i+1}",{st+1.15:.2f});
tl.fromTo("#pill{i+1}",{{scale:2,opacity:0,rotate:-14}},{{scale:1,opacity:1,rotate:-4,duration:.38,ease:"power4.in"}},{st+1.7:.2f});
tl.to("#card{i+1}",{{y:-18,duration:1.15,yoyo:true,repeat:{max(3,int((dur-1.8)/1.15)+1)},ease:"sine.inOut"}},{st+1.8:.2f});
tl.to("#pill{i+1}",{{scale:1.09,duration:.55,yoyo:true,repeat:{max(3,int((dur-2.2)/.55)+1)},ease:"sine.inOut"}},{st+2.2:.2f});
tl.fromTo("#beatbar{i+1}",{{scaleX:0}},{{scaleX:1,duration:{max(1.0,dur-2.4):.2f},ease:"none"}},{st+2.0:.2f});
{beats}''')
    if i<len(S)-1:
        anim.append(f'tl.to("#sc{i+1}",{{opacity:0,filter:"blur(12px)",scale:.98,duration:.32,ease:"power2.in"}},{en-0.32:.2f});')

CSS="""
@font-face{font-family:Cond;src:url(fonts/NotoSansDisplay-CondensedBold.ttf)}
@font-face{font-family:SerifIt;src:url(fonts/NotoSerifDisplay-Italic.ttf)}
@font-face{font-family:Sans;src:url(fonts/NotoSans-Regular.ttf)}
@font-face{font-family:SansB;src:url(fonts/NotoSans-Bold.ttf)}
*{margin:0;padding:0;box-sizing:border-box}
html,body{width:1080px;height:1920px;overflow:hidden;background:#FFF6E9;font-family:Sans,sans-serif}
#root{position:relative;width:1080px;height:1920px;overflow:hidden;background:radial-gradient(800px 900px at 88% 4%,#FFE8C2 0%,#FFF6E9 55%),#FFF6E9;color:#1F1B16}
.clip{position:absolute;inset:0}
#progress{position:absolute;top:0;left:0;height:12px;width:1080px;background:#F97316;transform-origin:left;z-index:50}
#badge{position:absolute;top:56px;left:56px;z-index:50;font-family:SansB;font-size:36px;letter-spacing:2px}
#badge i{display:inline-block;width:22px;height:22px;border-radius:50%;background:#F97316;margin-right:14px}
#topic{position:absolute;top:132px;left:56px;z-index:50;font-family:SansB;font-size:30px;color:#B45309;background:#FDE68A;padding:12px 28px;border-radius:999px}
.decor{position:absolute;border:5px dashed #F5C97B;border-radius:50%;opacity:.65}
.scene{position:absolute;inset:0;opacity:0}
.textside{position:absolute;left:64px;top:250px;width:952px}
.kick{font-size:72px;color:#B45309;margin-bottom:10px}
.big{font-family:Cond;text-transform:uppercase;line-height:.96;letter-spacing:-1px;font-size:136px;white-space:nowrap}
.serif{font-family:SerifIt;font-style:italic}
.card{position:absolute;left:130px;top:790px;width:820px;background:#fff;border-radius:44px;box-shadow:0 34px 70px rgba(120,72,20,.20);padding:38px 40px 42px;text-align:center}
.emoji{font-size:148px;line-height:1.1}
.cardlabel{font-family:SansB;font-size:47px;margin-top:16px;letter-spacing:1px;white-space:nowrap}
.cardsub{font-size:37px;color:#6B5B45;margin-top:10px}
.pill{display:inline-block;border-radius:999px;padding:15px 38px;font-family:SansB;color:#fff;font-size:40px;margin-top:26px}
.beats{display:flex;align-items:center;gap:22px;margin-top:36px}
.beat{width:34px;height:34px;border-radius:50%;background:#F97316;opacity:.25;display:inline-block}
.beatbar{height:14px;width:520px;border-radius:999px;background:linear-gradient(90deg,#F97316,#FACC15);transform-origin:left;display:inline-block}
.caption{position:absolute;top:1300px;left:0;right:0;text-align:center;z-index:40;padding:0 48px}
.caption span{display:inline-block;background:#1F1B16;color:#FFF6E9;font-family:SansB;font-size:45px;line-height:1.25;padding:20px 40px;border-radius:28px;max-width:920px}
.caption b{color:#FACC15}
"""
doc=f'''<!doctype html>
<html lang="en" data-resolution="portrait"><head><meta charset="UTF-8"/>
<meta name="viewport" content="width=1080, height=1920"/>
<script src="https://cdn.jsdelivr.net/npm/gsap@3.15.0/dist/gsap.min.js"></script>
<style>{CSS}</style></head><body>
<div id="root" data-composition-id="main" data-start="0" data-duration="{total}" data-width="1080" data-height="1920">
<div id="progress"></div><div id="badge"><i></i>AIVI DARKNET</div><div id="topic">IPHONE PRIVACY</div>
<div class="decor" id="decor1" style="width:560px;height:560px;right:-300px;top:180px"></div>
<div class="decor" id="decor2" style="width:440px;height:440px;left:-240px;bottom:120px"></div>
{''.join(scenes)}
</div>
<script>
window.__timelines=window.__timelines||{{}};
const tl=gsap.timeline({{paused:true}});
tl.fromTo("#progress",{{scaleX:0}},{{scaleX:1,duration:{total},ease:"none"}},0);
tl.to("#decor1",{{rotate:360,duration:60,repeat:10,ease:"none"}},0);
tl.to("#decor2",{{rotate:-360,duration:45,repeat:12,ease:"none"}},0);
function slam(s,t){{tl.fromTo(s,{{y:80,opacity:0,scale:.72}},{{y:0,opacity:1,scale:1,duration:.55,ease:"back.out(1.9)"}},t);}}
function pop(s,t){{tl.fromTo(s,{{scale:.55,opacity:0}},{{scale:1,opacity:1,duration:.5,ease:"back.out(2.0)"}},t);}}
{''.join(anim)}
window.__timelines["main"]=tl;tl.seek(0);
</script></body></html>'''
open('index.html','w').write(doc)
print(len(S),"scenes total",total)
