# -*- coding: utf-8 -*-
"""Dark Neon 3D demo builder — iPhone Private Relay IP leak, ~50s vertical."""
import os, subprocess, json, concurrent.futures

HERE = os.path.dirname(os.path.abspath(__file__))
os.chdir(HERE)
VOICE = 'avocado_v2:vdc_31875_hi_in_0c994afa'

# Devanagari TTS text, Hinglish caption (key word in <b>), scene id
S = [
 ("प्राइवेसी ऑन थी, फिर भी तुम्हारा असली आई पी लीक हो सकता है!",
  "Privacy ON thi, phir bhi <b>real IP leak</b>!", 1),
 ("आईफोन का प्राइवेट रिले तुम्हारा आई पी छुपाने के लिए बना है।",
  "Private Relay <b>IP chhupane</b> ke liye bana hai", 2),
 ("डेटा पहले रिले वन, फिर रिले टू से होकर वेबसाइट तक जाता है।",
  "Data <b>Relay 1, Relay 2</b> se hokar jata hai", 2),
 ("लेकिन वेबट्रांसपोर्ट के रास्ते एक पुराना बग वापस आ गया है।",
  "Lekin <b>WebTransport</b> se bug wapas aaya", 3),
 ("इस रास्ते वेबसाइट तुम्हारा असली आई पी सीधा देख सकती है।",
  "Website <b>asli IP seedha</b> dekh sakti hai", 3),
 ("घबराओ मत, रिपोर्ट सिर्फ आई पी लीक की है, पासवर्ड या फोटो की नहीं।",
  "Report sirf <b>IP leak</b> ki hai, password nahi", 4),
 ("अपना आई ओ एस वर्ज़न चेक करो, और पैच आते ही अपडेट करो।",
  "iOS version check karo, <b>patch par update</b> karo", 5),
 ("ऐसी ही साइबर सुरक्षा आसान भाषा में सीखने के लिए, ए आई वी आई डार्कनेट को सब्सक्राइब करो।",
  "<b>AIVI DARKNET</b> ko subscribe karo", 6),
]

def make_voice():
    os.makedirs('audio', exist_ok=True)
    def one(i):
        out = f'audio/s{i+1:02d}.mp3'
        if os.path.exists(out) and os.path.getsize(out) > 5000:
            return i, 'cached'
        r = subprocess.run(['/opt/hatch/bin/tts','speak','--voice',VOICE,'--language','hi',
                            '--speed','95','--output',os.path.abspath(out),'--text-stdin'],
                           input=S[i][0].encode(), capture_output=True, timeout=180)
        return i, 'ok' if r.returncode == 0 else 'FAIL ' + r.stderr.decode()[-200:]
    with concurrent.futures.ThreadPoolExecutor(max_workers=6) as ex:
        for i, st in ex.map(one, range(len(S))):
            print('voice', i+1, st, flush=True)
    durs = []
    for i in range(len(S)):
        r = subprocess.run(['ffprobe','-v','error','-show_entries','format=duration',
                            '-of','csv=p=0',f'audio/s{i+1:02d}.mp3'], capture_output=True, text=True)
        durs.append(float(r.stdout.strip()))
    json.dump(durs, open('audio/durs.json','w'))
    print('total voice', round(sum(durs),1), 's')
    return durs

CSS = """
@font-face{font-family:Cond;src:url(fonts/NotoSansDisplay-CondensedBold.ttf)}
@font-face{font-family:Sans;src:url(fonts/NotoSans-Regular.ttf)}
@font-face{font-family:SansB;src:url(fonts/NotoSans-Bold.ttf)}
*{margin:0;padding:0;box-sizing:border-box}
html,body{width:1080px;height:1920px;overflow:hidden;background:#01040c;font-family:Sans,sans-serif}
#root{position:relative;width:1080px;height:1920px;overflow:hidden;color:#dff6ff;
 background:radial-gradient(900px 700px at 50% 18%,#06263f 0%,#020a18 55%,#01040c 100%)}
.clip{position:absolute;inset:0}
#floor{position:absolute;left:-400px;right:-400px;top:1180px;height:900px;
 background:
  repeating-linear-gradient(90deg,rgba(0,229,255,.28) 0 2px,transparent 2px 90px),
  repeating-linear-gradient(0deg,rgba(0,229,255,.28) 0 2px,transparent 2px 90px);
 transform:perspective(700px) rotateX(62deg);transform-origin:top center;
 -webkit-mask-image:linear-gradient(180deg,transparent,#000 18%,#000 80%,transparent)}
#floorGlow{position:absolute;left:0;right:0;top:1150px;height:300px;
 background:radial-gradient(700px 220px at 50% 0%,rgba(0,200,255,.35),transparent 70%)}
.particle{position:absolute;border-radius:50%;background:#59e6ff;box-shadow:0 0 14px #00d5ff}
#progress{position:absolute;top:0;left:0;height:10px;width:1080px;background:linear-gradient(90deg,#00e5ff,#ff2a3c);transform-origin:left;z-index:60;box-shadow:0 0 18px #00e5ff}
#badge{position:absolute;top:54px;left:56px;z-index:60;font-family:SansB;font-size:36px;letter-spacing:3px;color:#aef3ff;text-shadow:0 0 16px #00c8ff}
#badge i{display:inline-block;width:20px;height:20px;border-radius:50%;background:#ff2a3c;box-shadow:0 0 16px #ff2a3c;margin-right:14px}
#topic{position:absolute;top:128px;left:56px;z-index:60;font-family:SansB;font-size:30px;color:#7df3ff;border:2px solid rgba(0,229,255,.6);padding:10px 26px;border-radius:999px;background:rgba(0,40,70,.55);box-shadow:0 0 18px rgba(0,229,255,.35)}
.scene{position:absolute;inset:0;opacity:0;z-index:10}
.caption{position:absolute;top:1245px;left:0;right:0;text-align:center;z-index:55;padding:0 44px}
.caption span{display:inline-block;background:rgba(2,12,26,.82);border:2px solid rgba(0,229,255,.45);
 color:#eaf9ff;font-family:SansB;font-size:47px;line-height:1.28;padding:20px 38px;border-radius:26px;
 max-width:940px;box-shadow:0 0 26px rgba(0,180,255,.30)}
.caption b{color:#ffe93c;text-shadow:0 0 12px rgba(255,220,0,.7)}
.big{font-family:Cond;text-transform:uppercase;line-height:.98;font-size:118px;text-align:center;
 color:#eaf9ff;text-shadow:0 0 26px rgba(0,200,255,.75),0 0 70px rgba(0,140,255,.45)}
.big .red{color:#ff4657;text-shadow:0 0 26px rgba(255,42,60,.9),0 0 70px rgba(255,42,60,.5)}
.big .cyan{color:#3df2ff}
.phone{position:absolute;width:430px;height:880px;border-radius:64px;
 background:linear-gradient(160deg,#1b2735,#050a12 60%);
 border:5px solid #2b3f55;box-shadow:0 0 0 3px #0a1622,0 40px 90px rgba(0,0,0,.8),0 0 70px rgba(0,180,255,.28);
 transform:perspective(1200px) rotateY(-14deg) rotateX(3deg)}
.phone .screen{position:absolute;inset:22px;border-radius:48px;overflow:hidden;
 background:radial-gradient(420px 520px at 50% 22%,#07304e,#020b18 75%);text-align:center;padding-top:120px}
.phone .notch{position:absolute;top:36px;left:50%;transform:translateX(-50%);width:150px;height:34px;border-radius:20px;background:#000}
.shield{font-size:230px;line-height:1;filter:drop-shadow(0 0 34px rgba(0,229,255,.95))}
.phonelabel{font-family:Cond;font-size:74px;color:#54f0ff;letter-spacing:2px;margin-top:36px;text-shadow:0 0 22px rgba(0,229,255,.9)}
.alertbox{margin:56px 34px 0;border:4px solid #ff2a3c;border-radius:26px;padding:30px 18px;
 background:rgba(90,0,12,.45);box-shadow:0 0 34px rgba(255,42,60,.65),inset 0 0 30px rgba(255,42,60,.35);
 font-family:SansB;font-size:44px;color:#ff8b96;line-height:1.25}
.server{position:absolute;width:210px;text-align:center}
.server .box{height:300px;border:4px solid rgba(61,242,255,.85);border-radius:22px;
 background:linear-gradient(180deg,rgba(0,90,130,.35),rgba(0,30,60,.55));
 box-shadow:0 0 34px rgba(0,200,255,.45),inset 0 0 34px rgba(0,200,255,.25);
 transform:perspective(800px) rotateY(-18deg);padding-top:34px}
.server .slot{height:44px;margin:20px 26px;border:3px solid rgba(61,242,255,.7);border-radius:10px;position:relative}
.server .slot i{position:absolute;right:16px;top:12px;width:16px;height:16px;border-radius:50%;background:#3df2ff;box-shadow:0 0 14px #00e5ff}
.nodelabel{font-family:SansB;font-size:38px;color:#aef3ff;margin-top:22px;letter-spacing:2px;text-shadow:0 0 14px rgba(0,200,255,.8)}
.browser{position:absolute;width:300px;text-align:center}
.browser .win{height:330px;border:4px solid rgba(160,230,255,.8);border-radius:20px;background:rgba(6,26,46,.85);
 box-shadow:0 0 34px rgba(0,180,255,.4);overflow:hidden;text-align:left}
.browser .bar{height:52px;background:rgba(0,90,130,.5);padding:14px 18px}
.browser .bar i{display:inline-block;width:22px;height:22px;border-radius:50%;margin-right:10px}
.browser .line{height:26px;margin:30px 28px;border-radius:8px;background:rgba(140,225,255,.45)}
.line-path{position:absolute;height:10px;border-radius:6px;background:#19f5d2;box-shadow:0 0 22px #19f5d2,0 0 46px rgba(25,245,210,.6);transform-origin:left center}
.line-red{background:#ff2a3c;box-shadow:0 0 22px #ff2a3c,0 0 52px rgba(255,42,60,.7)}
.packet{position:absolute;width:64px;height:46px;border-radius:10px;background:#eafffb;border:4px solid #19f5d2;
 box-shadow:0 0 28px #19f5d2;z-index:30}
.packet.red{border-color:#ff2a3c;background:#ffe9eb;box-shadow:0 0 28px #ff2a3c}
.warntag{position:absolute;font-family:SansB;font-size:40px;color:#ff8b96;border:3px solid #ff2a3c;border-radius:16px;
 padding:14px 26px;background:rgba(90,0,12,.5);box-shadow:0 0 26px rgba(255,42,60,.6);white-space:nowrap}
.glasscard{position:absolute;left:110px;width:860px;border-radius:34px;padding:44px 48px;
 background:rgba(4,22,40,.78);border:3px solid rgba(61,242,255,.5);
 box-shadow:0 0 40px rgba(0,180,255,.30),inset 0 0 40px rgba(0,120,200,.15)}
.glasscard.red{border-color:rgba(255,42,60,.75);box-shadow:0 0 40px rgba(255,42,60,.4)}
.row{display:flex;align-items:center;gap:28px;font-family:SansB;font-size:52px;color:#eaf9ff;padding:20px 0}
.row .ic{font-size:64px;filter:drop-shadow(0 0 16px rgba(0,229,255,.8))}
.check{width:64px;height:64px;border-radius:50%;border:4px solid #19f5d2;color:#19f5d2;font-size:44px;
 display:flex;align-items:center;justify-content:center;box-shadow:0 0 22px rgba(25,245,210,.6);flex:none}
#footer{position:absolute;left:0;right:0;top:1620px;text-align:center;font-family:SansB;font-size:36px;letter-spacing:4px;color:#6fd8f2;z-index:55;text-shadow:0 0 14px rgba(0,200,255,.6)}
.netdot{position:absolute;border-radius:50%;background:#bdf4ff;box-shadow:0 0 18px #00d5ff,0 0 40px rgba(0,180,255,.6)}
"""

def phone_html(pid, label, alert=True):
    a = '<div class="alertbox">⚠️ REAL IP LEAK<br>DETECTED!</div>' if alert else ''
    return (f'<div class="phone" id="{pid}"><div class="screen"><div class="notch"></div>'
            f'<div class="shield">🛡️</div><div class="phonelabel">{label}</div>{a}</div></div>')

def server_html(sid, label, x, y):
    slots = ''.join('<div class="slot"><i></i></div>' for _ in range(3))
    return (f'<div class="server" id="{sid}" style="left:{x}px;top:{y}px">'
            f'<div class="box">{slots}</div><div class="nodelabel">{label}</div></div>')

def browser_html(bid, x, y):
    lines = ''.join('<div class="line"></div>' for _ in range(4))
    return (f'<div class="browser" id="{bid}" style="left:{x}px;top:{y}px"><div class="win">'
            f'<div class="bar"><i style="background:#ff5f57"></i><i style="background:#febc2e"></i>'
            f'<i style="background:#28c840"></i></div>{lines}</div>'
            f'<div class="nodelabel">WEBSITE</div></div>')

def build_html(durs):
    starts, t = [], 0.0
    for d in durs:
        starts.append(t); t += d + 0.25
    total = t + 0.6
    # scene spans: group consecutive sentences by scene id
    spans = []
    for i, (_, _, sc) in enumerate(S):
        end = starts[i] + durs[i] + 0.25
        if spans and spans[-1][0] == sc:
            spans[-1][2] = end; spans[-1][3].append(i)
        else:
            spans.append([sc, starts[i], end, [i]])
    spans[-1][2] = total

    particles = ''.join(
        f'<div class="particle" id="p{i}" style="left:{(i*173)%1040+20}px;top:{(i*311)%1500+80}px;'
        f'width:{5+(i%3)*4}px;height:{5+(i%3)*4}px;opacity:.55"></div>' for i in range(26))

    caps = {}
    for i, (_, cap, _) in enumerate(S):
        caps[i] = f'<div class="caption" id="cap{i}"><span>{cap}</span></div>'

    scene_html = {}
    # Scene 1: big phone zoom + leak alert
    scene_html[1] = (f'<div class="big" id="big1" style="position:absolute;top:230px;left:0;right:0">'
                     f'Privacy <span class="cyan">ON</span><br><span class="red">IP Leak!</span></div>'
                     + phone_html('phone1', 'PRIVATE<br>RELAY: ON').replace(
                         'class="phone"', 'class="phone" style="left:325px;top:560px;width:430px;height:860px"'))
    # Scene 2: relay chain with packet
    scene_html[2] = (
        '<div class="big" id="big2" style="position:absolute;top:250px;left:0;right:0;font-size:104px">'
        'IP <span class="cyan">Chhupa</span> Raasta</div>'
        + phone_html('phone2', 'PRIVATE<br>RELAY: ON', alert=False).replace(
            'class="phone"', 'class="phone" style="left:30px;top:640px;width:240px;height:500px"')
        + server_html('srv1', 'RELAY 1', 330, 700)
        + server_html('srv2', 'RELAY 2', 590, 640)
        + browser_html('web2', 820, 700)
        + '<div class="line-path" id="path2a" style="left:270px;top:880px;width:70px"></div>'
        + '<div class="line-path" id="path2b" style="left:540px;top:820px;width:60px"></div>'
        + '<div class="line-path" id="path2c" style="left:800px;top:820px;width:30px"></div>'
        + '<div class="packet" id="pkt2" style="left:250px;top:862px"></div>')
    # Scene 3: red leak line direct then website
    scene_html[3] = (
        '<div class="big" id="big3" style="position:absolute;top:250px;left:0;right:0;font-size:104px">'
        '<span class="red">Seedha Leak!</span></div>'
        + phone_html('phone3', 'PRIVATE<br>RELAY: ON').replace(
            'class="phone"', 'class="phone" style="left:40px;top:620px;width:280px;height:580px"')
        + browser_html('web3', 740, 680)
        + '<div class="line-path line-red" id="path3" style="left:330px;top:900px;width:420px"></div>'
        + '<div class="packet red" id="pkt3" style="left:330px;top:882px"></div>'
        + '<div class="warntag" id="warn3a" style="left:400px;top:740px">⚠️ WEBTRANSPORT</div>'
        + '<div class="warntag" id="warn3b" style="left:370px;top:1030px">⚠️ REAL IP EXPOSURE</div>')
    # Scene 4: warning cards
    scene_html[4] = (
        '<div class="glasscard" id="card4" style="top:430px">'
        '<div class="row"><span class="ic">☁️</span>iCloud Private Relay</div>'
        '<div class="row"><span class="ic">🛣️</span>WebTransport Raasta</div></div>'
        '<div class="glasscard red" id="card4b" style="top:820px">'
        '<div class="row" style="color:#ff8b96"><span class="ic">⚠️</span>Real IP Exposure</div>'
        '<div class="row"><span class="ic">🔐</span>Password Safe Hai</div></div>')
    # Scene 5: checklist
    scene_html[5] = (
        '<div class="big" id="big5" style="position:absolute;top:300px;left:0;right:0;font-size:104px">'
        'Ab <span class="cyan">Kya Karo?</span></div>'
        '<div class="glasscard" id="card5" style="top:560px">'
        '<div class="row"><span class="check">✓</span>iOS Version Check Karo</div>'
        '<div class="row"><span class="check">✓</span>Private Relay Setting Dekho</div>'
        '<div class="row"><span class="check">✓</span>Patch Aate Hi Update Karo</div></div>')
    # Scene 6: outro network + brand
    dots = ''.join(f'<div class="netdot" id="nd{i}" style="left:{(i*197)%980+40}px;'
                   f'top:{380+(i*263)%760}px;width:16px;height:16px"></div>' for i in range(16))
    scene_html[6] = (dots +
        '<div class="big" id="big6" style="position:absolute;top:760px;left:0;right:0;font-size:112px">'
        '<span class="cyan">AIVI DARKNET</span></div>'
        '<div id="sub6" style="position:absolute;top:920px;left:0;right:0;text-align:center;'
        'font-family:SansB;font-size:46px;color:#dff6ff;letter-spacing:2px">'
        'Cyber Security, Aasan Bhasha Mein</div>'
        '<div id="sub6b" style="position:absolute;top:1010px;left:0;right:0;text-align:center;'
        'font-family:SansB;font-size:42px;color:#ffe93c">Subscribe Karo 🔔</div>')

    sections = []
    for sc, st, en, idxs in spans:
        caphtml = ''.join(caps[i] for i in idxs)
        sections.append(
            f'<section class="scene clip" id="sc{sc}" data-start="{st:.2f}" '
            f'data-duration="{en-st:.2f}" data-track-index="0">{scene_html[sc]}{caphtml}</section>')

    js = [f'window.__timelines=window.__timelines||{{}};'
          f'const tl=gsap.timeline({{paused:true}});'
          f'tl.fromTo("#progress",{{scaleX:0}},{{scaleX:1,duration:{total:.2f},ease:"none"}},0);'
          f'tl.to("#floor",{{backgroundPosition:"0px 0px, 0px 900px",duration:{total:.2f},ease:"none"}},0);']
    for i in range(26):
        js.append(f'tl.to("#p{i}",{{y:-{120+(i%5)*60},opacity:.15,duration:{6+(i%4)*2},'
                  f'yoyo:true,repeat:12,ease:"sine.inOut"}},0);')
    for sc, st, en, idxs in spans:
        js.append(f'tl.fromTo("#sc{sc}",{{opacity:0,filter:"blur(16px)",scale:1.06}},'
                  f'{{opacity:1,filter:"blur(0px)",scale:1,duration:.5,ease:"power2.out"}},{st:.2f});')
        if en < total - 0.01:
            js.append(f'tl.to("#sc{sc}",{{opacity:0,filter:"blur(12px)",scale:.96,duration:.4,'
                      f'ease:"power2.in"}},{en-0.4:.2f});')
        for i in idxs:
            js.append(f'tl.fromTo("#cap{i}",{{y:60,opacity:0}},{{y:0,opacity:1,duration:.45,'
                      f'ease:"back.out(1.8)"}},{starts[i]+0.1:.2f});')
            js.append(f'tl.to("#cap{i}",{{opacity:0,duration:.25}},'
                      f'{starts[i]+durs[i]-0.05:.2f});')
    s = {sc: (st, en) for sc, st, en, _ in spans}
    # Scene 1 motion: headline slam, phone rise + slow zoom, alert pulse
    st = s[1][0]
    js += [f'tl.fromTo("#big1",{{y:-90,opacity:0,scale:.8}},{{y:0,opacity:1,scale:1,duration:.6,ease:"back.out(1.7)"}},{st+0.05:.2f});',
           f'tl.fromTo("#phone1",{{y:340,opacity:0,rotateY:-32}},{{y:0,opacity:1,rotateY:-14,duration:.9,ease:"power3.out"}},{st+0.3:.2f});',
           f'tl.to("#phone1",{{scale:1.09,y:-26,duration:{s[1][1]-s[1][0]-1.2:.2f},ease:"sine.inOut"}},{st+1.2:.2f});']
    # Scene 2: nodes pop, packet travels phone->relay1->relay2->website twice
    st, en = s[2]; dur = en - st
    for j, nid in enumerate(['#phone2', '#srv1', '#srv2', '#web2']):
        js.append(f'tl.fromTo("{nid}",{{y:120,opacity:0,scale:.8}},{{y:0,opacity:1,scale:1,'
                  f'duration:.55,ease:"back.out(1.6)"}},{st+0.2+j*0.35:.2f});')
    js.append(f'tl.fromTo("#big2",{{y:-80,opacity:0}},{{y:0,opacity:1,duration:.55,ease:"back.out(1.7)"}},{st+0.05:.2f});')
    for k in range(2):
        t0 = st + 1.4 + k * (dur - 2.2) / 2
        seg = (dur - 2.2) / 2 / 3
        js += [f'tl.fromTo("#pkt2",{{x:0,y:0,opacity:1}},{{x:180,y:-40,duration:{seg:.2f},ease:"power1.inOut"}},{t0:.2f});',
               f'tl.to("#pkt2",{{x:430,y:-60,duration:{seg:.2f},ease:"power1.inOut"}},{t0+seg:.2f});',
               f'tl.to("#pkt2",{{x:640,y:-20,duration:{seg:.2f},ease:"power1.inOut"}},{t0+2*seg:.2f});',
               f'tl.to("#pkt2",{{opacity:0,duration:.2}},{t0+3*seg:.2f});']
    js.append(f'tl.to("#srv1,#srv2",{{y:-16,duration:1.1,yoyo:true,repeat:8,ease:"sine.inOut"}},{st+1.6:.2f});')
    # Scene 3: red line draws, packet shoots, warnings slam
    st, en = s[3]
    js += [f'tl.fromTo("#big3",{{scale:1.6,opacity:0}},{{scale:1,opacity:1,duration:.45,ease:"power4.out"}},{st+0.05:.2f});',
           f'tl.fromTo("#phone3",{{x:-160,opacity:0}},{{x:0,opacity:1,duration:.6,ease:"power3.out"}},{st+0.2:.2f});',
           f'tl.fromTo("#web3",{{x:160,opacity:0}},{{x:0,opacity:1,duration:.6,ease:"power3.out"}},{st+0.35:.2f});',
           f'tl.fromTo("#path3",{{scaleX:0}},{{scaleX:1,duration:.7,ease:"power2.inOut"}},{st+0.9:.2f});',
           f'tl.fromTo("#warn3a",{{scale:2,opacity:0,rotate:-8}},{{scale:1,opacity:1,rotate:-3,duration:.35,ease:"power4.in"}},{st+1.5:.2f});',
           f'tl.fromTo("#warn3b",{{scale:2,opacity:0,rotate:6}},{{scale:1,opacity:1,rotate:2,duration:.35,ease:"power4.in"}},{st+2.0:.2f});']
    for k in range(3):
        t0 = st + 1.7 + k * 2.2
        js += [f'tl.fromTo("#pkt3",{{x:0,opacity:1}},{{x:410,duration:.85,ease:"power2.in"}},{t0:.2f});',
               f'tl.to("#pkt3",{{opacity:0,duration:.15}},{t0+0.85:.2f});']
    js.append(f'tl.to("#warn3a,#warn3b",{{scale:1.07,duration:.5,yoyo:true,repeat:10,ease:"sine.inOut"}},{st+2.4:.2f});')
    # Scene 4/5 cards slide
    st = s[4][0]
    js += [f'tl.fromTo("#card4",{{x:-700,opacity:0}},{{x:0,opacity:1,duration:.6,ease:"power3.out"}},{st+0.15:.2f});',
           f'tl.fromTo("#card4b",{{x:700,opacity:0}},{{x:0,opacity:1,duration:.6,ease:"power3.out"}},{st+0.55:.2f});',
           f'tl.to("#card4,#card4b",{{y:-14,duration:1.2,yoyo:true,repeat:6,ease:"sine.inOut"}},{st+1.3:.2f});']
    st = s[5][0]
    js += [f'tl.fromTo("#big5",{{y:-80,opacity:0}},{{y:0,opacity:1,duration:.55,ease:"back.out(1.7)"}},{st+0.05:.2f});',
           f'tl.fromTo("#card5",{{y:220,opacity:0}},{{y:0,opacity:1,duration:.65,ease:"power3.out"}},{st+0.4:.2f});',
           f'tl.to("#card5",{{y:-14,duration:1.2,yoyo:true,repeat:6,ease:"sine.inOut"}},{st+1.2:.2f});']
    # Scene 6 outro
    st = s[6][0]
    js += [f'tl.fromTo("#big6",{{scale:.6,opacity:0}},{{scale:1,opacity:1,duration:.7,ease:"back.out(1.6)"}},{st+0.2:.2f});',
           f'tl.fromTo("#sub6",{{y:50,opacity:0}},{{y:0,opacity:1,duration:.5}},{st+0.8:.2f});',
           f'tl.fromTo("#sub6b",{{y:50,opacity:0}},{{y:0,opacity:1,duration:.5}},{st+1.3:.2f});']
    for i in range(16):
        js.append(f'tl.to("#nd{i}",{{scale:1.9,opacity:.4,duration:{0.8+(i%4)*0.3},yoyo:true,'
                  f'repeat:10,ease:"sine.inOut"}},{st:.2f});')
    js.append('window.__timelines["main"]=tl;')

    html = f"""<!doctype html>
<html lang="en" data-resolution="portrait"><head><meta charset="UTF-8"/>
<meta name="viewport" content="width=1080, height=1920"/>
<script src="https://cdn.jsdelivr.net/npm/gsap@3.15.0/dist/gsap.min.js"></script>
<style>{CSS}</style></head><body>
<div id="root" data-composition-id="main" data-start="0" data-duration="{total:.2f}" data-width="1080" data-height="1920">
<div id="floorGlow"></div><div id="floor"></div>{particles}
<div id="progress"></div><div id="badge"><i></i>AIVI DARKNET</div><div id="topic">IPHONE PRIVACY • DEMO</div>
{''.join(sections)}
<div id="footer">CYBER SECURITY • HINDI MEIN</div>
</div>
<script>{''.join(js)}</script>
</body></html>"""
    open('index.html','w').write(html)
    json.dump({'starts': starts, 'durs': durs, 'total': total}, open('timings.json','w'))
    print('html built, total', round(total,1), 's')
    return starts, total

def mix_audio(starts, total):
    # voice concat with 0.25s gaps via adelay+amix, music under, whoosh at scene starts
    inputs, filters = [], []
    for i, st in enumerate(starts):
        inputs += ['-i', f'audio/s{i+1:02d}.mp3']
        filters.append(f'[{i}:a]adelay={int(st*1000)}|{int(st*1000)}[v{i}]')
    n = len(starts)
    inputs += ['-stream_loop','-1','-i','../../assets/music/soft-pad-night.mp3']
    filters.append(f'[{n}:a]volume=0.10,atrim=0:{total:.2f}[mus]')
    whoosh_at = [starts[0]+0.2, starts[2], starts[4], starts[6]]
    for j, wt in enumerate(whoosh_at):
        inputs += ['-i','../../assets/sfx/whoosh.mp3']
        filters.append(f'[{n+1+j}:a]volume=0.35,adelay={int(wt*1000)}|{int(wt*1000)}[w{j}]')
    labels = ''.join(f'[v{i}]' for i in range(n)) + '[mus]' + ''.join(f'[w{j}]' for j in range(len(whoosh_at)))
    filters.append(f'{labels}amix=inputs={n+1+len(whoosh_at)}:normalize=0,'
                   f'loudnorm=I=-16:TP=-1.5:LRA=11,atrim=0:{total:.2f}[out]')
    cmd = ['ffmpeg','-y','-v','error'] + inputs + \
          ['-filter_complex',';'.join(filters),'-map','[out]','-c:a','aac','-b:a','160k','audio/final.m4a']
    subprocess.run(cmd, check=True)
    print('audio mixed')

if __name__ == '__main__':
    durs = make_voice()
    starts, total = build_html(durs)
    mix_audio(starts, total)
