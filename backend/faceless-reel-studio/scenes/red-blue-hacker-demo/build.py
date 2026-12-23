# -*- coding: utf-8 -*-
"""Red neon terminal + blue hooded hacker desk demo reel builder."""
import os, subprocess, json, concurrent.futures, random
HERE=os.path.dirname(os.path.abspath(__file__)); os.chdir(HERE)
VOICE='avocado_v2:vdc_31875_hi_in_0c994afa'
S=[
 ("तुम्हारा पासवर्ड लीक हो गया, तो हैकर सबसे पहले क्या करता है?",
  "Password <b>leak</b> ho gaya toh hacker kya karta hai?",1),
 ("वह अंधेरे कमरे में बैठकर, वही पासवर्ड हर जगह आज़माता है।",
  "Woh wahi password <b>har jagah</b> aazmata hai",2),
 ("ईमेल, बैंक, इंस्टाग्राम, सब पर एक साथ कोशिश चलती है।",
  "Email, bank, Instagram — <b>sab par ek saath</b> try!",3),
 ("एक अकाउंट खुला, तो ओ टी पी और बाकी अकाउंट भी खतरे में पड़ जाते हैं।",
  "Ek account khula toh <b>OTP bhi khatre</b> mein!",4),
 ("बचाव आसान है, हर अकाउंट पर टू फैक्टर ऑथेंटिकेशन चालू करो।",
  "Har account par <b>2FA ON</b> karo",5),
 ("हर जगह अलग पासवर्ड रखो, एक पासवर्ड सब जगह कभी मत चलाओ।",
  "<b>Har jagah alag password</b> rakho",6),
 ("पासवर्ड मैनेजर इस्तेमाल करो, और लीक की खबर आते ही पासवर्ड बदल दो।",
  "Password manager use karo, leak par <b>turant badlo</b>",6),
 ("ऐसी ही साइबर सुरक्षा आसान भाषा में सीखने के लिए, ए आई वी आई डार्कनेट को सब्सक्राइब करो।",
  "<b>AIVI DARKNET</b> ko subscribe karo",7),
]
def make_voice():
    os.makedirs('audio',exist_ok=True)
    def one(i):
        out=f'audio/s{i+1:02d}.mp3'
        if os.path.exists(out) and os.path.getsize(out)>5000: return i,'cached'
        r=subprocess.run(['/opt/hatch/bin/tts','speak','--voice',VOICE,'--language','hi','--speed','95','--output',os.path.abspath(out),'--text-stdin'],input=S[i][0].encode(),capture_output=True,timeout=180)
        return i,'ok' if r.returncode==0 else 'FAIL '+r.stderr.decode()[-200:]
    with concurrent.futures.ThreadPoolExecutor(max_workers=6) as ex:
        for i,st in ex.map(one,range(len(S))): print('voice',i+1,st,flush=True)
    durs=[]
    for i in range(len(S)):
        r=subprocess.run(['ffprobe','-v','error','-show_entries','format=duration','-of','csv=p=0',f'audio/s{i+1:02d}.mp3'],capture_output=True,text=True)
        durs.append(float(r.stdout.strip()))
    json.dump(durs,open('audio/durs.json','w')); print('total voice',round(sum(durs),1)); return durs

CSS="""
@font-face{font-family:Cond;src:url(fonts/NotoSansDisplay-CondensedBold.ttf)}
@font-face{font-family:Sans;src:url(fonts/NotoSans-Regular.ttf)}
@font-face{font-family:SansB;src:url(fonts/NotoSans-Bold.ttf)}
*{margin:0;padding:0;box-sizing:border-box}
html,body{width:1080px;height:1920px;overflow:hidden;background:#050208;font-family:Sans,sans-serif}
#root{position:relative;width:1080px;height:1920px;overflow:hidden;color:#ffe9ec}
.clip{position:absolute;inset:0}
.scene{position:absolute;inset:0;opacity:0;z-index:10;overflow:hidden}
.redbg{background:radial-gradient(900px 800px at 50% 30%,#3d0208 0%,#160106 55%,#050208 100%)}
.bluebg{background:radial-gradient(950px 850px at 50% 26%,#07304e 0%,#020d1d 58%,#01040c 100%)}
#progress{position:absolute;top:0;left:0;height:10px;width:1080px;background:linear-gradient(90deg,#ff2a3c,#00c8ff);transform-origin:left;z-index:80;box-shadow:0 0 18px #ff2a3c}
#badge{position:absolute;top:54px;left:56px;z-index:80;font-family:SansB;font-size:36px;letter-spacing:3px;color:#ffd7db;text-shadow:0 0 16px #ff2a3c}
#badge i{display:inline-block;width:20px;height:20px;border-radius:50%;background:#ff2a3c;box-shadow:0 0 16px #ff2a3c;margin-right:14px}
#topic{position:absolute;top:126px;left:56px;z-index:80;font-family:SansB;font-size:30px;color:#ffb3ba;border:2px solid rgba(255,42,60,.7);padding:10px 26px;border-radius:999px;background:rgba(60,0,10,.55);box-shadow:0 0 18px rgba(255,42,60,.4)}
.caption{position:absolute;top:1245px;left:0;right:0;text-align:center;z-index:70;padding:0 44px}
.caption span{display:inline-block;background:rgba(5,2,10,.85);border:2px solid rgba(255,90,110,.55);color:#fff2f3;font-family:SansB;font-size:47px;line-height:1.28;padding:20px 38px;border-radius:26px;max-width:940px;box-shadow:0 0 26px rgba(255,42,60,.35)}
.caption b{color:#ffe93c;text-shadow:0 0 12px rgba(255,220,0,.8)}
.big{font-family:Cond;text-transform:uppercase;line-height:.98;font-size:124px;text-align:center;color:#fff;text-shadow:0 0 26px rgba(255,42,60,.8),0 0 80px rgba(255,42,60,.45)}
.big .red{color:#ff4657}.big .cyan{color:#3df2ff;text-shadow:0 0 26px rgba(0,200,255,.9)}
#footer{position:absolute;left:0;right:0;top:1635px;text-align:center;font-family:SansB;font-size:34px;letter-spacing:4px;color:#9adcf5;z-index:70;text-shadow:0 0 14px rgba(0,200,255,.6)}
.term{position:absolute;left:70px;top:520px;width:940px;height:640px;border:5px solid #ff2a3c;border-radius:26px;background:rgba(20,0,4,.88);box-shadow:0 0 50px rgba(255,42,60,.65),inset 0 0 60px rgba(255,42,60,.25);overflow:hidden}
.termbar{height:64px;background:rgba(255,42,60,.22);border-bottom:3px solid rgba(255,42,60,.7);padding:16px 24px;font-family:SansB;font-size:30px;color:#ffb3ba;letter-spacing:2px}
.termbar i{display:inline-block;width:22px;height:22px;border-radius:50%;margin-right:12px;vertical-align:middle}
.codewrap{position:absolute;left:0;right:0;top:64px;bottom:0;overflow:hidden}
.code{position:absolute;left:36px;right:36px;top:0;font-family:monospace;font-size:31px;line-height:1.55;color:#ff7a86;text-shadow:0 0 10px rgba(255,42,60,.8);white-space:pre}
.code .dim{color:#8f1d2a}.code .hi{color:#ffd7db}
.scan{position:absolute;left:0;right:0;height:90px;background:linear-gradient(180deg,transparent,rgba(255,42,60,.28),transparent);z-index:5}
.worldmap{position:absolute;left:0;right:0;top:300px;text-align:center;font-size:300px;opacity:.16;filter:drop-shadow(0 0 30px #ff2a3c)}
.desk{position:absolute;left:0;right:0;top:980px;height:34px;background:linear-gradient(180deg,#123a5c,#04101f);box-shadow:0 0 40px rgba(0,180,255,.5)}
.monitor{position:absolute;border:5px solid #1d4e79;border-radius:18px;background:#02101f;box-shadow:0 0 44px rgba(0,180,255,.55),inset 0 0 50px rgba(0,140,255,.25);overflow:hidden}
.monitor .mcode{position:absolute;left:18px;right:18px;top:0;font-family:monospace;font-size:22px;line-height:1.5;color:#4fd8ff;text-shadow:0 0 8px rgba(0,200,255,.9);white-space:pre}
.monitor .mcode .dim{color:#14507e}
.mstand{position:absolute;width:26px;height:90px;background:#0a2c4a}
.hood{position:absolute;left:390px;top:700px;width:300px;height:420px;z-index:20}
.hood .head{position:absolute;left:55px;top:0;width:190px;height:230px;border-radius:50% 50% 46% 46%;background:radial-gradient(120px 150px at 50% 32%,#1c2f45,#02070f 72%);box-shadow:0 0 0 5px rgba(0,180,255,.35),0 0 60px rgba(0,180,255,.45)}
.hood .face{position:absolute;left:92px;top:62px;width:116px;height:140px;border-radius:50%;background:#000;box-shadow:inset 0 0 34px rgba(0,200,255,.35)}
.hood .body{position:absolute;left:0;top:205px;width:300px;height:230px;border-radius:140px 140px 30px 30px;background:linear-gradient(180deg,#12283f,#02070f);box-shadow:0 0 0 5px rgba(0,180,255,.28),0 0 60px rgba(0,180,255,.35)}
.chair{position:absolute;left:430px;top:1010px;width:220px;height:300px;border-radius:36px 36px 18px 18px;background:linear-gradient(180deg,#0b2138,#02070f);border:4px solid rgba(0,180,255,.35);z-index:5}
.glowfloor{position:absolute;left:0;right:0;top:1120px;height:340px;background:radial-gradient(720px 240px at 50% 0%,rgba(0,180,255,.4),transparent 70%)}
.appcard{position:absolute;width:270px;height:300px;border-radius:30px;background:rgba(10,0,16,.88);border:4px solid rgba(255,42,60,.8);box-shadow:0 0 40px rgba(255,42,60,.5);text-align:center;padding-top:44px}
.appcard .ic{font-size:104px;filter:drop-shadow(0 0 22px rgba(255,42,60,.9))}
.appcard .lb{font-family:SansB;font-size:40px;color:#ffd7db;margin-top:22px;letter-spacing:1px}
.appcard .st{font-family:monospace;font-size:27px;color:#ff7a86;margin-top:12px}
.packet{position:absolute;width:66px;height:48px;border-radius:10px;background:#ffe9eb;border:4px solid #ff2a3c;box-shadow:0 0 30px #ff2a3c;z-index:30}
.linepath{position:absolute;height:9px;border-radius:6px;background:#ff2a3c;box-shadow:0 0 22px #ff2a3c;transform-origin:left center}
.warntag{position:absolute;font-family:SansB;font-size:42px;color:#ffb3ba;border:3px solid #ff2a3c;border-radius:16px;padding:14px 28px;background:rgba(90,0,12,.55);box-shadow:0 0 28px rgba(255,42,60,.65);white-space:nowrap;z-index:35}
.glass{position:absolute;left:100px;width:880px;border-radius:34px;padding:42px 48px;background:rgba(3,20,38,.82);border:3px solid rgba(61,242,255,.55);box-shadow:0 0 42px rgba(0,180,255,.35)}
.row{display:flex;align-items:center;gap:28px;font-family:SansB;font-size:53px;color:#eaf9ff;padding:20px 0}
.check{width:66px;height:66px;border-radius:50%;border:4px solid #19f5d2;color:#19f5d2;font-size:45px;display:flex;align-items:center;justify-content:center;box-shadow:0 0 22px rgba(25,245,210,.65);flex:none}
.shield{position:absolute;left:0;right:0;top:470px;text-align:center;font-size:340px;filter:drop-shadow(0 0 46px rgba(0,229,255,.95))}
.particle{position:absolute;border-radius:50%;z-index:2}
"""

def code_lines(n,color_cls_seed=0):
    random.seed(42+color_cls_seed)
    toks=['$ connect --target','login_attempt >>','user: admin','pass: ********','[OK] session open','0x7F3A9C21','scan ports 22 80 443','> inject payload','auth bypass ...','token captured','> dump creds','hash: 5f4dcc3b','retry 03/50','[WARN] 2FA absent','> escalate priv','root shell ready']
    out=[]
    for i in range(n):
        cls='dim' if i%3==0 else ('hi' if i%7==0 else '')
        out.append(f'<span class="{cls}">{random.choice(toks)}  {random.randint(100,999)}</span>')
    return '\n'.join(out)

def monitor(mid,x,y,w,h,seed):
    return (f'<div class="monitor" id="{mid}" style="left:{x}px;top:{y}px;width:{w}px;height:{h}px">'
            f'<div class="mcode" id="{mid}code">{code_lines(26,seed)}</div></div>'
            f'<div class="mstand" style="left:{x+w//2-13}px;top:{y+h}px"></div>')

def desk_scene(prefix,extra=''):
    return (f'<div class="glowfloor"></div>'
      + monitor(prefix+'m1',36,560,330,400,1)
      + monitor(prefix+'m2',392,500,300,380,2)
      + monitor(prefix+'m3',714,560,330,400,3)
      + f'<div class="chair"></div><div class="desk"></div>'
      + f'<div class="hood" id="{prefix}hood"><div class="body"></div><div class="head"></div><div class="face"></div></div>'
      + extra)

def build_html(durs):
    starts=[];t=0.0
    for d in durs: starts.append(t);t+=d+0.25
    total=t+0.6
    spans=[]
    for i,(_,_,sc) in enumerate(S):
        end=starts[i]+durs[i]+0.25
        if spans and spans[-1][0]==sc: spans[-1][2]=end;spans[-1][3].append(i)
        else: spans.append([sc,starts[i],end,[i]])
    spans[-1][2]=total
    caps={i:f'<div class="caption" id="cap{i}"><span>{S[i][1]}</span></div>' for i in range(len(S))}
    particles=''.join(f'<div class="particle" id="p{i}" style="left:{(i*173)%1040+20}px;top:{(i*311)%1500+80}px;width:{5+(i%3)*4}px;height:{5+(i%3)*4}px;background:{"#ff5a6e" if i%2 else "#59e6ff"};box-shadow:0 0 14px {"#ff2a3c" if i%2 else "#00d5ff"};opacity:.55"></div>' for i in range(26))
    sh={}
    sh[1]=('<div class="worldmap">🌐</div>'
      '<div class="big" id="big1" style="position:absolute;top:225px;left:0;right:0">Password <span class="red">Leak!</span></div>'
      '<div class="term" id="term1"><div class="termbar"><i style="background:#ff5f57"></i><i style="background:#febc2e"></i><i style="background:#28c840"></i>root@darknet: ~/attack</div>'
      f'<div class="codewrap"><div class="code" id="code1">{code_lines(30,7)}</div><div class="scan" id="scan1"></div></div></div>'
      '<div class="warntag" id="warn1" style="left:330px;top:1120px">⚠️ PASSWORD LEAKED</div>')
    sh[2]=('<div class="big" id="big2" style="position:absolute;top:235px;left:0;right:0;font-size:112px">Hacker <span class="cyan">Try</span> Karta Hai</div>'
      + desk_scene('d2'))
    apps=[('✉️','EMAIL','trying...',70),('🏦','BANK','trying...',405),('📸','INSTAGRAM','trying...',740)]
    sh[3]=('<div class="big" id="big3" style="position:absolute;top:235px;left:0;right:0;font-size:112px">Sab Jagah <span class="red">Ek Saath!</span></div>'
      '<div class="term" id="term3" style="left:290px;top:470px;width:500px;height:250px"><div class="termbar">leaked_password.txt</div>'
      '<div style="text-align:center;font-family:monospace;font-size:52px;color:#ffd7db;padding-top:52px;text-shadow:0 0 16px #ff2a3c">••••••••••</div></div>'
      + ''.join(f'<div class="appcard" id="app{j}" style="left:{x}px;top:860px"><div class="ic">{ic}</div><div class="lb">{lb}</div><div class="st" id="appst{j}">{st}</div></div>' for j,(ic,lb,st,x) in enumerate(apps))
      + '<div class="linepath" id="lp3a" style="left:430px;top:735px;width:200px;transform:rotate(38deg)"></div>'
      + '<div class="linepath" id="lp3b" style="left:540px;top:720px;width:9px;height:140px"></div>'
      + '<div class="linepath" id="lp3c" style="left:620px;top:735px;width:200px;transform:rotate(-38deg)"></div>'
      + '<div class="packet" id="pkt3a" style="left:500px;top:700px"></div>'
      + '<div class="packet" id="pkt3b" style="left:505px;top:700px"></div>'
      + '<div class="packet" id="pkt3c" style="left:510px;top:700px"></div>')
    sh[4]=('<div class="big" id="big4" style="position:absolute;top:235px;left:0;right:0;font-size:112px">OTP Bhi <span class="red">Khatre Mein!</span></div>'
      + desk_scene('d4','<div class="warntag" id="warn4a" style="left:90px;top:430px">⚠️ ACCOUNT OPEN</div>'
                        '<div class="warntag" id="warn4b" style="left:620px;top:430px">⚠️ OTP RISK</div>'))
    sh[5]=('<div class="big" id="big5" style="position:absolute;top:235px;left:0;right:0;font-size:112px">Bachav: <span class="cyan">2FA ON</span></div>'
      '<div class="shield" id="shield5">🛡️</div>'
      '<div class="glass" id="card5" style="top:900px"><div class="row"><span class="check">✓</span>Password + OTP, Do Taale</div>'
      '<div class="row"><span class="check">✓</span>Hacker Akele Password Se Fail</div></div>')
    sh[6]=('<div class="big" id="big6" style="position:absolute;top:235px;left:0;right:0;font-size:108px">3 Kaam <span class="cyan">Aaj Hi</span></div>'
      '<div class="glass" id="card6" style="top:520px">'
      '<div class="row"><span class="check">✓</span>Har Jagah Alag Password</div>'
      '<div class="row"><span class="check">✓</span>Password Manager Use Karo</div>'
      '<div class="row"><span class="check">✓</span>Leak Par Turant Badlo</div></div>'
      '<div class="term" id="term6" style="left:190px;top:960px;width:700px;height:210px"><div class="termbar">security_check</div>'
      '<div style="font-family:monospace;font-size:40px;color:#19f5d2;padding:34px 40px;text-shadow:0 0 14px #19f5d2">&gt; all accounts protected ✓</div></div>')
    sh[7]=('<div style="position:absolute;left:0;top:0;width:540px;height:1920px;background:radial-gradient(600px 700px at 30% 35%,rgba(255,42,60,.4),transparent 70%)"></div>'
      '<div style="position:absolute;right:0;top:0;width:540px;height:1920px;background:radial-gradient(600px 700px at 70% 35%,rgba(0,180,255,.4),transparent 70%)"></div>'
      '<div class="big" id="big7" style="position:absolute;top:640px;left:0;right:0;font-size:116px"><span class="red">AIVI</span> <span class="cyan">DARKNET</span></div>'
      '<div id="sub7" style="position:absolute;top:800px;left:0;right:0;text-align:center;font-family:SansB;font-size:47px;color:#eaf9ff">Cyber Security, Aasan Bhasha Mein</div>'
      '<div id="sub7b" style="position:absolute;top:895px;left:0;right:0;text-align:center;font-family:SansB;font-size:44px;color:#ffe93c">Subscribe Karo 🔔</div>')
    bg={1:'redbg',2:'bluebg',3:'redbg',4:'bluebg',5:'bluebg',6:'bluebg',7:'bluebg'}
    sections=[]
    for sc,st,en,idxs in spans:
        sections.append(f'<section class="scene clip {bg[sc]}" id="sc{sc}" data-start="{st:.2f}" data-duration="{en-st:.2f}" data-track-index="0">{sh[sc]}{"".join(caps[i] for i in idxs)}</section>')
    js=[f'window.__timelines=window.__timelines||{{}};const tl=gsap.timeline({{paused:true}});'
        f'tl.fromTo("#progress",{{scaleX:0}},{{scaleX:1,duration:{total:.2f},ease:"none"}},0);']
    for i in range(26):
        js.append(f'tl.to("#p{i}",{{y:-{120+(i%5)*60},opacity:.15,duration:{6+(i%4)*2},yoyo:true,repeat:12,ease:"sine.inOut"}},0);')
    for sc,st,en,idxs in spans:
        js.append(f'tl.fromTo("#sc{sc}",{{opacity:0,filter:"blur(16px)",scale:1.06}},{{opacity:1,filter:"blur(0px)",scale:1,duration:.5,ease:"power2.out"}},{st:.2f});')
        if en<total-0.01:
            js.append(f'tl.to("#sc{sc}",{{opacity:0,filter:"blur(12px)",scale:.96,duration:.4,ease:"power2.in"}},{en-0.4:.2f});')
        for i in idxs:
            js.append(f'tl.fromTo("#cap{i}",{{y:60,opacity:0}},{{y:0,opacity:1,duration:.45,ease:"back.out(1.8)"}},{starts[i]+0.1:.2f});')
            js.append(f'tl.to("#cap{i}",{{opacity:0,duration:.25}},{starts[i]+durs[i]-0.05:.2f});')
    s={sc:(st,en) for sc,st,en,_ in spans}
    st,en=s[1]
    js+=[f'tl.fromTo("#big1",{{scale:1.7,opacity:0}},{{scale:1,opacity:1,duration:.5,ease:"power4.out"}},{st+0.05:.2f});',
         f'tl.fromTo("#term1",{{y:300,opacity:0,rotateX:14}},{{y:0,opacity:1,rotateX:0,duration:.8,ease:"power3.out"}},{st+0.3:.2f});',
         f'tl.fromTo("#code1",{{y:0}},{{y:-640,duration:{en-st-0.6:.2f},ease:"none"}},{st+0.5:.2f});',
         f'tl.fromTo("#scan1",{{y:-90}},{{y:640,duration:1.6,yoyo:true,repeat:6,ease:"sine.inOut"}},{st+0.6:.2f});',
         f'tl.fromTo("#warn1",{{scale:2.2,opacity:0,rotate:-8}},{{scale:1,opacity:1,rotate:-3,duration:.35,ease:"power4.in"}},{st+1.6:.2f});',
         f'tl.to("#warn1",{{scale:1.08,duration:.45,yoyo:true,repeat:8,ease:"sine.inOut"}},{st+2.1:.2f});',
         f'tl.to("#term1",{{scale:1.05,duration:{en-st-1.4:.2f},ease:"sine.inOut"}},{st+1.2:.2f});']
    for sc,prefix in [(2,'d2'),(4,'d4')]:
        st,en=s[sc]
        js+=[f'tl.fromTo("#big{sc}",{{y:-90,opacity:0}},{{y:0,opacity:1,duration:.55,ease:"back.out(1.7)"}},{st+0.05:.2f});']
        for j,m in enumerate(['m1','m2','m3']):
            js.append(f'tl.fromTo("#{prefix}{m}",{{y:160,opacity:0,scale:.85}},{{y:0,opacity:1,scale:1,duration:.6,ease:"back.out(1.5)"}},{st+0.25+j*0.3:.2f});')
            js.append(f'tl.fromTo("#{prefix}{m}code",{{y:0}},{{y:-520,duration:{en-st-0.8:.2f},ease:"none"}},{st+0.6:.2f});')
        js+=[f'tl.fromTo("#{prefix}hood",{{y:260,opacity:0}},{{y:0,opacity:1,duration:.8,ease:"power3.out"}},{st+0.7:.2f});',
             f'tl.to("#{prefix}hood",{{y:-16,x:10,duration:1.15,yoyo:true,repeat:8,ease:"sine.inOut"}},{st+1.6:.2f});',
             f'tl.to("#{prefix}m1,#{prefix}m3",{{y:-12,duration:1.3,yoyo:true,repeat:6,ease:"sine.inOut"}},{st+1.8:.2f});']
    st,en=s[4]
    js+=[f'tl.fromTo("#warn4a",{{scale:2,opacity:0,rotate:-8}},{{scale:1,opacity:1,rotate:-3,duration:.35,ease:"power4.in"}},{st+1.4:.2f});',
         f'tl.fromTo("#warn4b",{{scale:2,opacity:0,rotate:8}},{{scale:1,opacity:1,rotate:3,duration:.35,ease:"power4.in"}},{st+1.9:.2f});',
         f'tl.to("#warn4a,#warn4b",{{scale:1.08,duration:.45,yoyo:true,repeat:8,ease:"sine.inOut"}},{st+2.4:.2f});']
    st,en=s[3]
    js+=[f'tl.fromTo("#big3",{{scale:1.6,opacity:0}},{{scale:1,opacity:1,duration:.45,ease:"power4.out"}},{st+0.05:.2f});',
         f'tl.fromTo("#term3",{{y:-160,opacity:0}},{{y:0,opacity:1,duration:.6,ease:"power3.out"}},{st+0.3:.2f});']
    for j in range(3):
        js.append(f'tl.fromTo("#app{j}",{{y:220,opacity:0,scale:.8}},{{y:0,opacity:1,scale:1,duration:.55,ease:"back.out(1.6)"}},{st+0.8+j*0.35:.2f});')
    for k in range(3):
        t0=st+1.9+k*1.5
        js+=[f'tl.fromTo("#pkt3a",{{x:0,y:0,opacity:1}},{{x:-290,y:150,duration:.7,ease:"power2.in"}},{t0:.2f});',
             f'tl.to("#pkt3a",{{opacity:0,duration:.12}},{t0+0.7:.2f});',
             f'tl.fromTo("#pkt3b",{{x:0,y:0,opacity:1}},{{x:0,y:150,duration:.7,ease:"power2.in"}},{t0+0.15:.2f});',
             f'tl.to("#pkt3b",{{opacity:0,duration:.12}},{t0+0.85:.2f});',
             f'tl.fromTo("#pkt3c",{{x:0,y:0,opacity:1}},{{x:300,y:150,duration:.7,ease:"power2.in"}},{t0+0.3:.2f});',
             f'tl.to("#pkt3c",{{opacity:0,duration:.12}},{t0+1.0:.2f});']
    js.append(f'tl.to("#app0,#app1,#app2",{{scale:1.045,duration:.5,yoyo:true,repeat:8,ease:"sine.inOut"}},{st+2.2:.2f});')
    st,en=s[5]
    js+=[f'tl.fromTo("#big5",{{y:-90,opacity:0}},{{y:0,opacity:1,duration:.55,ease:"back.out(1.7)"}},{st+0.05:.2f});',
         f'tl.fromTo("#shield5",{{scale:.4,opacity:0,rotate:-14}},{{scale:1,opacity:1,rotate:0,duration:.7,ease:"back.out(1.6)"}},{st+0.35:.2f});',
         f'tl.to("#shield5",{{y:-24,scale:1.05,duration:1.2,yoyo:true,repeat:6,ease:"sine.inOut"}},{st+1.2:.2f});',
         f'tl.fromTo("#card5",{{y:240,opacity:0}},{{y:0,opacity:1,duration:.65,ease:"power3.out"}},{st+0.9:.2f});']
    st,en=s[6]
    js+=[f'tl.fromTo("#big6",{{y:-90,opacity:0}},{{y:0,opacity:1,duration:.55,ease:"back.out(1.7)"}},{st+0.05:.2f});',
         f'tl.fromTo("#card6",{{x:-760,opacity:0}},{{x:0,opacity:1,duration:.65,ease:"power3.out"}},{st+0.4:.2f});',
         f'tl.fromTo("#term6",{{y:220,opacity:0}},{{y:0,opacity:1,duration:.65,ease:"power3.out"}},{st+1.1:.2f});',
         f'tl.to("#card6,#term6",{{y:-13,duration:1.25,yoyo:true,repeat:8,ease:"sine.inOut"}},{st+1.9:.2f});']
    st,en=s[7]
    js+=[f'tl.fromTo("#big7",{{scale:.55,opacity:0}},{{scale:1,opacity:1,duration:.7,ease:"back.out(1.6)"}},{st+0.2:.2f});',
         f'tl.fromTo("#sub7",{{y:55,opacity:0}},{{y:0,opacity:1,duration:.5}},{st+0.85:.2f});',
         f'tl.fromTo("#sub7b",{{y:55,opacity:0}},{{y:0,opacity:1,duration:.5}},{st+1.35:.2f});',
         f'tl.to("#big7",{{scale:1.06,duration:1.1,yoyo:true,repeat:4,ease:"sine.inOut"}},{st+1.2:.2f});']
    js.append('window.__timelines["main"]=tl;')
    html=f"""<!doctype html><html lang="en" data-resolution="portrait"><head><meta charset="UTF-8"/>
<meta name="viewport" content="width=1080, height=1920"/>
<script src="https://cdn.jsdelivr.net/npm/gsap@3.15.0/dist/gsap.min.js"></script>
<style>{CSS}</style></head><body>
<div id="root" data-composition-id="main" data-start="0" data-duration="{total:.2f}" data-width="1080" data-height="1920">
{particles}<div id="progress"></div><div id="badge"><i></i>AIVI DARKNET</div><div id="topic">PASSWORD LEAK • DEMO</div>
{''.join(sections)}<div id="footer">CYBER SECURITY • HINDI MEIN</div></div>
<script>{''.join(js)}</script></body></html>"""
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
    whoosh_at=[starts[0]+0.15,starts[1],starts[2],starts[4],starts[7]]
    for j,wt in enumerate(whoosh_at):
        inputs+=['-i','../../assets/sfx/whoosh.mp3']
        filters.append(f'[{n+1+j}:a]volume=0.32,adelay={int(wt*1000)}|{int(wt*1000)}[w{j}]')
    labels=''.join(f'[v{i}]' for i in range(n))+'[mus]'+''.join(f'[w{j}]' for j in range(len(whoosh_at)))
    filters.append(f'{labels}amix=inputs={n+1+len(whoosh_at)}:normalize=0,loudnorm=I=-16:TP=-1.5:LRA=11,atrim=0:{total:.2f}[out]')
    subprocess.run(['ffmpeg','-y','-v','error']+inputs+['-filter_complex',';'.join(filters),'-map','[out]','-c:a','aac','-b:a','160k','audio/final.m4a'],check=True)
    print('audio mixed')

if __name__=='__main__':
    durs=make_voice(); starts,total=build_html(durs); mix_audio(starts,total)
