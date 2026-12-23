# -*- coding: utf-8 -*-
"""Redis GitHub Token Short DEMO (first 9 scenes) — Password Leak reference animation level.
Boss order 22 Dec: demo before making the new Short. Never a footer."""
import os, subprocess, json, concurrent.futures, random
HERE=os.path.dirname(os.path.abspath(__file__)); os.chdir(HERE)
VOICE='avocado_v2:vdc_31875_hi_in_0c994afa'
S=[
 ("एक स्टोलन गिटहब टोकन!","Ek <b>stolen GitHub token</b>!",1),
 ("रेडिस की चाबी खतरे में!","Redis ki <b>chaabi khatre</b> mein!",2),
 ("हमलावर ने दो रेडिस इंजीनियरों के गिटहब अकाउंट इस्तेमाल किए।","Do engineer ke <b>GitHub account</b> istemal hue.",3),
 ("दरवाजा तोड़ा नहीं, असली चाबी जैसी पहचान ली गई।","Darwaza toda nahi, <b>asli pehchan</b> li gayi.",4),
 ("नौ रेडिस रिपोज़िटरी में सीक्रेट निकालने वाले वर्कफ़्लो पुश हुए।","9 repo mein <b>secret workflow</b> push hue.",5),
 ("करीब पंद्रह मिनट में सत्ताईस कमिट हुए।","15 minute mein <b>27 commit</b> hue.",6),
 ("वर्कफ़्लो वो ऑटोमेटेड स्टेप्स हैं जो कोड के साथ चलते हैं।","Workflow matlab <b>automatic steps</b>.",7),
 ("दो वर्कफ़्लो साइनिंग की वाले हिस्से तक पहुंचे।","Workflow <b>signing key</b> tak pahuncha.",8),
 ("साइनिंग की मतलब ऑफिशियल मुहर।","Signing key matlab <b>official muhar</b>.",9),
]
def make_voice():
    os.makedirs('audio',exist_ok=True)
    def one(i):
        out=f'audio/s{i+1:02d}.mp3'
        if os.path.exists(out) and os.path.getsize(out)>3000: return i,'cached'
        r=subprocess.run(['/opt/hatch/bin/tts','speak','--voice',VOICE,'--language','hi','--speed','95','--output',os.path.abspath(out),'--text-stdin'],input=S[i][0].encode(),capture_output=True,timeout=180)
        return i,'ok' if r.returncode==0 else 'FAIL '+r.stderr.decode()[-200:]
    with concurrent.futures.ThreadPoolExecutor(max_workers=6) as ex:
        for i,st in ex.map(one,range(len(S))): print('voice',i+1,st,flush=True)
    durs=[]
    for i in range(len(S)):
        r=subprocess.run(['ffprobe','-v','error','-show_entries','format=duration','-of','csv=p=0',f'audio/s{i+1:02d}.mp3'],capture_output=True,text=True)
        durs.append(float(r.stdout.strip()))
    json.dump(durs,open('audio/durs.json','w')); print('total voice',round(sum(durs),1)); return durs

CSS=open('../red-blue-hacker-demo/build.py').read().split('CSS="""')[1].split('"""')[0]
CSS=CSS.replace('.caption{position:absolute;top:1245px','.caption{position:absolute;top:1265px')
CSS+="""
.keybig{position:absolute;left:140px;right:140px;top:460px;text-align:center;font-size:320px;filter:drop-shadow(0 0 55px rgba(255,42,60,.95));z-index:15}
.ring{position:absolute;left:290px;top:420px;width:500px;height:500px;border:8px solid rgba(255,42,60,.85);border-radius:50%;box-shadow:0 0 60px rgba(255,42,60,.7),inset 0 0 60px rgba(255,42,60,.35);z-index:10}
.repogrid{position:absolute;left:120px;top:520px;width:840px;display:grid;grid-template-columns:repeat(3,1fr);gap:26px;z-index:15}
.repo{height:185px;border-radius:24px;background:rgba(10,0,16,.9);border:4px solid rgba(61,242,255,.75);box-shadow:0 0 34px rgba(0,180,255,.45);text-align:center;padding-top:26px}
.repo .ic{font-size:64px}.repo .lb{font-family:SansB;font-size:30px;color:#c9f4ff;margin-top:8px}
.timerbig{position:absolute;left:0;right:0;top:440px;text-align:center;font-family:Cond;font-size:260px;line-height:1;color:#fff;text-shadow:0 0 40px rgba(255,42,60,.9)}
.countbig{position:absolute;left:0;right:0;top:850px;text-align:center;font-family:Cond;font-size:170px;line-height:1;color:#ffe93c;text-shadow:0 0 36px rgba(255,220,0,.85)}
.door{position:absolute;left:340px;top:450px;width:400px;height:700px;border:8px solid #1d4e79;border-radius:20px;background:linear-gradient(180deg,#0a2c4a,#02070f);box-shadow:0 0 60px rgba(0,180,255,.55);z-index:10;transform-origin:left center}
.knob{position:absolute;right:44px;top:330px;width:44px;height:44px;border-radius:50%;background:#ffe93c;box-shadow:0 0 26px #ffe93c}
.stepcard{position:absolute;width:250px;height:250px;border-radius:28px;background:rgba(3,20,38,.9);border:4px solid rgba(61,242,255,.8);box-shadow:0 0 38px rgba(0,180,255,.5);text-align:center;padding-top:40px;z-index:15}
.stepcard .ic{font-size:88px}.stepcard .lb{font-family:SansB;font-size:34px;color:#eaf9ff;margin-top:14px}
.code span,.mcode span{display:block;overflow:hidden;white-space:nowrap}.code,.mcode{white-space:normal}
.arrow{position:absolute;font-size:90px;color:#3df2ff;text-shadow:0 0 26px rgba(0,200,255,.95);z-index:16}
"""

def code_lines(n,seed=0):
    random.seed(42+seed)
    toks=['$ git push origin main','token: ghp_********','auth: engineer-01','workflow: secrets.yml','> checkout repo','reading secrets...','signing key found','commit pushed','[OK] access granted','> deploy step 3/7','hash: 9f2ac41b','runner started','env: PROD_KEYS','[WARN] scope: full','> exfil channel open','session hijacked']
    out=[]
    for i in range(n):
        cls='dim' if i%3==0 else ('hi' if i%7==0 else '')
        out.append(f'<span class="{cls}">{random.choice(toks)}  {random.randint(100,999)}</span>')
    return ''.join(out)

def monitor(mid,x,y,w,h,seed):
    return (f'<div class="monitor" id="{mid}" style="left:{x}px;top:{y}px;width:{w}px;height:{h}px">'
            f'<div class="mcode" id="{mid}code">{code_lines(16,seed)}</div></div>'
            f'<div class="mstand" style="left:{x+w//2-13}px;top:{y+h}px"></div>')

def desk_scene(prefix,extra=''):
    return ('<div class="glowfloor"></div>'
      + monitor(prefix+'m1',36,560,330,400,1)
      + monitor(prefix+'m2',392,500,300,380,2)
      + monitor(prefix+'m3',714,560,330,400,3)
      + '<div class="chair"></div><div class="desk"></div>'
      + f'<div class="hood" id="{prefix}hood"><div class="body"></div><div class="head"></div><div class="face"></div></div>'
      + extra)

def build_html(durs):
    starts=[];t=0.0
    for d in durs: starts.append(t);t+=d+0.25
    total=t+0.6
    caps={i:f'<div class="caption" id="cap{i}"><span>{S[i][1]}</span></div>' for i in range(len(S))}
    particles=''.join(f'<div class="particle" id="p{i}" style="left:{(i*173)%1040+20}px;top:{(i*311)%1500+80}px;width:{5+(i%3)*4}px;height:{5+(i%3)*4}px;background:{"#ff5a6e" if i%2 else "#59e6ff"};box-shadow:0 0 14px {"#ff2a3c" if i%2 else "#00d5ff"};opacity:.55"></div>' for i in range(26))
    sh={}
    sh[1]=('<div class="big" id="big1" style="position:absolute;top:225px;left:0;right:0;font-size:118px">Stolen <span class="red">Token!</span></div>'
      '<div class="term" id="term1"><div class="termbar"><i style="background:#ff5f57"></i><i style="background:#febc2e"></i><i style="background:#28c840"></i></div>'
      f'<div class="codewrap"><div class="code" id="code1">{code_lines(13,7)}</div><div class="scan" id="scan1"></div></div></div>'
      '<div class="warntag" id="warn1" style="left:300px;top:1150px">⚠️ TOKEN STOLEN</div>')
    sh[2]=('<div class="big" id="big2" style="position:absolute;top:225px;left:0;right:0;font-size:112px">Redis Ki <span class="red">Chaabi!</span></div>'
      '<div class="ring" id="ring2"></div><div class="keybig" id="key2">🔑</div>'
      '<div class="warntag" id="warn2" style="left:300px;top:1010px">⚠️ SIGNING KEY RISK</div>')
    sh[3]=('<div class="big" id="big3" style="position:absolute;top:235px;left:0;right:0;font-size:104px">2 Engineer Ke <span class="cyan">Account</span></div>'
      + desk_scene('d3','<div class="warntag" id="warn3a" style="left:70px;top:370px">👤 ENGINEER 1</div>'
                        '<div class="warntag" id="warn3b" style="left:640px;top:370px">👤 ENGINEER 2</div>'))
    sh[4]=('<div class="big" id="big4" style="position:absolute;top:225px;left:0;right:0;font-size:104px">Darwaza Toda <span class="cyan">Nahi!</span></div>'
      '<div class="door" id="door4"><div class="knob"></div></div>'
      '<div class="keybig" id="key4" style="left:170px;right:170px;top:640px;font-size:230px;z-index:20">🗝️</div>'
      '<div class="warntag" id="warn4" style="left:310px;top:1100px">✅ ASLI PEHCHAN</div>')
    repos=''.join(f'<div class="repo" id="repo{j}"><div class="ic">📁</div><div class="lb">REPO {j+1}</div></div>' for j in range(9))
    sh[5]=('<div class="big" id="big5" style="position:absolute;top:225px;left:0;right:0;font-size:104px">9 Repo Mein <span class="red">Workflow!</span></div>'
      f'<div class="repogrid">{repos}</div>'
      '<div class="packet" id="pkt5" style="left:500px;top:430px"></div>'
      '<div class="warntag" id="warn5" style="left:290px;top:1145px">⚠️ SECRET WORKFLOW</div>')
    sh[6]=('<div class="big" id="big6" style="position:absolute;top:225px;left:0;right:0;font-size:104px">15 Minute Mein <span class="red">Hamla!</span></div>'
      '<div class="timerbig" id="timer6">15:00</div>'
      '<div class="countbig" id="count6">0 COMMIT</div>')
    steps=[('💻','CODE',70),('⚙️','WORKFLOW',415),('🚀','DEPLOY',760)]
    sh[7]=('<div class="big" id="big7" style="position:absolute;top:225px;left:0;right:0;font-size:104px">Automatic <span class="cyan">Steps</span></div>'
      + ''.join(f'<div class="stepcard" id="step{j}" style="left:{x}px;top:620px"><div class="ic">{ic}</div><div class="lb">{lb}</div></div>' for j,(ic,lb,x) in enumerate(steps))
      + '<div class="arrow" id="arr7a" style="left:330px;top:700px;font-size:70px">➜</div><div class="arrow" id="arr7b" style="left:675px;top:700px;font-size:70px">➜</div>'
      + '<div class="packet" id="pkt7" style="left:160px;top:560px"></div>')
    sh[8]=('<div class="big" id="big8" style="position:absolute;top:225px;left:0;right:0;font-size:104px">Signing Key <span class="red">Tak!</span></div>'
      '<div class="term" id="term8" style="left:120px;top:470px;width:840px;height:520px"><div class="termbar"><i style="background:#ff5f57"></i><i style="background:#febc2e"></i><i style="background:#28c840"></i></div>'
      f'<div class="codewrap"><div class="code" id="code8">{code_lines(13,11)}</div><div class="scan" id="scan8"></div></div></div>'
      '<div class="warntag" id="warn8" style="left:300px;top:1100px">🔑 KEY MIL GAYI?</div>')
    sh[9]=('<div class="big" id="big9" style="position:absolute;top:225px;left:0;right:0;font-size:104px">Official <span class="cyan">Muhar</span></div>'
      '<div class="shield" id="shield9" style="left:140px;right:140px;top:400px;font-size:300px">🛡️</div>'
      '<div class="glass" id="card9" style="top:880px"><div class="row"><span class="check">✓</span>Asli Package Ki Pehchan</div>'
      '<div class="row"><span class="check">✓</span>Muhar Galat Haath = Khatra</div></div>')
    bg={1:'redbg',2:'redbg',3:'bluebg',4:'bluebg',5:'redbg',6:'redbg',7:'bluebg',8:'redbg',9:'bluebg'}
    sections=[]
    for i,(_,_,sc) in enumerate(S):
        st=starts[i]; en=st+durs[i]+0.25
        if i==len(S)-1: en=total
        sections.append(f'<section class="scene clip {bg[sc]}" id="sc{sc}" data-start="{st:.2f}" data-duration="{en-st:.2f}" data-track-index="0"><div class="visual" style="position:absolute;inset:0">{sh[sc]}</div>{caps[i]}</section>')
    js=[f'window.__timelines=window.__timelines||{{}};const tl=gsap.timeline({{paused:true}});'
        f'tl.fromTo("#progress",{{scaleX:0}},{{scaleX:1,duration:{total:.2f},ease:"none"}},0);']
    for i in range(26):
        js.append(f'tl.to("#p{i}",{{y:-{120+(i%5)*60},opacity:.15,duration:{6+(i%4)*2},yoyo:true,repeat:12,ease:"sine.inOut"}},0);')
    for i,(_,_,sc) in enumerate(S):
        st=starts[i]; en=st+durs[i]+0.25
        js.append(f'tl.fromTo("#sc{sc}",{{opacity:1,filter:"blur(10px)",scale:1.04}},{{opacity:1,filter:"blur(0px)",scale:1,duration:.5,ease:"power2.out"}},{st:.2f});')
        if i<len(S)-1:
            js.append(f'tl.to("#sc{sc}",{{opacity:1,filter:"blur(8px)",scale:.98,duration:.4,ease:"power2.in"}},{en-0.4:.2f});')
        js.append(f'tl.fromTo("#cap{i}",{{y:60,opacity:0}},{{y:0,opacity:1,duration:.45,ease:"back.out(1.8)"}},{st+0.1:.2f});')
        js.append(f'tl.to("#cap{i}",{{opacity:0,duration:.25}},{st+durs[i]-0.05:.2f});')
        js.append(f'tl.fromTo("#big{sc}",{{scale:1.6,opacity:0}},{{scale:1,opacity:1,duration:.45,ease:"power4.out"}},{st+0.05:.2f});')
    def T(i): return starts[i], starts[i]+durs[i]
    st,en=T(0)
    js+=[f'tl.fromTo("#term1",{{y:120,opacity:1,rotateX:8}},{{y:0,opacity:1,rotateX:0,duration:.8,ease:"power3.out"}},{st+0.25:.2f});',
         f'tl.fromTo("#code1",{{y:0}},{{y:-120,duration:{max(en-st-0.4,1):.2f},ease:"none"}},{st+0.4:.2f});',
         f'tl.fromTo("#scan1",{{y:-90}},{{y:640,duration:1.4,yoyo:true,repeat:6,ease:"sine.inOut"}},{st+0.5:.2f});',
         f'tl.fromTo("#warn1",{{scale:2.2,opacity:0,rotate:-8}},{{scale:1,opacity:1,rotate:-3,duration:.35,ease:"power4.in"}},{st+1.1:.2f});',
         f'tl.to("#warn1",{{scale:1.08,duration:.4,yoyo:true,repeat:8,ease:"sine.inOut"}},{st+1.6:.2f});']
    st,en=T(1)
    js+=[f'tl.fromTo("#key2",{{scale:.55,opacity:1,rotate:-18}},{{scale:1,opacity:1,rotate:0,duration:.6,ease:"back.out(1.7)"}},{st+0.2:.2f});',
         f'tl.fromTo("#ring2",{{scale:.6,opacity:0}},{{scale:1.15,opacity:1,duration:1.1,yoyo:true,repeat:6,ease:"sine.inOut"}},{st+0.4:.2f});',
         f'tl.to("#key2",{{y:-26,rotate:6,duration:1.0,yoyo:true,repeat:6,ease:"sine.inOut"}},{st+0.9:.2f});',
         f'tl.fromTo("#warn2",{{scale:2,opacity:0,rotate:8}},{{scale:1,opacity:1,rotate:3,duration:.35,ease:"power4.in"}},{st+1.2:.2f});']
    st,en=T(2)
    for j,m in enumerate(['m1','m2','m3']):
        js.append(f'tl.fromTo("#d3{m}",{{y:160,opacity:0,scale:.85}},{{y:0,opacity:1,scale:1,duration:.6,ease:"back.out(1.5)"}},{st+0.25+j*0.3:.2f});')
        js.append(f'tl.fromTo("#d3{m}code",{{y:0}},{{y:-40,duration:{max(en-st-0.6,1):.2f},ease:"none"}},{st+0.6:.2f});')
    js+=[f'tl.fromTo("#d3hood",{{y:260,opacity:0}},{{y:0,opacity:1,duration:.8,ease:"power3.out"}},{st+0.7:.2f});',
         f'tl.to("#d3hood",{{y:-16,x:10,duration:1.15,yoyo:true,repeat:8,ease:"sine.inOut"}},{st+1.6:.2f});',
         f'tl.fromTo("#warn3a",{{scale:2,opacity:0,rotate:-8}},{{scale:1,opacity:1,rotate:-3,duration:.35,ease:"power4.in"}},{st+1.3:.2f});',
         f'tl.fromTo("#warn3b",{{scale:2,opacity:0,rotate:8}},{{scale:1,opacity:1,rotate:3,duration:.35,ease:"power4.in"}},{st+1.8:.2f});']
    st,en=T(3)
    js+=[f'tl.fromTo("#door4",{{y:80,opacity:1}},{{y:0,opacity:1,duration:.6,ease:"power3.out"}},{st+0.25:.2f});',
         f'tl.fromTo("#key4",{{x:420,y:-120,opacity:0,rotate:40}},{{x:120,y:0,opacity:1,rotate:0,duration:.8,ease:"power3.out"}},{st+0.8:.2f});',
         f'tl.to("#key4",{{rotate:-24,duration:.4,yoyo:true,repeat:3,ease:"sine.inOut"}},{st+1.8:.2f});',
         f'tl.to("#door4",{{rotateY:-38,skewY:4,duration:.9,ease:"power3.inOut"}},{st+2.4:.2f});',
         f'tl.fromTo("#warn4",{{scale:2,opacity:0}},{{scale:1,opacity:1,duration:.35,ease:"power4.in"}},{st+2.9:.2f});']
    st,en=T(4)
    for j in range(9):
        js.append(f'tl.fromTo("#repo{j}",{{y:180,opacity:0,scale:.8}},{{y:0,opacity:1,scale:1,duration:.45,ease:"back.out(1.6)"}},{st+0.3+j*0.16:.2f});')
    js+=[f'tl.fromTo("#pkt5",{{x:-340,y:0,opacity:1}},{{x:340,y:0,duration:1.6,ease:"power2.inOut"}},{st+1.6:.2f});',
         f'tl.to("#pkt5",{{x:-340,duration:1.6,ease:"power2.inOut"}},{st+3.3:.2f});',
         f'tl.fromTo("#warn5",{{scale:2,opacity:0,rotate:-8}},{{scale:1,opacity:1,rotate:-3,duration:.35,ease:"power4.in"}},{st+2.2:.2f});']
    st,en=T(5)
    js+=[f'tl.fromTo("#timer6",{{scale:1.5,opacity:0}},{{scale:1,opacity:1,duration:.5,ease:"power4.out"}},{st+0.2:.2f});',
         f'tl.to("#timer6",{{scale:1.07,duration:.45,yoyo:true,repeat:10,ease:"sine.inOut"}},{st+0.8:.2f});',
         f'const cnt6={{v:0}};tl.to(cnt6,{{v:27,duration:{max(en-st-1.2,1):.2f},ease:"power2.out",onUpdate:()=>{{document.getElementById("count6").textContent=Math.round(cnt6.v)+" COMMIT";}}}},{st+0.7:.2f});']
    st,en=T(6)
    for j in range(3):
        js.append(f'tl.fromTo("#step{j}",{{y:220,opacity:0,scale:.8}},{{y:0,opacity:1,scale:1,duration:.55,ease:"back.out(1.6)"}},{st+0.4+j*0.4:.2f});')
    js+=[f'tl.fromTo("#arr7a,#arr7b",{{opacity:0,x:-30}},{{opacity:1,x:0,duration:.4,stagger:.35}},{st+1.2:.2f});',
         f'tl.fromTo("#pkt7",{{x:0,y:0,opacity:1}},{{x:345,y:0,duration:.8,ease:"power2.inOut"}},{st+1.5:.2f});',
         f'tl.to("#pkt7",{{x:690,duration:.8,ease:"power2.inOut"}},{st+2.45:.2f});',
         f'tl.to("#step0,#step1,#step2",{{y:-14,duration:.9,yoyo:true,repeat:6,ease:"sine.inOut",stagger:.15}},{st+2.0:.2f});']
    st,en=T(7)
    js+=[f'tl.fromTo("#term8",{{y:120,opacity:1,rotateX:8}},{{y:0,opacity:1,rotateX:0,duration:.8,ease:"power3.out"}},{st+0.25:.2f});',
         f'tl.fromTo("#code8",{{y:0}},{{y:-120,duration:{max(en-st-0.4,1):.2f},ease:"none"}},{st+0.4:.2f});',
         f'tl.fromTo("#scan8",{{y:-90}},{{y:520,duration:1.3,yoyo:true,repeat:6,ease:"sine.inOut"}},{st+0.5:.2f});',
         f'tl.fromTo("#warn8",{{scale:2.2,opacity:0,rotate:-8}},{{scale:1,opacity:1,rotate:-3,duration:.35,ease:"power4.in"}},{st+1.6:.2f});',
         f'tl.to("#warn8",{{scale:1.08,duration:.4,yoyo:true,repeat:8,ease:"sine.inOut"}},{st+2.1:.2f});']
    st,en=T(8)
    js+=[f'tl.fromTo("#shield9",{{scale:.6,opacity:1,rotate:-10}},{{scale:1,opacity:1,rotate:0,duration:.7,ease:"back.out(1.6)"}},{st+0.3:.2f});',
         f'tl.to("#shield9",{{y:-24,scale:1.05,duration:1.1,yoyo:true,repeat:6,ease:"sine.inOut"}},{st+1.1:.2f});',
         f'tl.fromTo("#card9",{{y:240,opacity:0}},{{y:0,opacity:1,duration:.65,ease:"power3.out"}},{st+0.85:.2f});',
         f'tl.to("#card9",{{y:-12,duration:1.2,yoyo:true,repeat:6,ease:"sine.inOut"}},{st+1.7:.2f});']
    js.append('window.__timelines["main"]=tl;')
    html=f"""<!doctype html><html lang="en" data-resolution="portrait"><head><meta charset="UTF-8"/>
<meta name="viewport" content="width=1080, height=1920"/>
<script src="https://cdn.jsdelivr.net/npm/gsap@3.15.0/dist/gsap.min.js"></script>
<style>{CSS}</style></head><body>
<div id="root" data-style="dark-neon" data-composition-id="main" data-start="0" data-duration="{total:.2f}" data-width="1080" data-height="1920">
{particles}<div id="progress"></div><div id="badge"><i></i>AIVI DARKNET</div><div id="topic">SUPPLY CHAIN • DEMO</div>
{''.join(sections)}</div>
<script>{''.join(js)}</script></body></html>"""
    assert 'CYBER SECURITY • HINDI MEIN' not in html
    open('index.html','w').write(html)
    json.dump({'starts':starts,'durs':durs,'total':total},open('timings.json','w'))
    print('html built total',round(total,1)); return starts,total

def mix_audio(starts,total):
    inputs=[];filters=[]
    for i,st in enumerate(starts):
        inputs+=['-i',f'audio/s{i+1:02d}.mp3']
        filters.append(f'[{i}:a]adelay={int(st*1000)}|{int(st*1000)}[v{i}]')
    n=len(starts)
    inputs+=['-stream_loop','-1','-i','../../assets/music/soft-pad-night.mp3']
    filters.append(f'[{n}:a]volume=0.09,atrim=0:{total:.2f}[mus]')
    whoosh_at=[starts[0]+0.15,starts[2],starts[4],starts[7]]
    for j,wt in enumerate(whoosh_at):
        inputs+=['-i','../../assets/sfx/whoosh.mp3']
        filters.append(f'[{n+1+j}:a]volume=0.32,adelay={int(wt*1000)}|{int(wt*1000)}[w{j}]')
    labels=''.join(f'[v{i}]' for i in range(n))+'[mus]'+''.join(f'[w{j}]' for j in range(len(whoosh_at)))
    filters.append(f'{labels}amix=inputs={n+1+len(whoosh_at)}:normalize=0,loudnorm=I=-16:TP=-1.5:LRA=11,atrim=0:{total:.2f}[out]')
    subprocess.run(['ffmpeg','-y','-v','error']+inputs+['-filter_complex',';'.join(filters),'-map','[out]','-c:a','aac','-b:a','160k','audio/final.m4a'],check=True)
    print('audio mixed')

if __name__=='__main__':
    durs=make_voice(); starts,total=build_html(durs); mix_audio(starts,total)
