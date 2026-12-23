# -*- coding: utf-8 -*-
# Vertical 1080x1920 adapt of firefox-motion/generate_v4.py
import json, html
from scenes_data import S, V

_t = json.load(open('timings.json')); starts = _t['starts']; ends = _t['ends']
total_dur = _t['total']
print("sentences", len(S), "total", total_dur)
PILL = {"red": "#EF4444", "orange": "#F97316", "green": "#22C55E"}
COL = {"red": "#EF4444", "orange": "#F97316", "green": "#16A34A"}

def big_size(txt):
    # frame check 20 Dec: 14-char lines at 152px overflow hue; width-safe formula
    n = len(txt)
    return max(96, min(205, int(1750 / n)))

scenes_html = []
anim_js = []
for i, (s, st, en) in enumerate(zip(S, starts, ends)):
    sent, kick, b1, b2, c2, emoji, label, sub, pill, pc, cap = s
    dur = en - st
    tilt = [-3, 2, -2, 3][i % 4]
    scenes_html.append(f'''
<section class="scene clip" id="sc{i+1}" data-start="{st:.2f}" data-duration="{dur:.2f}" data-track-index="0">
  <div class="textside">
    <div class="serif kick" id="k{i+1}">{html.escape(kick)}</div>
    <div class="big" id="b{i+1}a" style="font-size:{big_size(b1)}px">{html.escape(b1)}</div>
    <div class="big" id="b{i+1}b" style="font-size:{big_size(b2)}px;color:{COL[c2]}">{html.escape(b2)}</div>
    <div class="beats"><span class="beat" id="beat{i+1}a"></span><span class="beat" id="beat{i+1}b"></span><span class="beat" id="beat{i+1}c"></span><span class="beatbar" id="beatbar{i+1}"></span></div>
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
    beat_times = [round(t + 2.0 + (dur - 2.6) * f, 2) for f in (0.05, 0.38, 0.7)] if dur > 4 else [round(t + 2.0, 2)]
    beat_js = "\n".join([f'tl.fromTo("#beat{i+1}{ch}",{{scale:.3,opacity:.25}},{{scale:1.35,opacity:1,duration:.38,yoyo:true,repeat:1,ease:"back.out(2.2)"}},{bt:.2f});' for ch, bt in zip("abc", beat_times)])
    anim_js.append(f'''
tl.fromTo("#sc{i+1}",{{opacity:0,filter:"blur(14px)",scale:1.03}},{{opacity:1,filter:"blur(0px)",scale:1,duration:.45,ease:"power2.out"}},{max(0,t-0.25):.2f});
slam("#k{i+1}",{t+0.05:.2f}); slam("#b{i+1}a",{t+0.35:.2f}); slam("#b{i+1}b",{t+0.8:.2f});
pop("#card{i+1}",{t+1.15:.2f});
tl.fromTo("#pill{i+1}",{{scale:2,opacity:0,rotate:-14}},{{scale:1,opacity:1,rotate:-4,duration:.38,ease:"power4.in"}},{t+1.7:.2f});
tl.to("#card{i+1}",{{y:-18,duration:1.15,yoyo:true,repeat:{max(3,int((dur-1.8)/1.15)+1)},ease:"sine.inOut"}},{t+1.8:.2f});
tl.to("#pill{i+1}",{{scale:1.09,duration:.55,yoyo:true,repeat:{max(3,int((dur-2.2)/.55)+1)},ease:"sine.inOut"}},{t+2.2:.2f});
tl.fromTo("#beatbar{i+1}",{{scaleX:0}},{{scaleX:1,duration:{max(1.0,dur-2.4):.2f},ease:"none"}},{t+2.0:.2f});
{beat_js}''')
    if i < len(S) - 1:
        anim_js.append(f'tl.to("#sc{i+1}",{{opacity:0,filter:"blur(12px)",scale:.98,duration:.32,ease:"power2.in"}},{ends[i]-0.32:.2f});')

doc = f'''<!doctype html>
<html lang="en" data-resolution="portrait">
<head>
<meta charset="UTF-8" />
<meta name="viewport" content="width=1080, height=1920" />
<script src="https://cdn.jsdelivr.net/npm/gsap@3.15.0/dist/gsap.min.js"></script>
<style>
@font-face{{font-family:Cond;src:url(fonts/NotoSansDisplay-CondensedBold.ttf)}}
@font-face{{font-family:SerifIt;src:url(fonts/NotoSerifDisplay-Italic.ttf)}}
@font-face{{font-family:Sans;src:url(fonts/NotoSans-Regular.ttf)}}
@font-face{{font-family:SansB;src:url(fonts/NotoSans-Bold.ttf)}}
*{{margin:0;padding:0;box-sizing:border-box}}
html,body{{width:1080px;height:1920px;overflow:hidden;background:#FFF6E9;font-family:Sans,sans-serif}}
#root{{position:relative;width:1080px;height:1920px;overflow:hidden;background:radial-gradient(900px 900px at 88% 4%,#FFE8C2 0%,#FFF6E9 55%),#FFF6E9;color:#1F1B16}}
.clip{{position:absolute;inset:0}}
#progress{{position:absolute;top:0;left:0;height:12px;width:1080px;background:#F97316;transform-origin:left;z-index:50}}
#badge{{position:absolute;top:52px;left:60px;z-index:50;font-family:SansB;font-size:38px;letter-spacing:2px}}
#badge i{{display:inline-block;width:24px;height:24px;border-radius:50%;background:#F97316;margin-right:14px}}
#topic{{position:absolute;top:128px;left:60px;z-index:50;font-family:SansB;font-size:30px;color:#B45309;background:#FDE68A;padding:12px 28px;border-radius:999px}}
.decor{{position:absolute;border:5px dashed #F5C97B;border-radius:50%;opacity:.65}}
.scene{{position:absolute;inset:0;opacity:0}}
.textside{{position:absolute;left:60px;right:60px;top:225px;text-align:center}}
.kick{{font-size:66px;color:#B45309;margin-bottom:16px}}
.big{{font-family:Cond;text-transform:uppercase;line-height:.98;letter-spacing:-1px;white-space:nowrap}}
.serif{{font-family:SerifIt;font-style:italic}}
.card{{position:absolute;left:150px;top:790px;width:780px;background:#fff;border-radius:44px;box-shadow:0 34px 70px rgba(120,72,20,.20);padding:42px 44px 48px;text-align:center}}
.emoji{{font-size:150px;line-height:1.15}}
.cardlabel{{font-family:SansB;font-size:46px;margin-top:18px;letter-spacing:1px}}
.cardsub{{font-size:37px;color:#6B5B45;margin-top:12px;line-height:1.3}}
.pill{{display:inline-block;border-radius:999px;padding:16px 40px;font-family:SansB;color:#fff;font-size:40px;margin-top:30px}}
.beats{{display:flex;align-items:center;justify-content:center;gap:22px;margin-top:40px}}
.beat{{width:34px;height:34px;border-radius:50%;background:#F97316;opacity:.25;display:inline-block}}
.beatbar{{height:14px;width:400px;border-radius:999px;background:linear-gradient(90deg,#F97316,#FACC15);transform-origin:left;display:inline-block}}
.caption{{position:absolute;top:1310px;left:40px;right:140px;text-align:center;z-index:40}}
.caption span{{display:inline-block;background:#1F1B16;color:#FFF6E9;font-family:SansB;font-size:47px;line-height:1.25;padding:20px 40px;border-radius:28px}}
.caption b{{color:#FACC15}}
</style>
</head>
<body>
<div id="root" data-composition-id="main" data-start="0" data-duration="{total_dur}" data-width="1080" data-height="1920">
<div id="progress"></div>
<div id="badge"><i></i>AIVI DARKNET</div>
<div id="topic">SERVICENOW AI • CVE-2026-138442</div>
<div class="decor" id="decor1" style="width:560px;height:560px;right:-280px;top:240px"></div>
<div class="decor" id="decor2" style="width:460px;height:460px;left:-240px;bottom:180px"></div>
{''.join(scenes_html)}
</div>
<script>
window.__timelines = window.__timelines || {{}};
const tl = gsap.timeline({{paused:true}});
tl.fromTo("#progress",{{scaleX:0}},{{scaleX:1,duration:{total_dur},ease:"none"}},0);
tl.to("#decor1",{{rotate:360,duration:60,repeat:10,ease:"none"}},0);
tl.to("#decor2",{{rotate:-360,duration:45,repeat:12,ease:"none"}},0);
function slam(sel,t){{tl.fromTo(sel,{{y:80,opacity:0,scale:.72}},{{y:0,opacity:1,scale:1,duration:.55,ease:"back.out(1.9)"}},t);}}
function pop(sel,t){{tl.fromTo(sel,{{scale:.55,opacity:0}},{{scale:1,opacity:1,duration:.5,ease:"back.out(2.0)"}},t);}}
{''.join(anim_js)}
window.__timelines["main"]=tl;
tl.seek(0);
</script>
</body>
</html>'''
open('index.html', 'w').write(doc)

# Script MD (sentence-by-sentence, koi skip nahi)
lines = ["# ServiceNow AI Platform CVE-2026-138442 — Short Script (Batch 5, 20 Dec 2026)",
"", "Channel: AIVI-DARKNET-ETHICAL (@AIVI-DARKNET-ETHICAL) | Format: 1080x1920 vertical Short, ~2 minute",
"Style: premium motion graphics FINAL (cream background, kinetic typography voice sync, floating cards, whoosh/click/pop SFX, captions upar safe zone ~68% height).",
"Voice: Voice 1 FINAL (TTS avocado_v2:vdc_31875_hi_in_0c994afa, language hi, speed 95, Devanagari Hinglish).",
"Source: https://thehackernews.com/2026/12/critical-servicenow-ai-platform-bug.html",
"Sach ki seema: ServiceNow ne limited exploitation detect ki, affected customers ko seedha notify kiya.",
"Kitni organizations affected hain, ye disclose nahi hua — script mein koi number invent nahi kiya gaya.",
"Ethical teaching only, exploit steps nahi. Har sentence ka alag scene, koi skip nahi.", ""]
for i, (s, st, en) in enumerate(zip(S, starts, ends)):
    sent, kick, b1, b2, c2, emoji, label, sub, pill, pc, cap = s
    lines += [f"## Scene {i+1} ({st:.1f}s–{en:.1f}s)", "",
      f"Sentence: {sent}", "",
      f"Visual Idea: {V[i]} Saath mein floating white card pop-in ({emoji} icon, \"{label}\" label, \"{sub}\" sub-text, halka tilt + bob), \"{pill}\" pill stamp ki tarah slam (pop SFX), scene change par blur transition + whoosh. Kinetic text: italic serif kicker \"{kick}\", phir \"{b1.upper()}\" bold condensed slam, \"{b2.upper()}\" {c2} rang mein. Caption pill upar safe zone (~68% height) mein key word yellow highlight ke saath.", "",
      f"Copy-Paste AI Prompt: Premium motion graphics vertical explainer frame, warm cream background, huge bold condensed typography \"{b1.upper()} {b2.upper()}\" with italic serif accent \"{kick}\", floating white rounded card with soft shadow showing {emoji} icon and label \"{label}\", orange and yellow accents, \"{pill}\" stamp badge, smooth pop-in and slam animation synced to voiceover, soft studio lighting, clean editorial style, 9:16 vertical ratio.", ""]
open('script.md', 'w').write("\n".join(lines))
print("index.html + script.md written")
