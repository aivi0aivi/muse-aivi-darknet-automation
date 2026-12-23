# -*- coding: utf-8 -*-
"""W3C HTML Validator Hack Short DEMO (first 9 scenes).
Our own graphic based on the Visual Reference pack reference: W3C logo-badge + validator window.
Redis/Password Leak demo-level animation. Never a footer. Full Short only after the Boss says yes."""
import os, subprocess, json, concurrent.futures, random, base64
HERE=os.path.dirname(os.path.abspath(__file__)); os.chdir(HERE)
VOICE='avocado_v2:vdc_31875_hi_in_0c994afa'
S=[
 ("वेबसाइट चेक वाला टूल ही हैक!","Website check wala <b>tool hi hack</b>!"),
 ("पासवर्ड हैश चोरी!","Password <b>hash chori</b>!"),
 ("डब्ल्यू थ्री सी वेब के स्टैंडर्ड बनाने वाली बड़ी संस्था है।","W3C <b>web standard</b> banati hai."),
 ("इसका वैलिडेटर वेबसाइट की गलतियाँ चेक करता है।","Validator website ki <b>galtiyan check</b> karta hai."),
 ("इसी टूल में नौ दशमलव आठ वाली गंभीर खामी मिली।","Tool mein <b>9.8 wali khami</b> mili."),
 ("हमलावर को लॉगिन करने की भी ज़रूरत नहीं थी।","Attacker ko <b>login bhi nahi</b> chahiye tha."),
 ("खास रिक्वेस्ट से सर्वर पर कमांड चल सकती थी।","Khaas request se <b>server command</b> chal sakti thi."),
 ("ये सेवा इंटरनेट पर सबके लिए खुली थी।","Service <b>internet par khuli</b> thi."),
 ("सार्वजनिक सेवा से अंदर के सिस्टम तक रास्ता मिला।","Public service se <b>andar ka raasta</b> mila."),
]
def make_voice():
    os.makedirs('audio',exist_ok=True)
    def one(i):
        out=f'audio/s{i+1:02d}.mp3'
        if os.path.exists(out) and os.path.getsize(out)>3000: return i,'cached'
        r=subprocess.run(['/opt/hatch/bin/tts','speak','--voice',VOICE,'--language','hi','--speed','95','--output',os.path.abspath(out),'--text-stdin'],input=S[i][0].encode(),capture_output=True,timeout=180)
        return i,'ok' if r.returncode==0 else 'FAIL '+r.stderr.decode()[-300:]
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
.w3clogo{display:inline-flex;align-items:center;gap:14px;background:linear-gradient(135deg,#005a9c,#003d6b);border:4px solid #7fd4ff;border-radius:18px;padding:12px 26px;box-shadow:0 0 42px rgba(0,150,255,.75)}
.w3clogo .w{font-family:SansB;font-size:64px;color:#fff;letter-spacing:2px;line-height:1}
.w3clogo .v{font-family:SansB;font-size:30px;color:#bfe9ff;line-height:1.15;text-align:left}
.valwin{position:absolute;left:90px;top:470px;width:900px;height:600px;border-radius:28px;background:rgba(4,18,36,.94);border:5px solid rgba(61,242,255,.85);box-shadow:0 0 60px rgba(0,180,255,.5);z-index:12;overflow:hidden}
.valbar{height:74px;background:rgba(0,60,110,.9);display:flex;align-items:center;gap:14px;padding:0 26px}
.valbar i{width:26px;height:26px;border-radius:50%;display:block}
.valbody{padding:34px 40px}
.urlbar{height:64px;border-radius:14px;background:rgba(255,255,255,.08);border:3px solid rgba(127,212,255,.6);color:#c9f4ff;font-family:SansB;font-size:34px;line-height:64px;padding:0 22px;white-space:nowrap;overflow:hidden}
.checkrow{display:flex;align-items:center;gap:18px;margin-top:30px;font-family:SansB;font-size:40px;color:#eaf9ff}
.checkrow .tick{width:56px;height:56px;border-radius:50%;background:#123f24;border:4px solid #35e07a;color:#35e07a;text-align:center;line-height:50px;font-size:36px;flex:none}
.checkrow .cross{width:56px;height:56px;border-radius:50%;background:#3f1218;border:4px solid #ff2a3c;color:#ff5a6e;text-align:center;line-height:50px;font-size:36px;flex:none}
.crack{position:absolute;left:120px;top:250px;width:660px;height:10px;background:#ff2a3c;box-shadow:0 0 30px #ff2a3c;transform:rotate(24deg);transform-origin:left center;border-radius:6px;z-index:20}
.crack2{position:absolute;left:300px;top:430px;width:520px;height:8px;background:#ff5a6e;box-shadow:0 0 26px #ff2a3c;transform:rotate(-32deg);transform-origin:left center;border-radius:6px;z-index:20}
.server{position:absolute;width:300px;height:520px;border-radius:26px;background:rgba(4,18,36,.94);border:5px solid rgba(61,242,255,.8);box-shadow:0 0 50px rgba(0,180,255,.45);z-index:12;padding:28px}
.server .slot{height:64px;border-radius:12px;background:rgba(255,255,255,.07);border:3px solid rgba(127,212,255,.45);margin-bottom:24px;position:relative}
.server .led{position:absolute;right:18px;top:18px;width:26px;height:26px;border-radius:50%;background:#35e07a;box-shadow:0 0 18px #35e07a}
.hashchip{position:absolute;font-family:SansB;font-size:36px;color:#ffe93c;background:rgba(30,20,0,.92);border:4px solid #ffe93c;border-radius:16px;padding:14px 22px;box-shadow:0 0 34px rgba(255,220,0,.55);z-index:18;white-space:nowrap}
.shadowfig{position:absolute;right:30px;top:620px;font-size:230px;filter:drop-shadow(0 0 50px rgba(255,42,60,.9));z-index:12}
.globe{position:absolute;left:240px;top:440px;width:600px;height:600px;border-radius:50%;border:7px solid rgba(61,242,255,.9);background:radial-gradient(circle at 35% 30%,rgba(61,242,255,.35),rgba(2,20,44,.95) 65%);box-shadow:0 0 70px rgba(0,180,255,.55);z-index:10;overflow:hidden}
.globe .mer{position:absolute;top:0;bottom:0;left:50%;width:300px;margin-left:-150px;border:5px solid rgba(127,212,255,.65);border-radius:50%}
.globe .lat{position:absolute;left:0;right:0;top:50%;height:220px;margin-top:-110px;border:5px solid rgba(127,212,255,.55);border-radius:50%}
.globe .lat2{position:absolute;left:0;right:0;top:18%;height:120px;border:5px solid rgba(127,212,255,.4);border-radius:50%}
.stamp{position:absolute;left:330px;top:980px;z-index:20;transform:rotate(-8deg)}
.page{position:absolute;left:190px;top:450px;width:700px;height:640px;border-radius:24px;background:rgba(245,250,255,.97);box-shadow:0 0 60px rgba(0,180,255,.5);z-index:12;padding:36px;overflow:hidden}
.page .pline{height:34px;border-radius:10px;background:#c7d8e8;margin-bottom:28px}
.page .pline.bad{background:#ffb3ba}
.errmark{position:absolute;right:44px;width:64px;height:64px;border-radius:50%;background:#ff2a3c;color:#fff;font-family:SansB;font-size:42px;text-align:center;line-height:64px;box-shadow:0 0 30px rgba(255,42,60,.8);z-index:18}
.scanline{position:absolute;left:190px;width:700px;height:14px;background:#3df2ff;box-shadow:0 0 36px #00d5ff;border-radius:8px;z-index:19}
.meterwrap{position:absolute;left:110px;right:110px;top:760px;z-index:14}
.meterbar{height:84px;border-radius:44px;background:rgba(255,255,255,.08);border:5px solid rgba(127,212,255,.6);overflow:hidden}
.meterfill{height:100%;width:0;background:linear-gradient(90deg,#35e07a,#ffe93c 55%,#ff2a3c);box-shadow:0 0 40px rgba(255,42,60,.7)}
.cvssnum{position:absolute;left:0;right:0;top:450px;text-align:center;font-family:Cond;font-size:330px;line-height:1;color:#fff;text-shadow:0 0 50px rgba(255,42,60,.95);z-index:14}
.door2{position:absolute;left:150px;top:470px;width:380px;height:640px;border:8px solid #1d4e79;border-radius:22px;background:linear-gradient(180deg,#0a2c4a,#02070f);box-shadow:0 0 55px rgba(0,180,255,.5);z-index:11}
.door2 .lockic{position:absolute;left:0;right:0;top:200px;text-align:center;font-size:170px}
.sidepath{position:absolute;left:560px;top:800px;width:430px;height:16px;background:#ff2a3c;box-shadow:0 0 32px #ff2a3c;border-radius:10px;transform-origin:left center;z-index:13}
.code span,.mcode span{display:block;overflow:hidden;white-space:nowrap}.code,.mcode{white-space:normal}
.node{position:absolute;width:230px;height:230px;border-radius:50%;background:rgba(4,18,36,.94);border:6px solid rgba(61,242,255,.85);box-shadow:0 0 46px rgba(0,180,255,.5);text-align:center;z-index:13}
.node .ic{font-size:92px;margin-top:34px}.node .lb{font-family:SansB;font-size:32px;color:#eaf9ff}
.linkline{position:absolute;height:14px;background:linear-gradient(90deg,#3df2ff,#ff2a3c);box-shadow:0 0 30px rgba(0,200,255,.8);border-radius:8px;transform-origin:left center;z-index:11}
.room{position:absolute;border-radius:24px;background:rgba(4,18,36,.92);border:5px solid rgba(61,242,255,.75);box-shadow:0 0 44px rgba(0,180,255,.4);z-index:11;text-align:center}
.room .ic{font-size:84px;margin-top:26px}.room .lb{font-family:SansB;font-size:32px;color:#eaf9ff;margin-top:8px}
.tunnel{position:absolute;height:18px;background:#ff2a3c;box-shadow:0 0 34px #ff2a3c;border-radius:10px;transform-origin:left center;z-index:12}
.logobig{position:absolute;left:0;right:0;top:390px;text-align:center;z-index:16}
.refcard{position:absolute;border-radius:28px;overflow:hidden;border:6px solid rgba(61,242,255,.9);box-shadow:0 0 70px rgba(0,180,255,.6);z-index:12;background:#fff}
.refcard img{width:100%;height:100%;object-fit:cover;object-position:top center;display:block}
.refscan{position:absolute;left:0;right:0;height:16px;background:#3df2ff;box-shadow:0 0 40px #00d5ff;z-index:19;border-radius:8px}
.refglow{position:absolute;inset:0;box-shadow:inset 0 0 90px rgba(255,42,60,.55);z-index:18;pointer-events:none}
"""
def img64(name):
    return 'data:image/png;base64,'+base64.b64encode(open(f'assets/{name}','rb').read()).decode()
def code_lines(n,seed=0):
    random.seed(7+seed)
    toks=['$ curl validator.w3.org','POST /nu/ HTTP/1.1','> checking HTML...','error: unclosed tag','warning: alt missing','[OK] document parsed','hash: $2y$10$********','session: none','> exec request','server: internal','[WARN] no auth','> command queued','result: 200 OK','user table: read','password_hash: ****']
    out=[]
    for i in range(n):
        cls='dim' if i%3==0 else ('hi' if i%7==0 else '')
        out.append(f'<span class="{cls}">{random.choice(toks)}  {random.randint(100,999)}</span>')
    return ''.join(out)
def w3c_logo(cls=''):
    return f'<div class="w3clogo {cls}"><div class="w">W3C</div><div class="v">HTML<br>VALIDATOR</div></div>'
def build_html(durs):
    starts=[];t=0.0
    for d in durs: starts.append(t);t+=d+0.25
    total=t+0.6
    caps={i:f'<div class="caption" id="cap{i}"><span>{S[i][1]}</span></div>' for i in range(len(S))}
    particles=''.join(f'<div class="particle" id="p{i}" style="left:{(i*173)%1040+20}px;top:{(i*311)%1500+80}px;width:{5+(i%3)*4}px;height:{5+(i%3)*4}px;background:{"#ff5a6e" if i%2 else "#59e6ff"};box-shadow:0 0 14px {"#ff2a3c" if i%2 else "#00d5ff"};opacity:.55"></div>' for i in range(26))
    sh={}
    sh[1]=('<div class="big" id="big1" style="position:absolute;top:225px;left:0;right:0;font-size:104px">Tool Hi <span class="red">Hack!</span></div>'
      f'<div class="refcard" id="val1" style="left:60px;top:450px;width:960px;height:500px"><img id="refimg1" style="object-fit:contain" src="{img64("w3c-validator.png")}" alt=""/><div class="refglow"></div><div class="refscan" id="refscan1" style="top:0"></div>'
      '<div class="crack" id="crack1"></div><div class="crack2" id="crack1b"></div></div>'
      '<div class="warntag" id="warn1" style="left:290px;top:1010px">⚠️ VALIDATOR HACK</div>')
    sh[2]=('<div class="big" id="big2" style="position:absolute;top:225px;left:0;right:0;font-size:104px">Password <span class="red">Hash Chori!</span></div>'
      f'<div class="refcard" id="srv2" style="left:50px;top:470px;width:720px;height:560px"><img id="refimg2" src="{img64("hash-table.png")}" alt=""/><div class="refglow"></div><div class="refscan" id="refscan2" style="top:0"></div></div>'
      '<div class="hashchip" id="hash2a" style="left:430px;top:560px">$2y$10$****</div>'
      '<div class="hashchip" id="hash2b" style="left:430px;top:700px">hash ****9f2a</div>'
      '<div class="shadowfig" id="shad2">👤</div>'
      '<div class="warntag" id="warn2" style="left:300px;top:1100px">⚠️ HASH BAHAR GAYA</div>')
    sh[3]=('<div class="big" id="big3" style="position:absolute;top:225px;left:0;right:0;font-size:100px">Web Ka <span class="cyan">Standard</span></div>'
      '<div class="globe" id="globe3"><div class="mer" id="mer3"></div><div class="lat"></div><div class="lat2"></div></div>'
      f'<div class="stamp" id="stamp3">{w3c_logo()}</div>')
    sh[4]=('<div class="big" id="big4" style="position:absolute;top:225px;left:0;right:0;font-size:100px">Galtiyan <span class="cyan">Check!</span></div>'
      f'<div class="refcard" id="page4" style="left:60px;top:450px;width:960px;height:600px"><img id="refimg4" src="{img64("html-errors.png")}" alt=""/><div class="refscan" id="scan4" style="top:0"></div>'
      '<div class="errmark" id="err4a" style="top:170px;right:36px">!</div><div class="errmark" id="err4b" style="top:320px;right:36px">!</div><div class="errmark" id="err4c" style="top:470px;right:36px">!</div></div>'
      '<div class="warntag" id="warn4" style="left:300px;top:1130px">🔍 SCAN CHAL RAHA</div>')
    sh[5]=('<div class="big" id="big5" style="position:absolute;top:225px;left:0;right:0;font-size:104px">Gambhir <span class="red">Khami!</span></div>'
      '<div class="cvssnum" id="cvss5">0.0</div>'
      '<div class="meterwrap"><div class="meterbar"><div class="meterfill" id="fill5"></div></div></div>'
      '<div class="warntag" id="warn5" style="left:310px;top:930px">⚠️ CVSS 9.8 / 10</div>')
    sh[6]=('<div class="big" id="big6" style="position:absolute;top:225px;left:0;right:0;font-size:100px">Login Bhi <span class="red">Nahi!</span></div>'
      '<div class="door2" id="door6"><div class="lockic">🔒</div></div>'
      '<div class="sidepath" id="path6"></div>'
      '<div class="packet" id="pkt6" style="left:560px;top:770px"></div>'
      '<div class="warntag" id="warn6" style="left:280px;top:1140px">⚠️ BINA LOGIN ANDAR</div>')
    sh[7]=('<div class="big" id="big7" style="position:absolute;top:225px;left:0;right:0;font-size:100px">Server <span class="cyan">Command!</span></div>'
      '<div class="term" id="term7" style="left:90px;top:470px;width:900px;height:560px"><div class="termbar"><i style="background:#ff5f57"></i><i style="background:#febc2e"></i><i style="background:#28c840"></i></div>'
      f'<div class="codewrap"><div class="code" id="code7">{code_lines(14,3)}</div><div class="scan" id="scan7"></div></div></div>'
      '<div class="packet" id="pkt7" style="left:120px;top:400px"></div>'
      '<div class="warntag" id="warn7" style="left:290px;top:1130px">⚠️ COMMAND CHALI</div>')
    sh[8]=('<div class="big" id="big8" style="position:absolute;top:225px;left:0;right:0;font-size:100px">Internet Par <span class="cyan">Khuli!</span></div>'
      '<div class="node" id="node8a" style="left:70px;top:560px"><div class="ic">🌐</div><div class="lb">INTERNET</div></div>'
      '<div class="linkline" id="link8" style="left:300px;top:665px;width:480px"></div>'
      '<div class="packet" id="pkt8" style="left:320px;top:640px"></div>'
      f'<div class="node" id="node8b" style="right:70px;top:560px"><div class="ic">🖥️</div><div class="lb">W3C SERVER</div></div>'
      '<div class="warntag" id="warn8" style="left:280px;top:900px">🌍 SABKE LIYE KHULI</div>')
    sh[9]=('<div class="big" id="big9" style="position:absolute;top:225px;left:0;right:0;font-size:100px">Andar Ka <span class="red">Raasta!</span></div>'
      '<div class="room" id="room9a" style="left:70px;top:520px;width:340px;height:340px"><div class="ic">🌐</div><div class="lb">PUBLIC SERVICE</div></div>'
      '<div class="tunnel" id="tun9" style="left:410px;top:680px;width:260px"></div>'
      '<div class="packet" id="pkt9" style="left:420px;top:650px"></div>'
      '<div class="room" id="room9b" style="right:70px;top:520px;width:340px;height:340px"><div class="ic">🗄️</div><div class="lb">ANDAR SYSTEM</div></div>'
      '<div class="warntag" id="warn9" style="left:290px;top:940px">⚠️ ANDAR TAK PAHUNCHA</div>')
    bg=['redbg','redbg','bluebg','bluebg','redbg','redbg','bluebg','bluebg','redbg']
    sections=[]
    for i in range(len(S)):
        sc=i+1; st=starts[i]; en=st+durs[i]+0.25
        if i==len(S)-1: en=total
        sections.append(f'<section class="scene clip {bg[i]}" id="sc{sc}" data-start="{st:.2f}" data-duration="{en-st:.2f}" data-track-index="0"><div class="visual" style="position:absolute;inset:0">{sh[sc]}</div>{caps[i]}</section>')
    js=[f'window.__timelines=window.__timelines||{{}};const tl=gsap.timeline({{paused:true}});'
        f'tl.fromTo("#progress",{{scaleX:0}},{{scaleX:1,duration:{total:.2f},ease:"none"}},0);']
    for i in range(26):
        js.append(f'tl.to("#p{i}",{{y:-{120+(i%5)*60},opacity:.15,duration:{6+(i%4)*2},yoyo:true,repeat:12,ease:"sine.inOut"}},0);')
    for i in range(len(S)):
        sc=i+1; st=starts[i]; en=st+durs[i]+0.25
        js.append(f'tl.fromTo("#sc{sc}",{{opacity:1,filter:"blur(10px)",scale:1.04}},{{opacity:1,filter:"blur(0px)",scale:1,duration:.5,ease:"power2.out"}},{st:.2f});')
        if i<len(S)-1:
            js.append(f'tl.to("#sc{sc}",{{opacity:1,filter:"blur(8px)",scale:.98,duration:.4,ease:"power2.in"}},{en-0.4:.2f});')
        js.append(f'tl.fromTo("#cap{i}",{{y:60,opacity:0}},{{y:0,opacity:1,duration:.45,ease:"back.out(1.8)"}},{st+0.1:.2f});')
        js.append(f'tl.to("#cap{i}",{{opacity:0,duration:.25}},{st+durs[i]-0.05:.2f});')
        js.append(f'tl.fromTo("#big{sc}",{{scale:1.6,opacity:0}},{{scale:1,opacity:1,duration:.45,ease:"power4.out"}},{st+0.05:.2f});')
    def T(i): return starts[i], starts[i]+durs[i]
    st,en=T(0)
    js+=[f'tl.fromTo("#val1",{{y:110,scale:.94}},{{y:0,scale:1,duration:.7,ease:"power3.out"}},{st+0.15:.2f});',
         f'tl.fromTo("#crack1",{{scaleX:0}},{{scaleX:1,duration:1.1,ease:"power3.out"}},{st+0.7:.2f});',
         f'tl.fromTo("#crack1b",{{scaleX:0}},{{scaleX:1,duration:1.0,ease:"power3.out"}},{st+1.15:.2f});',
         f'tl.fromTo("#refimg1",{{scale:1.0,x:0}},{{scale:1.14,x:-24,duration:{max(en-st-0.3,1):.2f},ease:"sine.inOut"}},{st+0.2:.2f});',
         f'tl.fromTo("#refscan1",{{y:0}},{{y:480,duration:1.6,yoyo:true,repeat:5,ease:"sine.inOut"}},{st+0.5:.2f});',
         f'tl.to("#val1",{{x:-8,duration:.09,yoyo:true,repeat:7,ease:"sine.inOut"}},{st+1.3:.2f});',
         f'tl.fromTo("#warn1",{{scale:2.2,opacity:0,rotate:-8}},{{scale:1,opacity:1,rotate:-3,duration:.35,ease:"power4.in"}},{st+1.5:.2f});',
         f'tl.to("#warn1",{{scale:1.08,duration:.4,yoyo:true,repeat:8,ease:"sine.inOut"}},{st+2.0:.2f});']
    st,en=T(1)
    js+=[f'tl.fromTo("#srv2",{{x:-160}},{{x:0,duration:.6,ease:"power3.out"}},{st+0.15:.2f});',
         f'tl.fromTo("#refimg2",{{scale:1.02}},{{scale:1.18,x:-30,y:-18,duration:{max(en-st-0.3,1):.2f},ease:"sine.inOut"}},{st+0.2:.2f});',
         f'tl.fromTo("#refscan2",{{y:0}},{{y:540,duration:1.5,yoyo:true,repeat:5,ease:"sine.inOut"}},{st+0.5:.2f});',
         f'tl.fromTo("#hash2a",{{x:0,y:0,opacity:1}},{{x:140,y:-40,opacity:1,duration:1.5,ease:"power2.inOut"}},{st+0.7:.2f});',
         f'tl.fromTo("#hash2b",{{x:0,y:0,opacity:1}},{{x:140,y:60,opacity:1,duration:1.5,ease:"power2.inOut"}},{st+1.2:.2f});',
         f'tl.to("#shad2",{{x:-24,scale:1.06,duration:.8,yoyo:true,repeat:6,ease:"sine.inOut"}},{st+1.4:.2f});',
         f'tl.fromTo("#warn2",{{scale:2,opacity:0,rotate:8}},{{scale:1,opacity:1,rotate:3,duration:.35,ease:"power4.in"}},{st+1.8:.2f});']
    st,en=T(2)
    js+=[f'tl.fromTo("#globe3",{{scale:.82}},{{scale:1,duration:.8,ease:"back.out(1.4)"}},{st+0.15:.2f});',
         f'tl.to("#mer3",{{scaleX:.35,duration:1.2,yoyo:true,repeat:8,ease:"sine.inOut"}},{st+0.5:.2f});',
         f'tl.to("#globe3",{{y:-20,duration:1.2,yoyo:true,repeat:6,ease:"sine.inOut"}},{st+0.9:.2f});',
         f'tl.fromTo("#stamp3",{{scale:2.4,opacity:0,rotate:6}},{{scale:1,opacity:1,rotate:-8,duration:.4,ease:"power4.in"}},{st+1.5:.2f});',
         f'tl.to("#stamp3",{{scale:1.07,duration:.5,yoyo:true,repeat:6,ease:"sine.inOut"}},{st+2.1:.2f});']
    st,en=T(3)
    js+=[f'tl.fromTo("#page4",{{y:110,scale:.95}},{{y:0,scale:1,duration:.65,ease:"power3.out"}},{st+0.15:.2f});',
         f'tl.fromTo("#refimg4",{{scale:1.0}},{{scale:1.16,x:-24,duration:{max(en-st-0.3,1):.2f},ease:"sine.inOut"}},{st+0.2:.2f});',
         f'tl.fromTo("#scan4",{{y:0}},{{y:580,duration:1.7,yoyo:true,repeat:5,ease:"sine.inOut"}},{st+0.5:.2f});']
    for j,e in enumerate(['err4a','err4b','err4c']):
        js.append(f'tl.fromTo("#{e}",{{scale:.4,opacity:0}},{{scale:1,opacity:1,duration:.35,ease:"back.out(2)"}},{st+0.9+j*0.55:.2f});')
        js.append(f'tl.to("#{e}",{{scale:1.18,duration:.45,yoyo:true,repeat:6,ease:"sine.inOut"}},{st+1.5+j*0.55:.2f});')
    js.append(f'tl.fromTo("#warn4",{{scale:2,opacity:0,rotate:-8}},{{scale:1,opacity:1,rotate:-3,duration:.35,ease:"power4.in"}},{st+2.0:.2f});')
    st,en=T(4)
    js+=[f'const cv={{v:0}};tl.to(cv,{{v:9.8,duration:{max(en-st-1.0,1.2):.2f},ease:"power2.out",onUpdate:()=>{{document.getElementById("cvss5").textContent=cv.v.toFixed(1);}}}},{st+0.5:.2f});',
         f'tl.fromTo("#fill5",{{width:"0%"}},{{width:"98%",duration:{max(en-st-1.0,1.2):.2f},ease:"power2.out"}},{st+0.5:.2f});',
         f'tl.fromTo("#warn5",{{scale:2.2,opacity:0,rotate:-8}},{{scale:1,opacity:1,rotate:-3,duration:.35,ease:"power4.in"}},{st+1.6:.2f});',
         f'tl.to("#warn5",{{scale:1.09,duration:.4,yoyo:true,repeat:8,ease:"sine.inOut"}},{st+2.1:.2f});']
    st,en=T(5)
    js+=[f'tl.fromTo("#door6",{{y:90}},{{y:0,duration:.6,ease:"power3.out"}},{st+0.15:.2f});',
         f'tl.fromTo("#path6",{{scaleX:0}},{{scaleX:1,duration:1.1,ease:"power3.out"}},{st+0.8:.2f});',
         f'tl.fromTo("#pkt6",{{x:0,y:0,opacity:1}},{{x:380,y:0,duration:1.3,ease:"power2.inOut"}},{st+1.3:.2f});',
         f'tl.to("#pkt6",{{x:0,duration:1.3,ease:"power2.inOut"}},{st+2.8:.2f});',
         f'tl.fromTo("#warn6",{{scale:2,opacity:0,rotate:8}},{{scale:1,opacity:1,rotate:3,duration:.35,ease:"power4.in"}},{st+1.9:.2f});']
    st,en=T(6)
    js+=[f'tl.fromTo("#term7",{{y:120,rotateX:8}},{{y:0,rotateX:0,duration:.8,ease:"power3.out"}},{st+0.2:.2f});',
         f'tl.fromTo("#code7",{{y:0}},{{y:-140,duration:{max(en-st-0.4,1):.2f},ease:"none"}},{st+0.4:.2f});',
         f'tl.fromTo("#scan7",{{y:-90}},{{y:540,duration:1.35,yoyo:true,repeat:6,ease:"sine.inOut"}},{st+0.5:.2f});',
         f'tl.fromTo("#pkt7",{{x:0,y:0,opacity:1}},{{x:760,y:60,duration:1.6,ease:"power2.inOut"}},{st+0.7:.2f});',
         f'tl.fromTo("#warn7",{{scale:2.2,opacity:0,rotate:-8}},{{scale:1,opacity:1,rotate:-3,duration:.35,ease:"power4.in"}},{st+1.7:.2f});']
    st,en=T(7)
    js+=[f'tl.fromTo("#node8a",{{x:-160,scale:.85}},{{x:0,scale:1,duration:.6,ease:"back.out(1.5)"}},{st+0.2:.2f});',
         f'tl.fromTo("#node8b",{{x:160,scale:.85}},{{x:0,scale:1,duration:.6,ease:"back.out(1.5)"}},{st+0.5:.2f});',
         f'tl.fromTo("#link8",{{scaleX:0}},{{scaleX:1,duration:1.0,ease:"power3.out"}},{st+0.9:.2f});',
         f'tl.fromTo("#pkt8",{{x:0,y:0,opacity:1}},{{x:420,y:0,duration:1.4,ease:"power2.inOut"}},{st+1.4:.2f});',
         f'tl.to("#pkt8",{{x:0,duration:1.4,ease:"power2.inOut"}},{st+3.0:.2f});',
         f'tl.fromTo("#warn8",{{scale:2,opacity:0,rotate:-8}},{{scale:1,opacity:1,rotate:-3,duration:.35,ease:"power4.in"}},{st+2.0:.2f});']
    st,en=T(8)
    js+=[f'tl.fromTo("#room9a",{{x:-150,scale:.88}},{{x:0,scale:1,duration:.6,ease:"back.out(1.5)"}},{st+0.2:.2f});',
         f'tl.fromTo("#room9b",{{x:150,scale:.88}},{{x:0,scale:1,duration:.6,ease:"back.out(1.5)"}},{st+0.5:.2f});',
         f'tl.fromTo("#tun9",{{scaleX:0}},{{scaleX:1,duration:1.1,ease:"power3.out"}},{st+0.9:.2f});',
         f'tl.fromTo("#pkt9",{{x:0,y:0,opacity:1}},{{x:220,y:0,duration:1.3,ease:"power2.inOut"}},{st+1.5:.2f});',
         f'tl.to("#pkt9",{{x:0,duration:1.3,ease:"power2.inOut"}},{st+3.0:.2f});',
         f'tl.fromTo("#warn9",{{scale:2,opacity:0,rotate:8}},{{scale:1,opacity:1,rotate:3,duration:.35,ease:"power4.in"}},{st+2.1:.2f});']
    js.append('window.__timelines["main"]=tl;')
    html=f"""<!doctype html><html lang="en" data-resolution="portrait"><head><meta charset="UTF-8"/>
<meta name="viewport" content="width=1080, height=1920"/>
<script src="https://cdn.jsdelivr.net/npm/gsap@3.15.0/dist/gsap.min.js"></script>
<style>{CSS}</style></head><body>
<div id="root" data-style="dark-neon" data-composition-id="main" data-start="0" data-duration="{total:.2f}" data-width="1080" data-height="1920">
{particles}<div id="progress"></div><div id="badge"><i></i>AIVI DARKNET</div><div id="topic">W3C HACK • IMAGE DEMO</div>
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
    whoosh_at=[starts[0]+0.15,starts[2],starts[4],starts[6]]
    for j,wt in enumerate(whoosh_at):
        inputs+=['-i','../../assets/sfx/whoosh.mp3']
        filters.append(f'[{n+1+j}:a]volume=0.32,adelay={int(wt*1000)}|{int(wt*1000)}[w{j}]')
    labels=''.join(f'[v{i}]' for i in range(n))+'[mus]'+''.join(f'[w{j}]' for j in range(len(whoosh_at)))
    filters.append(f'{labels}amix=inputs={n+1+len(whoosh_at)}:normalize=0,loudnorm=I=-16:TP=-1.5:LRA=11,atrim=0:{total:.2f}[out]')
    subprocess.run(['ffmpeg','-y','-v','error']+inputs+['-filter_complex',';'.join(filters),'-map','[out]','-c:a','aac','-b:a','160k','audio/final.m4a'],check=True)
    print('audio mixed')

if __name__=='__main__':
    durs=make_voice(); starts,total=build_html(durs); mix_audio(starts,total)
