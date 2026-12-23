# -*- coding: utf-8 -*-
"""Convert index.html into a HyperFrames composition (GSAP timeline, per-scene clip)."""
import json, re, shutil
import build as B

scenes = B.load_scenes()
t = json.load(open('timings.json')); starts, total = t['starts'], t['total']
shutil.copy('index.html', 'index-renderat.html')
html = open('index.html').read()
css = re.search(r'<style>(.*?)</style>', html, re.S).group(1)
css += """
#root{position:relative;width:1920px;height:1080px;overflow:hidden}
.scene{top:0;left:0;right:0;height:1080px;display:block}
.visual{position:absolute;left:70px;right:70px;top:218px;height:600px;display:flex;flex-direction:column;justify-content:center}
.visual>*{width:100%}
#title{position:absolute}
"""
parts = [f'''<!doctype html><html lang="hi"><head><meta charset="UTF-8"/>
<meta name="viewport" content="width=1920, height=1080"/>
<script src="https://cdn.jsdelivr.net/npm/gsap@3.15.0/dist/gsap.min.js"></script>
<style>{css}</style></head><body>
<div id="root" data-composition-id="main" data-start="0" data-duration="{total}" data-width="1920" data-height="1080">
<div id="bg"></div><div id="grid"></div><div id="progress"></div>
<div id="badge"><i></i>AIVI DARKNET</div><div id="topic">FAKE MCP SERVER • CRYPTO CHORI</div>
''']
for i, s in enumerate(scenes):
    dur = round((starts[i+1] if i+1 < len(starts) else total) - starts[i], 3)
    title = f"{s['b1']} <span class='{s['color']}'>{s['b2']}</span>"
    plain = re.sub(r'<[^>]+>', '', title)
    fs = 64 if len(plain) > 34 else 78 if len(plain) > 27 else 96
    parts.append(f'''<section class="scene clip" id="sc{i}" data-start="{starts[i]}" data-duration="{dur}" data-track-index="0">
<div id="title" class="ttl" style="font-size:{fs}px">{title}</div>
<div class="visual">{B.V[i]}</div>
<div id="caption" class="cap"><span>{s['cap']}</span></div>
</section>''')
parts.append(f'''</div>
<script>
const STARTS={json.dumps(starts)}, TOTAL={total};
window.__timelines=window.__timelines||{{}};
const tl=gsap.timeline({{paused:true}});
tl.fromTo("#progress",{{scaleX:0}},{{scaleX:1,duration:TOTAL,ease:"none"}},0);
document.querySelectorAll('.scene').forEach((sc,i)=>{{
  const st=STARTS[i], dur=(i+1<STARTS.length?STARTS[i+1]:TOTAL)-st;
  const ttl=sc.querySelector('.ttl'), cap=sc.querySelector('.cap span');
  tl.fromTo(ttl,{{scale:.86,opacity:0}},{{scale:1,opacity:1,duration:.38,ease:"power3.out"}},st);
  tl.fromTo(cap,{{opacity:0,y:26}},{{opacity:1,y:0,duration:.35,ease:"power2.out"}},st+.08);
  tl.fromTo(sc.querySelector('.visual'),{{scale:1}},{{scale:1.035,duration:dur,ease:"none"}},st);
  sc.querySelectorAll('.r').forEach(el=>{{
    const d=parseFloat(el.dataset.d||0);
    tl.fromTo(el,{{opacity:0,y:56,scale:.92}},
      {{opacity:1,y:0,scale:1,duration:Math.min(.85,.2*dur+.25),ease:"power3.out"}},st+d*dur*.92);
  }});
  sc.querySelectorAll('.meterfill,.sgbar').forEach(el=>{{
    tl.fromTo(el,{{width:"0%"}},{{width:el.dataset.w+"%",duration:dur*.5,ease:"power2.out"}},st+dur*.12);
  }});
  sc.querySelectorAll('[data-count]').forEach(el=>{{
    const o={{v:0}}, to=parseFloat(el.dataset.count);
    tl.to(o,{{v:to,duration:dur*.55,ease:"power2.out",
      onUpdate:()=>el.textContent='$'+Math.round(o.v).toLocaleString('en-US')}},st+dur*.1);
  }});
}});
window.__timelines["main"]=tl; tl.seek(0);
</script></body></html>''')
open('index.html','w').write("\n".join(parts))
print('hf index built', len(scenes), 'scenes, total', total)
