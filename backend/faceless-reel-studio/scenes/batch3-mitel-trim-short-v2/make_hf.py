# -*- coding: utf-8 -*-
"""Convert index.html (renderAt) into a HyperFrames composition."""
import json, re, shutil
import build as B

t = json.load(open('timings.json')); starts, total = t['starts'], t['total']
shutil.copy('index.html', 'index-renderat.html')
html = open('index.html').read()
css = B.CSS
css += """
#root{position:relative;width:1080px;height:1920px;overflow:hidden}
.scene{top:0;left:0;right:0;height:1920px;display:block;padding:0}
.visual{position:absolute;left:56px;right:56px;top:460px;height:825px;display:flex;flex-direction:column;justify-content:center}
.visual>*{width:100%}
"""
# scene inners: split SCENES on scene opening tags, strip final closing div
chunks = re.split(r'<div class="scene" id="sc\d+">', B.SCENES)[1:]
inners = []
for c in chunks:
    c = c.rstrip()
    assert c.endswith('</div>')
    inners.append(c[:-6].rstrip())
assert len(inners) == 20, len(inners)

parts = [f'''<!doctype html><html lang="hi"><head><meta charset="UTF-8"/>
<meta name="viewport" content="width=1080, height=1920"/>
<script src="https://cdn.jsdelivr.net/npm/gsap@3.15.0/dist/gsap.min.js"></script>
<style>{css}</style></head><body>
<div id="root" data-composition-id="main" data-start="0" data-duration="{total}" data-width="1080" data-height="1920">
<div id="bg"></div><div id="grid"></div><div id="progress"></div>
<div id="badge"><i></i>AIVI DARKNET</div><div id="topic">OFFICE PHONE HACK • MITEL</div>
''']
for i in range(20):
    dur = round((starts[i+1] if i+1 < 20 else total) - starts[i], 3)
    plain = re.sub(r'<[^>]+>', '', B.TITLES[i])
    tfs = 88 if len(plain) > 32 else 98 if len(plain) > 27 else 108
    parts.append(f'''<section class="scene clip" id="sc{i}" data-start="{starts[i]}" data-duration="{dur}" data-track-index="0">
<div id="title" class="ttl" style="font-size:{tfs}px">{B.TITLES[i]}</div>
<div class="visual">{inners[i]}</div>
<div id="caption" class="cap"><span>{B.CAPS[i]}</span></div>
</section>''')
parts.append(f'''</div>
<script>
const STARTS={json.dumps(starts)}, TOTAL={total};
window.__timelines=window.__timelines||{{}};
const tl=gsap.timeline({{paused:true}});
tl.fromTo("#progress",{{scaleX:0}},{{scaleX:1,duration:TOTAL,ease:"none"}},0);
document.querySelectorAll('.scene').forEach((sc,i)=>{{
  const st=STARTS[i], dur=(i+1<STARTS.length?STARTS[i+1]:TOTAL)-st;
  tl.fromTo(sc.querySelector('.ttl'),{{scale:.86,opacity:0}},{{scale:1,opacity:1,duration:.4,ease:"power3.out"}},st);
  tl.fromTo(sc.querySelector('.cap span'),{{opacity:0,y:26}},{{opacity:1,y:0,duration:.35,ease:"power2.out"}},st+.08);
  tl.fromTo(sc.querySelector('.visual'),{{scale:1}},{{scale:1.03,duration:dur,ease:"none"}},st);
  sc.querySelectorAll('.r').forEach(el=>{{
    const d=parseFloat(el.dataset.d||0);
    tl.fromTo(el,{{opacity:0,y:56,scale:.92}},
      {{opacity:1,y:0,scale:1,duration:Math.min(.85,.2*dur+.25),ease:"power3.out"}},st+d*dur*.92);
  }});
  sc.querySelectorAll('.type').forEach(el=>{{
    const d=parseFloat(el.dataset.d||0), full=el.dataset.text, o={{n:0}};
    tl.to(o,{{n:full.length,duration:Math.max(.5,dur*.18),ease:"none",
      onUpdate:()=>{{const n=Math.floor(o.n);el.textContent=full.slice(0,n)+(n<full.length&&n>0?'▌':'');}}}},st+d*dur*.92);
  }});
}});
window.__timelines["main"]=tl; tl.seek(0);
</script></body></html>''')
open('index.html','w').write("\n".join(parts))
# hyperframes.json + package.json copy from batch2 pattern
open('hyperframes.json','w').write(json.dumps({
  "$schema":"https://hyperframes.heygen.com/schema/hyperframes.json",
  "registry":"https://raw.githubusercontent.com/heygen-com/hyperframes/main/registry",
  "paths":{"blocks":"compositions","components":"compositions/components","assets":"assets"},
  "media":{"autoProxy":True}}, indent=1))
open('package.json','w').write(json.dumps({"name":"batch3-mitel-trim-short-v2","private":True,"type":"module",
  "scripts":{"render":"npx --yes hyperframes@0.10.56 render"}}, indent=1))
print('hf index built, total', total)
