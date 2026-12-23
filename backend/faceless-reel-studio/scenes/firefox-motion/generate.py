# -*- coding: utf-8 -*-
import json, re, html
from scenes_data import S

words = json.load(open('words.json'))
total_dur = 233.35

def wc(t): return len(re.findall(r"[\w']+", t))
counts = [wc(s[0]) for s in S]
total_script_words = sum(counts)
# map cumulative script words -> whisper word index -> start time
starts = []
cum = 0
for c in counts:
    idx = min(len(words)-1, round(cum / total_script_words * len(words)))
    starts.append(words[idx]['start'])
    cum += c
starts[0] = 0.0
# enforce monotonic, min gap
for i in range(1, len(starts)):
    if starts[i] <= starts[i-1] + 1.2:
        starts[i] = starts[i-1] + 1.2
ends = starts[1:] + [total_dur]
print("sentences", len(S), "script words", total_script_words, "whisper words", len(words))
for i,(s,st,en) in enumerate(zip(S,starts,ends)):
    print(i+1, round(st,1), round(en,1), s[0][:50])

PILL = {"red":"#EF4444","orange":"#F97316","green":"#22C55E"}
COL = {"red":"#EF4444","orange":"#F97316","green":"#16A34A"}

scenes_html = []
anim_js = []
for i, (s, st, en) in enumerate(zip(S, starts, ends)):
    sent,kick,b1,b2,c2,emoji,label,sub,pill,pc,cap = s
    dur = en - st
    tilt = [-3,2,-2,3][i % 4]
    scenes_html.append(f'''
<section class="scene clip" id="sc{i+1}" data-start="{st:.2f}" data-duration="{dur:.2f}" data-track-index="0">
  <div class="textside">
    <div class="serif kick" id="k{i+1}">{html.escape(kick)}</div>
    <div class="big" id="b{i+1}a">{html.escape(b1)}</div>
    <div class="big" id="b{i+1}b" style="color:{COL[c2]}">{html.escape(b2)}</div>
  </div>
  <div class="card" id="card{i+1}" style="transform:rotate({tilt}deg)">
    <div class="emoji">{emoji}</div>
    <div class="cardlabel">{html.escape(label)}</div>
    <div class="cardsub">{html.escape(sub)}</div>
    <div class="pill" id="pill{i+1}" style="background:{PILL[pc]}">{html.escape(pill)}</div>
  </div>
  <div class="caption"><span>{cap}</span></div>
</section>''')
    t = st
    anim_js.append(f'''
tl.fromTo("#sc{i+1}",{{opacity:0,filter:"blur(14px)",scale:1.03}},{{opacity:1,filter:"blur(0px)",scale:1,duration:.45,ease:"power2.out"}},{max(0,t-0.25):.2f});
slam("#k{i+1}",{t+0.05:.2f}); slam("#b{i+1}a",{t+0.35:.2f}); slam("#b{i+1}b",{t+0.8:.2f});
pop("#card{i+1}",{t+1.15:.2f});
tl.fromTo("#pill{i+1}",{{scale:2,opacity:0,rotate:-14}},{{scale:1,opacity:1,rotate:-4,duration:.38,ease:"power4.in"}},{t+1.7:.2f});
tl.to("#card{i+1}",{{y:-16,duration:1.4,yoyo:true,repeat:3,ease:"sine.inOut"}},{t+1.8:.2f});''')
    if i < len(S)-1:
        anim_js.append(f'tl.to("#sc{i+1}",{{opacity:0,filter:"blur(12px)",scale:.98,duration:.32,ease:"power2.in"}},{ends[i]-0.32:.2f});')

doc = f'''<!doctype html>
<html lang="en" data-resolution="landscape">
<head>
<meta charset="UTF-8" />
<meta name="viewport" content="width=1920, height=1080" />
<script src="https://cdn.jsdelivr.net/npm/gsap@3.15.0/dist/gsap.min.js"></script>
<style>
@font-face{{font-family:Cond;src:url(fonts/NotoSansDisplay-CondensedBold.ttf)}}
@font-face{{font-family:SerifIt;src:url(fonts/NotoSerifDisplay-Italic.ttf)}}
@font-face{{font-family:Sans;src:url(fonts/NotoSans-Regular.ttf)}}
@font-face{{font-family:SansB;src:url(fonts/NotoSans-Bold.ttf)}}
*{{margin:0;padding:0;box-sizing:border-box}}
html,body{{width:1920px;height:1080px;overflow:hidden;background:#FFF6E9;font-family:Sans,sans-serif}}
#root{{position:relative;width:1920px;height:1080px;overflow:hidden;background:radial-gradient(1100px 700px at 88% 6%,#FFE8C2 0%,#FFF6E9 55%),#FFF6E9;color:#1F1B16}}
.clip{{position:absolute;inset:0}}
#progress{{position:absolute;top:0;left:0;height:12px;width:1920px;background:#F97316;transform-origin:left;z-index:50}}
#badge{{position:absolute;top:48px;left:64px;z-index:50;font-family:SansB;font-size:36px;letter-spacing:2px}}
#badge i{{display:inline-block;width:22px;height:22px;border-radius:50%;background:#F97316;margin-right:14px}}
#topic{{position:absolute;top:44px;right:64px;z-index:50;font-family:SansB;font-size:30px;color:#B45309;background:#FDE68A;padding:12px 28px;border-radius:999px}}
.decor{{position:absolute;border:5px dashed #F5C97B;border-radius:50%;opacity:.65}}
.scene{{position:absolute;inset:0;opacity:0}}
.textside{{position:absolute;left:100px;top:215px;width:1020px}}
.kick{{font-size:74px;color:#B45309;margin-bottom:14px}}
.big{{font-family:Cond;text-transform:uppercase;line-height:.96;letter-spacing:-1px;font-size:138px}}
.serif{{font-family:SerifIt;font-style:italic}}
.card{{position:absolute;right:110px;top:205px;width:560px;background:#fff;border-radius:40px;box-shadow:0 34px 70px rgba(120,72,20,.20);padding:48px 40px;text-align:center}}
.emoji{{font-size:170px;line-height:1.1}}
.cardlabel{{font-family:SansB;font-size:46px;margin-top:22px;letter-spacing:1px}}
.cardsub{{font-size:36px;color:#6B5B45;margin-top:12px}}
.pill{{display:inline-block;border-radius:999px;padding:16px 38px;font-family:SansB;color:#fff;font-size:40px;margin-top:34px}}
.caption{{position:absolute;top:800px;left:0;right:0;text-align:center;z-index:40}}
.caption span{{display:inline-block;background:#1F1B16;color:#FFF6E9;font-family:SansB;font-size:46px;line-height:1.25;padding:20px 42px;border-radius:28px}}
.caption b{{color:#FACC15}}
</style>
</head>
<body>
<div id="root" data-composition-id="main" data-start="0" data-duration="{total_dur}" data-width="1920" data-height="1080">
<div id="progress"></div>
<div id="badge"><i></i>AIVI DARKNET</div>
<div id="topic">BANK SUPPORT SCAM</div>
<div class="decor" style="width:560px;height:560px;right:-240px;top:120px"></div>
<div class="decor" style="width:400px;height:400px;left:-190px;bottom:60px"></div>
{''.join(scenes_html)}
</div>
<script>
window.__timelines = window.__timelines || {{}};
const tl = gsap.timeline({{paused:true}});
tl.fromTo("#progress",{{scaleX:0}},{{scaleX:1,duration:{total_dur},ease:"none"}},0);
function slam(sel,t){{tl.fromTo(sel,{{y:80,opacity:0,scale:.72}},{{y:0,opacity:1,scale:1,duration:.55,ease:"back.out(1.9)"}},t);}}
function pop(sel,t){{tl.fromTo(sel,{{scale:.55,opacity:0}},{{scale:1,opacity:1,duration:.5,ease:"back.out(2.0)"}},t);}}
{''.join(anim_js)}
window.__timelines["main"]=tl;
tl.seek(0);
</script>
</body>
</html>'''
open('index.html','w').write(doc)
json.dump({"starts":starts,"ends":ends,"total":total_dur}, open('timings.json','w'))

# scene list md
lines = ["# Firefox Bank Support Extension Scam — Motion Graphics Scene List (Long, 16:9)",
"", "Style: premium motion graphics FINAL (cream background, kinetic typography voice sync, floating cards, SFX).",
"Har sentence ka alag scene, koi skip nahi.", ""]
for i,(s,st,en) in enumerate(zip(S,starts,ends)):
    sent,kick,b1,b2,c2,emoji,label,sub,pill,pc,cap = s
    lines += [f"## Scene {i+1} ({st:.1f}s–{en:.1f}s)", "",
      f"Sentence: {sent}", "",
      f"Visual Idea: Cream background par pehle italic serif mein “{kick}” slide-in, phir “{b1.upper()}” bold condensed slam, uske baad “{b2.upper()}” {c2} rang mein bada slam — voice ke key words ke saath sync. Right side floating white card pop-in: {emoji} icon, “{label}” label, “{sub}” sub-text, halka tilt aur bob animation. Phir “{pill}” pill stamp ki tarah slam (pop SFX), scene change par blur transition + whoosh. Caption pill upar safe zone mein key word yellow highlight ke saath.", "",
      f"Copy-Paste AI Prompt: Premium motion graphics explainer frame, warm cream background, huge bold condensed typography \"{b1.upper()} {b2.upper()}\" with italic serif accent \"{kick}\", floating white rounded card with soft shadow showing {emoji} icon and label \"{label}\", orange and yellow accents, {pill} stamp badge, smooth pop-in and slam animation synced to voiceover, soft studio lighting, clean editorial style, 16:9 landscape ratio.", ""]
open('scene-list.md','w').write("\n".join(lines))
print("index.html + scene-list.md written")
