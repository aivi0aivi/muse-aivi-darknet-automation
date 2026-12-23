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
 ("मुहर गलत हाथ में जाए तो नकली भी असली लग सकता है।","Muhar galat haath mein toh <b>nakli asli</b> lage.",10),
 ("यह पूरी सप्लाई चेन की चिंता है।","Ye <b>supply chain</b> ki chinta hai.",11),
 ("सोलह दिसंबर को रेडिस ने क्रेडेंशियल एक्सपोज़ कन्फर्म किया।","Redis ne <b>credential expose</b> confirm kiya.",12),
 ("छब्बीस कस्टमर डेटाबेस के बैकअप तक एक्सेस भी कन्फर्म हुई।","26 customer <b>backup</b> tak access confirm.",13),
 ("पैकेज से छेड़छाड़ का कन्फर्म सबूत नहीं मिला है।","Package tampering ka <b>saboot nahi</b> mila.",14),
 ("एक टोकन इतनी दूर कैसे पहुंचा?","Ek token <b>itni door</b> kaise pahuncha?",15),
 ("जवाब है, टोकन को जरूरत से ज्यादा पावर दी गई थी।","Token ko <b>zyada power</b> di gayi thi.",16),
 ("पहला नियम, टोकन का स्कोप सबसे कम रखो।","Token ka <b>scope kam</b> rakho.",17),
 ("ब्रांच प्रोटेक्शन ऑन रखो, सीधा पुश बंद करो।","<b>Branch protection</b> on rakho.",18),
 ("जरूरी रिव्यूअर रखो, एक अकाउंट अकेले न बदले।","<b>Reviewer</b> rakho, akela na badle.",19),
 ("साइनिंग की को सीआई से बाहर रखो।","Signing key <b>CI se bahar</b> rakho.",20),
 ("सीक्रेट समय-समय पर रोटेट करो।","Secret <b>rotate</b> karte raho.",21),
 ("वर्कफ़्लो फाइल बदले तो तुरंत अलर्ट आना चाहिए।","Workflow badle toh <b>alert</b> aaye.",22),
 ("इंजीनियर अकाउंट पर मजबूत एमएफए रखो।","Account par <b>mazboot MFA</b> rakho.",23),
 ("अपने गिटहब टोकन की लिस्ट आज ही देखो।","Token list <b>aaj hi</b> dekho.",24),
 ("जो टोकन काम का नहीं, उसे डिलीट कर दो।","Bekaar token <b>delete</b> karo.",25),
 ("बैकअप को भी प्रोडक्शन जितनी सुरक्षा दो।","Backup ko <b>poori suraksha</b> do.",26),
 ("पूरी जानकारी के लिए लॉन्ग वीडियो देखो।","Poori jaankari ke liye <b>long video</b> dekho.",27),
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

.chainlink{position:absolute;width:170px;height:170px;border:16px solid #3df2ff;border-radius:50%;box-shadow:0 0 40px rgba(0,200,255,.8),inset 0 0 30px rgba(0,200,255,.4);z-index:15}
.dbgrid{position:absolute;left:110px;top:460px;width:860px;display:grid;grid-template-columns:repeat(7,1fr);gap:20px;z-index:15}
.dbcell{height:105px;border-radius:20px;background:rgba(3,20,38,.9);border:4px solid rgba(61,242,255,.7);box-shadow:0 0 26px rgba(0,180,255,.45);text-align:center;font-size:56px;padding-top:18px}
.meterwrap{position:absolute;left:120px;top:760px;width:840px;height:110px;border:6px solid #ff2a3c;border-radius:60px;background:rgba(20,0,4,.85);box-shadow:0 0 44px rgba(255,42,60,.6);overflow:hidden;z-index:15}
.meterfill{height:100%;width:100%;background:linear-gradient(90deg,#ffb300,#ff2a3c);transform-origin:left center;box-shadow:0 0 40px #ff2a3c}
.playbtn{position:absolute;left:340px;top:520px;width:400px;height:400px;border-radius:50%;background:rgba(90,0,12,.75);border:10px solid #ff2a3c;box-shadow:0 0 70px rgba(255,42,60,.85);text-align:center;font-size:210px;line-height:400px;color:#fff;z-index:15}
.bigicon{position:absolute;left:0;right:0;text-align:center;z-index:15}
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

    # ---- scenes 10-27 (Boss-approved demo level) ----
    sh[10]=('<div class="big" id="big10" style="position:absolute;top:225px;left:0;right:0;font-size:104px">Nakli Bhi <span class="red">Asli Lage!</span></div>'
      '<div class="appcard" id="pkg10a" style="left:110px;top:560px"><div class="ic">📦</div><div class="lb">ASLI</div><div class="st">signed ✓</div></div>'
      '<div class="appcard" id="pkg10b" style="left:600px;top:560px"><div class="ic">📦</div><div class="lb">NAKLI</div><div class="st">signed ✓</div></div>'
      '<div class="linepath" id="line10" style="left:390px;top:700px;width:290px"></div>'
      '<div class="packet" id="pkt10" style="left:390px;top:678px"></div>'
      '<div class="warntag" id="warn10" style="left:300px;top:1030px">⚠️ MUHAR KA KHEL</div>')
    links=''.join(f'<div class="chainlink" id="link{j}" style="left:{60+j*185}px;top:640px"></div>' for j in range(5))
    sh[11]=('<div class="big" id="big11" style="position:absolute;top:225px;left:0;right:0;font-size:104px">Supply Chain <span class="red">Khatra</span></div>'
      + links
      + '<div class="packet" id="pkt11" style="left:110px;top:590px"></div>'
      + '<div class="warntag" id="warn11" style="left:270px;top:960px">⛓️ EK KADI = SAB KHATRE MEIN</div>')
    sh[12]=('<div class="big" id="big12" style="position:absolute;top:225px;left:0;right:0;font-size:104px">Redis Ne <span class="red">Confirm!</span></div>'
      '<div class="term" id="term12" style="left:120px;top:470px;width:840px;height:500px"><div class="termbar"><i style="background:#ff5f57"></i><i style="background:#febc2e"></i><i style="background:#28c840"></i></div>'
      f'<div class="codewrap"><div class="code" id="code12">{code_lines(13,21)}</div><div class="scan" id="scan12"></div></div></div>'
      '<div class="warntag" id="warn12" style="left:270px;top:1100px">📅 16 DEC • EXPOSE CONFIRM</div>')
    cells=''.join(f'<div class="dbcell" id="db{j}">🗄️</div>' for j in range(26))
    sh[13]=('<div class="big" id="big13" style="position:absolute;top:225px;left:0;right:0;font-size:104px">26 Backup <span class="red">Access!</span></div>'
      f'<div class="dbgrid">{cells}</div>'
      '<div class="countbig" id="count13" style="top:1020px;font-size:110px">0 BACKUP</div>')
    sh[14]=('<div class="big" id="big14" style="position:absolute;top:225px;left:0;right:0;font-size:104px">Saboot <span class="cyan">Nahi Mila</span></div>'
      '<div class="appcard" id="pkg14" style="left:170px;top:560px;width:270px"><div class="ic">📦</div><div class="lb">PACKAGE</div><div class="st">jaanch jaari</div></div>'
      '<div class="bigicon" id="mag14" style="left:640px;right:auto;width:340px;top:540px;font-size:210px;z-index:25">🔍</div>'
      '<div class="warntag" id="warn14" style="left:280px;top:1000px">❓ TAMPERING CONFIRM NAHI</div>')
    sh[15]=('<div class="big" id="big15" style="position:absolute;top:225px;left:0;right:0;font-size:104px">Itni Door <span class="red">Kaise?</span></div>'
      '<div class="appcard" id="tok15" style="left:70px;top:600px;width:250px;height:280px"><div class="ic">🎫</div><div class="lb">TOKEN</div></div>'
      '<div class="appcard" id="key15" style="left:760px;top:600px;width:250px;height:280px"><div class="ic">🔑</div><div class="lb">KEY</div></div>'
      '<div class="linepath" id="line15" style="left:330px;top:730px;width:420px"></div>'
      '<div class="packet" id="pkt15" style="left:330px;top:708px"></div>')
    sh[16]=('<div class="big" id="big16" style="position:absolute;top:225px;left:0;right:0;font-size:104px">Zyada <span class="red">Power!</span></div>'
      '<div class="bigicon" id="tok16" style="left:290px;right:auto;width:500px;top:430px;font-size:210px">🎫</div>'
      '<div class="meterwrap"><div class="meterfill" id="meter16"></div></div>'
      '<div class="warntag" id="warn16" style="left:320px;top:960px">⚡ FULL ACCESS</div>')
    sh[17]=('<div class="big" id="big17" style="position:absolute;top:225px;left:0;right:0;font-size:104px">Scope <span class="cyan">Kam Rakho</span></div>'
      '<div class="ring" id="ring17" style="border-color:rgba(61,242,255,.9);box-shadow:0 0 60px rgba(0,200,255,.7),inset 0 0 60px rgba(0,200,255,.35)"></div>'
      '<div class="keybig" id="tok17" style="font-size:250px;top:540px">🎫</div>'
      '<div class="warntag" id="warn17" style="left:300px;top:1010px">✅ SIRF EK REPO</div>')
    sh[18]=('<div class="big" id="big18" style="position:absolute;top:225px;left:0;right:0;font-size:104px">Branch <span class="cyan">Protection</span></div>'
      '<div class="linepath" id="br18a" style="left:140px;top:760px;width:800px;background:#3df2ff;box-shadow:0 0 22px #00c8ff"></div>'
      '<div class="linepath" id="br18b" style="left:340px;top:760px;width:420px;transform:rotate(-32deg);background:#3df2ff;box-shadow:0 0 22px #00c8ff"></div>'
      '<div class="bigicon" id="lock18" style="top:470px;font-size:260px">🔒</div>'
      '<div class="warntag" id="warn18" style="left:300px;top:980px">🚫 SEEDHA PUSH BAND</div>')
    sh[19]=('<div class="big" id="big19" style="position:absolute;top:225px;left:0;right:0;font-size:104px">Reviewer <span class="cyan">Rakho</span></div>'
      '<div class="appcard" id="eye19a" style="left:150px;top:520px"><div class="ic">👀</div><div class="lb">REVIEW 1</div></div>'
      '<div class="appcard" id="eye19b" style="left:660px;top:520px"><div class="ic">👀</div><div class="lb">REVIEW 2</div></div>'
      '<div class="packet" id="pkt19" style="left:430px;top:640px"></div>'
      '<div class="warntag" id="warn19" style="left:300px;top:970px">✅ AKELA NA BADLE</div>')
    sh[20]=('<div class="big" id="big20" style="position:absolute;top:225px;left:0;right:0;font-size:104px">Key CI Se <span class="cyan">Bahar</span></div>'
      '<div class="appcard" id="vault20" style="left:640px;top:540px;width:330px;height:360px"><div class="ic">🏦</div><div class="lb">VAULT</div></div>'
      '<div class="bigicon" id="key20" style="left:80px;right:auto;width:260px;top:640px;font-size:200px;z-index:25">🔑</div>'
      '<div class="warntag" id="warn20" style="left:300px;top:1010px">✅ ALAG SURAKSHIT</div>')
    sh[21]=('<div class="big" id="big21" style="position:absolute;top:225px;left:0;right:0;font-size:104px">Secret <span class="cyan">Rotate Karo</span></div>'
      '<div class="ring" id="ring21" style="border-color:rgba(61,242,255,.9);box-shadow:0 0 60px rgba(0,200,255,.7),inset 0 0 60px rgba(0,200,255,.35)"></div>'
      '<div class="keybig" id="key21" style="font-size:230px;top:500px">🔑</div>'
      '<div class="warntag" id="warn21" style="left:310px;top:1010px">🔄 PURANI BADLO</div>')
    sh[22]=('<div class="big" id="big22" style="position:absolute;top:225px;left:0;right:0;font-size:104px">Alert <span class="red">Aana Chahiye</span></div>'
      '<div class="appcard" id="file22" style="left:110px;top:560px"><div class="ic">📄</div><div class="lb">WORKFLOW</div><div class="st">badla!</div></div>'
      '<div class="bigicon" id="bell22" style="top:540px;font-size:250px;left:620px;right:auto;width:340px">🔔</div>'
      '<div class="warntag" id="warn22" style="left:320px;top:1000px">🚨 TURANT ALERT</div>')
    sh[23]=('<div class="big" id="big23" style="position:absolute;top:225px;left:0;right:0;font-size:104px">Mazboot <span class="cyan">MFA</span></div>'
      '<div class="shield" id="shield23" style="left:140px;right:140px;top:390px;font-size:290px">🛡️</div>'
      '<div class="glass" id="card23" style="top:860px"><div class="row"><span class="check">✓</span>Password</div>'
      '<div class="row"><span class="check">✓</span>Phone Approval</div></div>')
    sh[24]=('<div class="big" id="big24" style="position:absolute;top:225px;left:0;right:0;font-size:104px">Token List <span class="cyan">Dekho</span></div>'
      '<div class="term" id="term24" style="left:120px;top:470px;width:840px;height:540px"><div class="termbar"><i style="background:#ff5f57"></i><i style="background:#febc2e"></i><i style="background:#28c840"></i></div>'
      f'<div class="codewrap"><div class="code" id="code24">{code_lines(11,31)}</div><div class="scan" id="scan24"></div></div></div>'
      '<div class="warntag" id="warn24" style="left:320px;top:1150px">📋 AAJ HI CHECK</div>')
    sh[25]=('<div class="big" id="big25" style="position:absolute;top:225px;left:0;right:0;font-size:104px">Bekaar Token <span class="cyan">Delete</span></div>'
      '<div class="appcard" id="tok25" style="left:110px;top:560px"><div class="ic" style="font-size:72px;line-height:1">🎫</div><div class="lb" style="margin-top:64px">TOKEN</div></div>'
      '<div class="bigicon" id="trash25" style="top:550px;font-size:260px;left:650px;right:auto;width:340px">🗑️</div>'
      '<div class="warntag" id="warn25" style="left:330px;top:1000px">✅ DELETE KARO</div>')
    sh[26]=('<div class="big" id="big26" style="position:absolute;top:225px;left:0;right:0;font-size:104px">Backup Ko <span class="cyan">Suraksha</span></div>'
      '<div class="shield" id="shield26" style="left:140px;right:140px;top:390px;font-size:290px">🛡️</div>'
      '<div class="glass" id="card26" style="top:860px"><div class="row"><span class="check">✓</span>Backup = Production</div>'
      '<div class="row"><span class="check">✓</span>Access Band Rakho</div></div>')
    sh[27]=('<div class="big" id="big27" style="position:absolute;top:225px;left:0;right:0;font-size:104px">Long Video <span class="cyan">Dekho</span></div>'
      '<div class="playbtn" id="play27">▶</div>'
      '<div class="warntag" id="warn27" style="left:290px;top:1030px">🔴 AIVI DARKNET</div>')
    bg={1:'redbg',2:'redbg',3:'bluebg',4:'bluebg',5:'redbg',6:'redbg',7:'bluebg',8:'redbg',9:'bluebg',10:'redbg',11:'redbg',12:'redbg',13:'redbg',14:'bluebg',15:'redbg',16:'redbg',17:'bluebg',18:'bluebg',19:'bluebg',20:'bluebg',21:'bluebg',22:'redbg',23:'bluebg',24:'bluebg',25:'bluebg',26:'bluebg',27:'bluebg'}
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

    st,en=T(9)
    js+=[f'tl.fromTo("#pkg10a",{{x:-260,opacity:0}},{{x:0,opacity:1,duration:.55,ease:"back.out(1.5)"}},{st+0.3:.2f});',
         f'tl.fromTo("#pkg10b",{{x:260,opacity:0}},{{x:0,opacity:1,duration:.55,ease:"back.out(1.5)"}},{st+0.55:.2f});',
         f'tl.fromTo("#line10",{{scaleX:0}},{{scaleX:1,duration:.8,ease:"power2.out"}},{st+1.1:.2f});',
         f'tl.fromTo("#pkt10",{{x:0,opacity:1}},{{x:230,duration:.9,ease:"power2.inOut",yoyo:true,repeat:5}},{st+1.3:.2f});',
         f'tl.fromTo("#warn10",{{scale:2.2,opacity:0,rotate:-8}},{{scale:1,opacity:1,rotate:-3,duration:.35,ease:"power4.in"}},{st+1.8:.2f});',
         f'tl.to("#pkg10a,#pkg10b",{{y:-16,duration:.9,yoyo:true,repeat:6,ease:"sine.inOut",stagger:.2}},{st+1.4:.2f});']
    st,en=T(10)
    for j in range(5):
        js.append(f'tl.fromTo("#link{j}",{{scale:.4,opacity:0}},{{scale:1,opacity:1,duration:.45,ease:"back.out(1.7)"}},{st+0.3+j*0.28:.2f});')
        js.append(f'tl.to("#link{j}",{{y:-24,scale:1.12,duration:.7,yoyo:true,repeat:8,ease:"sine.inOut"}},{st+1.2+j*0.28:.2f});')
    js+=[f'tl.fromTo("#pkt11",{{x:0,opacity:1}},{{x:740,duration:2.0,ease:"power2.inOut",yoyo:true,repeat:3}},{st+1.4:.2f});',
         f'tl.fromTo("#warn11",{{scale:2,opacity:0}},{{scale:1,opacity:1,duration:.35,ease:"power4.in"}},{st+2.0:.2f});']
    st,en=T(11)
    js+=[f'tl.fromTo("#term12",{{y:120,opacity:1,rotateX:8}},{{y:0,opacity:1,rotateX:0,duration:.8,ease:"power3.out"}},{st+0.25:.2f});',
         f'tl.fromTo("#code12",{{y:0}},{{y:-120,duration:{max(en-st-0.4,1):.2f},ease:"none"}},{st+0.4:.2f});',
         f'tl.fromTo("#scan12",{{y:-90}},{{y:500,duration:1.3,yoyo:true,repeat:6,ease:"sine.inOut"}},{st+0.5:.2f});',
         f'tl.fromTo("#warn12",{{scale:2.2,opacity:0,rotate:8}},{{scale:1,opacity:1,rotate:3,duration:.35,ease:"power4.in"}},{st+1.7:.2f});',
         f'tl.to("#warn12",{{scale:1.08,duration:.4,yoyo:true,repeat:8,ease:"sine.inOut"}},{st+2.2:.2f});']
    st,en=T(12)
    for j in range(26):
        js.append(f'tl.fromTo("#db{j}",{{scale:.3,opacity:0}},{{scale:1,opacity:1,duration:.35,ease:"back.out(1.8)"}},{st+0.25+j*0.09:.2f});')
    js+=[f'const cnt13={{v:0}};tl.to(cnt13,{{v:26,duration:{max(en-st-1.0,1):.2f},ease:"power2.out",onUpdate:()=>{{document.getElementById("count13").textContent=Math.round(cnt13.v)+" BACKUP";}}}},{st+0.5:.2f});',
         f'tl.to("#db3,#db11,#db19",{{scale:1.18,rotate:-4,duration:.5,yoyo:true,repeat:8,ease:"sine.inOut",stagger:.2}},{st+2.2:.2f});']
    st,en=T(13)
    js+=[f'tl.fromTo("#pkg14",{{y:70,opacity:1,scale:.9}},{{y:0,opacity:1,scale:1,duration:.6,ease:"back.out(1.5)"}},{st+0.3:.2f});',
         f'tl.fromTo("#mag14",{{x:60,y:-40,opacity:1}},{{x:0,y:0,opacity:1,duration:.7,ease:"power3.out"}},{st+0.7:.2f});',
         f'tl.to("#mag14",{{x:-70,y:110,duration:1.2,yoyo:true,repeat:5,ease:"sine.inOut"}},{st+1.6:.2f});',
         f'tl.fromTo("#warn14",{{scale:2,opacity:0}},{{scale:1,opacity:1,duration:.35,ease:"power4.in"}},{st+1.9:.2f});']
    st,en=T(14)
    js+=[f'tl.fromTo("#tok15",{{x:-280,opacity:0}},{{x:0,opacity:1,duration:.55,ease:"back.out(1.5)"}},{st+0.3:.2f});',
         f'tl.fromTo("#key15",{{x:280,opacity:0}},{{x:0,opacity:1,duration:.55,ease:"back.out(1.5)"}},{st+0.55:.2f});',
         f'tl.fromTo("#line15",{{scaleX:0}},{{scaleX:1,duration:1.0,ease:"power2.out"}},{st+1.1:.2f});',
         f'tl.fromTo("#pkt15",{{x:0,opacity:1}},{{x:360,duration:1.1,ease:"power2.inOut",yoyo:true,repeat:5}},{st+1.4:.2f});']
    st,en=T(15)
    js+=[f'tl.fromTo("#tok16",{{scale:.5,opacity:0,rotate:-16}},{{scale:1,opacity:1,rotate:0,duration:.6,ease:"back.out(1.7)"}},{st+0.3:.2f});',
         f'tl.to("#tok16",{{y:-24,rotate:7,duration:.9,yoyo:true,repeat:6,ease:"sine.inOut"}},{st+1.0:.2f});',
         f'tl.fromTo("#meter16",{{scaleX:0.08}},{{scaleX:1,duration:1.6,ease:"power3.out"}},{st+0.8:.2f});',
         f'tl.to("#meter16",{{scaleX:0.82,duration:.6,yoyo:true,repeat:6,ease:"sine.inOut"}},{st+2.6:.2f});',
         f'tl.fromTo("#warn16",{{scale:2.2,opacity:0,rotate:-8}},{{scale:1,opacity:1,rotate:-3,duration:.35,ease:"power4.in"}},{st+1.9:.2f});']
    st,en=T(16)
    js+=[f'tl.fromTo("#tok17",{{scale:.6,opacity:0}},{{scale:1,opacity:1,duration:.55,ease:"back.out(1.6)"}},{st+0.3:.2f});',
         f'tl.fromTo("#ring17",{{scale:1.5,opacity:.4}},{{scale:.82,opacity:1,duration:1.5,ease:"power3.inOut"}},{st+0.7:.2f});',
         f'tl.to("#ring17",{{scale:.95,duration:.8,yoyo:true,repeat:6,ease:"sine.inOut"}},{st+2.4:.2f});',
         f'tl.to("#tok17",{{y:-20,duration:.9,yoyo:true,repeat:6,ease:"sine.inOut"}},{st+1.2:.2f});',
         f'tl.fromTo("#warn17",{{scale:2,opacity:0}},{{scale:1,opacity:1,duration:.35,ease:"power4.in"}},{st+1.8:.2f});']
    st,en=T(17)
    js+=[f'tl.fromTo("#lock18",{{scale:.45,opacity:0,rotate:-20}},{{scale:1,opacity:1,rotate:0,duration:.6,ease:"back.out(1.7)"}},{st+0.3:.2f});',
         f'tl.to("#lock18",{{y:-22,rotate:5,duration:.9,yoyo:true,repeat:6,ease:"sine.inOut"}},{st+1.1:.2f});',
         f'tl.fromTo("#br18a",{{scaleX:0}},{{scaleX:1,duration:.9,ease:"power2.out"}},{st+0.8:.2f});',
         f'tl.fromTo("#br18b",{{scaleX:0}},{{scaleX:1,duration:.9,ease:"power2.out"}},{st+1.2:.2f});',
         f'tl.fromTo("#warn18",{{scale:2.2,opacity:0,rotate:8}},{{scale:1,opacity:1,rotate:3,duration:.35,ease:"power4.in"}},{st+1.9:.2f});']
    st,en=T(18)
    js+=[f'tl.fromTo("#eye19a",{{x:-280,opacity:0}},{{x:0,opacity:1,duration:.55,ease:"back.out(1.5)"}},{st+0.3:.2f});',
         f'tl.fromTo("#eye19b",{{x:280,opacity:0}},{{x:0,opacity:1,duration:.55,ease:"back.out(1.5)"}},{st+0.6:.2f});',
         f'tl.to("#eye19a,#eye19b",{{y:-18,scale:1.05,duration:.85,yoyo:true,repeat:6,ease:"sine.inOut",stagger:.25}},{st+1.4:.2f});',
         f'tl.fromTo("#pkt19",{{x:-190,opacity:1}},{{x:190,duration:1.0,ease:"power2.inOut",yoyo:true,repeat:5}},{st+1.5:.2f});',
         f'tl.fromTo("#warn19",{{scale:2,opacity:0}},{{scale:1,opacity:1,duration:.35,ease:"power4.in"}},{st+2.0:.2f});']
    st,en=T(19)
    js+=[f'tl.fromTo("#vault20",{{x:120,opacity:1}},{{x:0,opacity:1,duration:.6,ease:"back.out(1.4)"}},{st+0.3:.2f});',
         f'tl.fromTo("#key20",{{x:-40,y:-40,opacity:1,rotate:-24}},{{x:270,y:0,opacity:1,rotate:0,duration:1.1,ease:"power3.inOut"}},{st+0.8:.2f});',
         f'tl.to("#key20",{{scale:.72,y:30,duration:.7,ease:"power2.inOut",yoyo:true,repeat:3}},{st+2.2:.2f});',
         f'tl.fromTo("#warn20",{{scale:2,opacity:0}},{{scale:1,opacity:1,duration:.35,ease:"power4.in"}},{st+2.0:.2f});']
    st,en=T(20)
    js+=[f'tl.fromTo("#key21",{{scale:.7,opacity:1,rotate:-30}},{{scale:1,opacity:1,rotate:0,duration:.6,ease:"back.out(1.6)"}},{st+0.3:.2f});',
         f'tl.to("#key21",{{rotate:360,duration:2.2,ease:"power2.inOut",repeat:2}},{st+1.0:.2f});',
         f'tl.fromTo("#ring21",{{scale:.7,opacity:0,rotate:0}},{{scale:1.1,opacity:1,rotate:180,duration:1.6,ease:"sine.inOut",yoyo:true,repeat:3}},{st+0.7:.2f});',
         f'tl.fromTo("#warn21",{{scale:2,opacity:0}},{{scale:1,opacity:1,duration:.35,ease:"power4.in"}},{st+1.9:.2f});']
    st,en=T(21)
    js+=[f'tl.fromTo("#file22",{{x:-90,opacity:1,rotate:-6}},{{x:0,opacity:1,rotate:0,duration:.55,ease:"back.out(1.5)"}},{st+0.3:.2f});',
         f'tl.fromTo("#bell22",{{scale:.65,opacity:1}},{{scale:1,opacity:1,duration:.55,ease:"back.out(1.8)"}},{st+0.7:.2f});',
         f'tl.to("#bell22",{{rotate:22,duration:.28,yoyo:true,repeat:12,ease:"sine.inOut"}},{st+1.4:.2f});',
         f'tl.to("#file22",{{y:-18,duration:.8,yoyo:true,repeat:6,ease:"sine.inOut"}},{st+1.2:.2f});',
         f'tl.fromTo("#warn22",{{scale:2.2,opacity:0,rotate:-8}},{{scale:1,opacity:1,rotate:-3,duration:.35,ease:"power4.in"}},{st+1.8:.2f});']
    st,en=T(22)
    js+=[f'tl.fromTo("#shield23",{{scale:.6,opacity:1,rotate:-10}},{{scale:1,opacity:1,rotate:0,duration:.7,ease:"back.out(1.6)"}},{st+0.3:.2f});',
         f'tl.to("#shield23",{{y:-24,scale:1.06,duration:1.0,yoyo:true,repeat:6,ease:"sine.inOut"}},{st+1.1:.2f});',
         f'tl.fromTo("#card23",{{y:240,opacity:0}},{{y:0,opacity:1,duration:.65,ease:"power3.out"}},{st+0.85:.2f});',
         f'tl.to("#card23",{{y:-12,duration:1.1,yoyo:true,repeat:6,ease:"sine.inOut"}},{st+1.7:.2f});']
    st,en=T(23)
    js+=[f'tl.fromTo("#term24",{{y:120,opacity:1,rotateX:8}},{{y:0,opacity:1,rotateX:0,duration:.8,ease:"power3.out"}},{st+0.25:.2f});',
         f'tl.fromTo("#code24",{{y:0}},{{y:-140,duration:{max(en-st-0.4,1):.2f},ease:"none"}},{st+0.4:.2f});',
         f'tl.fromTo("#scan24",{{y:-90}},{{y:540,duration:1.3,yoyo:true,repeat:6,ease:"sine.inOut"}},{st+0.5:.2f});',
         f'tl.fromTo("#warn24",{{scale:2,opacity:0,rotate:8}},{{scale:1,opacity:1,rotate:3,duration:.35,ease:"power4.in"}},{st+1.8:.2f});']
    st,en=T(24)
    js+=[f'tl.fromTo("#tok25",{{x:-80,opacity:1}},{{x:0,opacity:1,duration:.55,ease:"back.out(1.5)"}},{st+0.3:.2f});',
         f'tl.fromTo("#trash25",{{scale:.7,opacity:1}},{{scale:1,opacity:1,duration:.55,ease:"back.out(1.7)"}},{st+0.6:.2f});',
         f'tl.to("#tok25",{{x:210,y:-70,scale:.45,rotate:12,duration:1.1,ease:"power3.in"}},{st+1.5:.2f});',
         f'tl.to("#trash25",{{rotate:-8,duration:.35,yoyo:true,repeat:7,ease:"sine.inOut"}},{st+2.4:.2f});',
         f'tl.fromTo("#warn25",{{scale:2,opacity:0}},{{scale:1,opacity:1,duration:.35,ease:"power4.in"}},{st+2.2:.2f});']
    st,en=T(25)
    js+=[f'tl.fromTo("#shield26",{{scale:.6,opacity:1,rotate:10}},{{scale:1,opacity:1,rotate:0,duration:.7,ease:"back.out(1.6)"}},{st+0.3:.2f});',
         f'tl.to("#shield26",{{y:-24,scale:1.06,duration:1.0,yoyo:true,repeat:6,ease:"sine.inOut"}},{st+1.1:.2f});',
         f'tl.fromTo("#card26",{{y:240,opacity:0}},{{y:0,opacity:1,duration:.65,ease:"power3.out"}},{st+0.85:.2f});',
         f'tl.to("#card26",{{y:-12,duration:1.1,yoyo:true,repeat:6,ease:"sine.inOut"}},{st+1.7:.2f});']
    st,en=T(26)
    js+=[f'tl.fromTo("#play27",{{scale:.7,opacity:1}},{{scale:1,opacity:1,duration:.6,ease:"back.out(1.8)"}},{st+0.3:.2f});',
         f'tl.to("#play27",{{scale:1.12,duration:.7,yoyo:true,repeat:8,ease:"sine.inOut"}},{st+1.1:.2f});',
         f'tl.fromTo("#warn27",{{scale:2.2,opacity:0,rotate:-6}},{{scale:1,opacity:1,rotate:-2,duration:.35,ease:"power4.in"}},{st+1.3:.2f});',
         f'tl.to("#warn27",{{scale:1.07,duration:.45,yoyo:true,repeat:8,ease:"sine.inOut"}},{st+1.9:.2f});']
    js.append('window.__timelines["main"]=tl;')
    html=f"""<!doctype html><html lang="en" data-resolution="portrait"><head><meta charset="UTF-8"/>
<meta name="viewport" content="width=1080, height=1920"/>
<script src="https://cdn.jsdelivr.net/npm/gsap@3.15.0/dist/gsap.min.js"></script>
<style>{CSS}</style></head><body>
<div id="root" data-style="dark-neon" data-composition-id="main" data-start="0" data-duration="{total:.2f}" data-width="1080" data-height="1920">
{particles}<div id="progress"></div><div id="badge"><i></i>AIVI DARKNET</div><div id="topic">SUPPLY CHAIN</div>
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
    whoosh_at=[starts[0]+0.15,starts[2],starts[4],starts[7],starts[10],starts[14],starts[21],starts[26]]
    for j,wt in enumerate(whoosh_at):
        inputs+=['-i','../../assets/sfx/whoosh.mp3']
        filters.append(f'[{n+1+j}:a]volume=0.32,adelay={int(wt*1000)}|{int(wt*1000)}[w{j}]')
    labels=''.join(f'[v{i}]' for i in range(n))+'[mus]'+''.join(f'[w{j}]' for j in range(len(whoosh_at)))
    filters.append(f'{labels}amix=inputs={n+1+len(whoosh_at)}:normalize=0,loudnorm=I=-16:TP=-1.5:LRA=11,atrim=0:{total:.2f}[out]')
    subprocess.run(['ffmpeg','-y','-v','error']+inputs+['-filter_complex',';'.join(filters),'-map','[out]','-c:a','aac','-b:a','160k','audio/final.m4a'],check=True)
    print('audio mixed')

if __name__=='__main__':
    durs=make_voice(); starts,total=build_html(durs); mix_audio(starts,total)
