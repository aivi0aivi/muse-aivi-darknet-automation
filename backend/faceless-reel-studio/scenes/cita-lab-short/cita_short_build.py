# -*- coding: utf-8 -*-
"""CITA Lab Fake Interview Short — Style 2 Dark Neon Terminal (parent lock 23 Dec 2026:
FBI/North-Korea-linked hacker group, malware code-test = technical/hacker content).
Redis demo animation level: real motion in every scene, no static icons. Never a footer."""
import os, subprocess, json, concurrent.futures, random, shutil
HERE=os.path.dirname(os.path.abspath(__file__)); os.chdir(HERE)
VOICE='avocado_v2:vdc_31875_hi_in_0c994afa'
# (Devanagari TTS, Hinglish subtitle <b>=yellow, title, kind, warntag)
S=[
 ("फेक कंपनी, फेक इंटरव्यू!","Fake <b>company</b>, fake interview!","FAKE COMPANY, FAKE INTERVIEW!","fakeoffice+fallingsign","⚠️ NAKLI OFFICE"),
 ("कोड टेस्ट में मैलवेयर का जाल!","Code test mein <b>malware</b> ka jaal!","CODE TEST MEIN MALWARE JAAL!","laptop+rednet","🕸️ MALWARE JAAL"),
 ("एफबीआई ने चेतावनी दी है, ट्रेडरट्रेटर समूह ने नकली ब्लॉकचेन कंपनी बनाई।","FBI ne warning di, TraderTraitor ne <b>nakli company</b> banayi.","FBI WARNING","warningboard+office","🚨 FBI WARNING"),
 ("उस नकली कंपनी का नाम था सीआईटीए लैब।","Nakli company ka naam <b>CITA Lab</b> tha.","NAAM THA CITA LAB","sign+darkroom","🏢 CITA LAB"),
 ("रिपोर्ट में समूह नॉर्थ कोरिया से जुड़ा बताया गया है।","Report mein group <b>North Korea</b> se juda bataya gaya.","LINK BATAYA GAYA","map+reportzoom","❓ LINK?"),
 ("कंपनी खुद को सिंगापुर की बताती थी।","Company khud ko <b>Singapore</b> ki batati thi.","SINGAPORE KA DAWA","skylineposter+emptyroom","🎭 NAKLI POSTER"),
 ("लिंक्डइन समेत कई जॉब प्लेटफ़ॉर्म पर नौकरियों की लिस्टिंग डाली गई।","LinkedIn par <b>naukri listing</b> daali gayi.","NAUKRI LISTING JAAL","jobcards+web","💼 JOB JAAL"),
 ("निशाना ख़ास तौर पर डेवऑप्स कर्मचारी थे।","Nishana khaas taur par <b>DevOps</b> log the.","DEVOPS NISHANA","dashboard+target","🎯 DEVOPS"),
 ("डेवऑप्स वाले के पास अक्सर सर्वर की अहम पहुँच होती है।","DevOps ke paas <b>server access</b> hota hai.","SERVER ACCESS","serverrack+keys","🔑 SERVER CHAABI"),
 ("एक कर्मचारी की गलती पूरी कंपनी को भारी पड़ सकती है।","Ek galti <b>poori company</b> ko bhaari pad sakti hai.","EK GALTI, POORI COMPANY","domino+building","⚠️ EK GALTI"),
 ("इंटरव्यू सामान्य लगा, असली जाल टेस्ट में था।","Interview normal, jaal <b>test</b> mein tha.","JAAL TEST MEIN THA","table+hiddennet","🕸️ TEST JAAL"),
 ("उम्मीदवार को कोड रिव्यू टेस्ट दिया गया।","Candidate ko <b>code test</b> diya gaya.","CODE TEST DIYA GAYA","codepaper+redmark","📄 CODE TEST"),
 ("उनके गिट सर्वर से रिपॉज़िटरी क्लोन करने को कहा गया।","Unke server se <b>repo clone</b> karne ko kaha.","REPO CLONE KARO?","gitserver+packet","📦 REPO CLONE"),
 ("फिर उस कोड को चलाने को कहा गया।","Phir code <b>chalane</b> ko kaha gaya.","CODE CHALAO?","runbutton+shadow","▶️ CODE CHALAO?"),
 ("रिपोर्ट कहती है, repo चलते ही कंप्यूटर पर मैलवेयर आ गया।","Repo chalte hi <b>malware</b> aa gaya.","MALWARE AA GAYA","codelines+redspread","🦠 MALWARE"),
 ("उसके बाद क्रेडेंशियल चोरी का रास्ता खुल सकता था।","Phir <b>credential chori</b> ka raasta khul sakta tha.","CREDENTIAL CHORI?","vault+door","🔐 CREDENTIALS"),
 ("वेबसाइट और लिस्टिंग असली जैसी लग सकती है।","Website <b>asli jaisi</b> lag sakti hai.","ASLI JAISI WEBSITE","website+mask","🎭 ASLI JAISI"),
 ("प्रोफ़ाइल होना ही असली कंपनी का सबूत नहीं है।","Profile hona <b>saboot nahi</b> hai.","PROFILE = SABOOT NAHI","profilecard+emptyback","🚫 SABOOT NAHI"),
 ("ब्लूमबर्ग रिपोर्टिंग में इसे छह दशमलव तीन अरब डॉलर चोरी से जोड़ा गया।","Bloomberg reporting mein <b>$6.3B</b> se joda gaya.","$6.3B REPORTING LINK","bignumber+reporttag","📰 REPORTING LINK"),
 ("नॉर्थ कोरिया ने पीछे होने से इनकार किया है।","North Korea ne <b>inkaar</b> kiya hai.","INKAAR BHI HAI","deniedboard+question","❓ INKAAR"),
 ("नाम बदलकर यह तरीका फिर आ सकता है।","Naam badalkar ye <b>phir aa sakta</b> hai.","NAAM BADALKAR PHIR?","sign+newname","🏷️ NAYA NAAM"),
 ("पहले कंपनी का डोमेन ध्यान से जाँचिए।","Pehle company ka <b>domain</b> jaancho.","DOMAIN JAANCHO","domain+magnifier","🔍 DOMAIN CHECK"),
 ("भर्ती करने वाले को आधिकारिक चैनल से सत्यापित कीजिए।","Recruiter ko <b>official channel</b> se verify karo.","OFFICIAL CHANNEL SE VERIFY","officialcall+tick","✅ VERIFY KARO"),
 ("इंटरव्यू का कोड काम वाले लैपटॉप पर मत चलाइए।","Code <b>kaam wale laptop</b> par mat chalao.","WORK LAPTOP PAR NAHI","worklaptop+redcross","🚫 WORK LAPTOP"),
 ("अलग टेस्ट मशीन या वर्चुअल मशीन रखिए।","Alag <b>test machine</b> rakho.","ALAG TEST MACHINE","vmbox+codeinside","📦 TEST MACHINE"),
 ("गलती से चल जाए तो पहले नेट बंद कीजिए।","Chal jaye toh pehle <b>net band</b> karo.","PEHLE NET BAND","wifi+switch","📴 NET BAND"),
 ("साफ़ डिवाइस से पासवर्ड बदलिए, टीम को तुरंत बताइए।","Saaf device se <b>password badlo</b>, team ko batao.","SAAF DEVICE, TEAM KO BATAO","cleanphone+teambell","🔔 TEAM KO BATAO"),
]
def make_voice():
    os.makedirs('audio',exist_ok=True)
    def one(i):
        out=f'audio/s{i+1:02d}.mp3'
        if os.path.exists(out) and os.path.getsize(out)>3000: return i,'cached'
        r=subprocess.run(['/opt/hatch/bin/tts','speak','--voice',VOICE,'--language','hi','--speed','95','--output',os.path.abspath(out),'--text-stdin'],input=S[i][0].encode(),capture_output=True,timeout=240)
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
.keybig{position:absolute;left:140px;right:140px;top:470px;text-align:center;font-size:300px;filter:drop-shadow(0 0 55px rgba(255,42,60,.95));z-index:15}
.ring{position:absolute;left:290px;top:430px;width:500px;height:500px;border:8px solid rgba(255,42,60,.85);border-radius:50%;box-shadow:0 0 60px rgba(255,42,60,.7),inset 0 0 60px rgba(255,42,60,.35);z-index:10}
.grid3{position:absolute;left:110px;top:500px;width:860px;display:grid;grid-template-columns:repeat(3,1fr);gap:24px;z-index:15}
.cell{height:210px;border-radius:24px;background:rgba(10,0,16,.92);border:4px solid rgba(61,242,255,.75);box-shadow:0 0 34px rgba(0,180,255,.45);text-align:center;padding-top:30px}
.cell .ic{font-size:70px}.cell .lb{font-family:SansB;font-size:30px;color:#c9f4ff;margin-top:10px}
.timerbig{position:absolute;left:0;right:0;top:480px;text-align:center;font-family:Cond;font-size:250px;line-height:1;color:#fff;text-shadow:0 0 40px rgba(255,42,60,.9)}
.countbig{position:absolute;left:0;right:0;top:820px;text-align:center;font-family:Cond;font-size:130px;line-height:1;color:#ffe93c;text-shadow:0 0 36px rgba(255,220,0,.85)}
.bigicon{position:absolute;left:0;right:0;text-align:center;z-index:15}
.code span,.mcode span{display:block;overflow:hidden;white-space:nowrap}.code,.mcode{white-space:normal}
.arrow{position:absolute;font-size:80px;color:#3df2ff;text-shadow:0 0 26px rgba(0,200,255,.95);z-index:16}
.domino{position:absolute;width:110px;height:300px;border-radius:18px;background:linear-gradient(180deg,#123a5c,#04101f);border:5px solid #3df2ff;box-shadow:0 0 36px rgba(0,200,255,.6);z-index:15;transform-origin:bottom center}
.meterwrap{position:absolute;left:120px;top:830px;width:840px;height:100px;border:6px solid #ff2a3c;border-radius:60px;background:rgba(20,0,4,.85);box-shadow:0 0 44px rgba(255,42,60,.6);overflow:hidden;z-index:15}
.meterfill{height:100%;width:100%;background:linear-gradient(90deg,#ffb300,#ff2a3c);transform-origin:left center;box-shadow:0 0 40px #ff2a3c}
.playbtn{position:absolute;left:365px;top:520px;width:350px;height:350px;border-radius:50%;background:rgba(90,0,12,.8);border:10px solid #ff2a3c;box-shadow:0 0 70px rgba(255,42,60,.85);text-align:center;font-size:180px;line-height:350px;color:#fff;z-index:15}
.signboard{position:absolute;left:150px;top:500px;width:780px;height:300px;border-radius:28px;background:rgba(10,0,16,.94);border:6px solid #ff2a3c;box-shadow:0 0 60px rgba(255,42,60,.7);text-align:center;padding-top:60px;z-index:15}
.signboard .ic{font-size:104px;line-height:1.05}.signboard .lb{font-family:Cond;font-size:72px;color:#fff;letter-spacing:3px;margin-top:30px;line-height:1.05;text-shadow:0 0 26px rgba(255,42,60,.9)}
"""

def code_lines(n,seed,toks):
    random.seed(42+seed); out=[]
    for i in range(n):
        cls='dim' if i%3==0 else ('hi' if i%7==0 else '')
        out.append(f'<span class="{cls}">{random.choice(toks)}  {random.randint(100,999)}</span>')
    return ''.join(out)
def term(mid,seed,toks,top=480,h=520):
    return (f'<div class="term" id="{mid}" style="left:110px;top:{top}px;width:860px;height:{h}px">'
      '<div class="termbar"><i style="background:#ff5f57"></i><i style="background:#febc2e"></i><i style="background:#28c840"></i></div>'
      f'<div class="codewrap"><div class="code" id="{mid}code">{code_lines(9,seed,toks)}</div><div class="scan" id="{mid}scan"></div></div></div>')
def card(cid,ic,lb,st,x,y,w=330,h=340,cyan=False):
    bc='border-color:rgba(61,242,255,.85);box-shadow:0 0 40px rgba(0,200,255,.5)' if cyan else ''
    return (f'<div class="appcard" id="{cid}" style="left:{x}px;top:{y}px;width:{w}px;height:{h}px;{bc}">'
            f'<div class="ic">{ic}</div><div class="lb">{lb}</div><div class="st">{st}</div></div>')
def warn(sc):
    return f'<div class="warntag" id="warn{sc}" style="left:120px;right:120px;top:1075px;text-align:center">{S[sc-1][4]}</div>'
def big(sc,html,size=104):
    return f'<div class="big" id="big{sc}" style="position:absolute;top:225px;left:30px;right:30px;font-size:{size}px">{html}</div>'

def scenes_html():
    sh={}
    sh[1]=big(1,'Fake Company,<br><span class="red">Fake Interview!</span>',96)+card('e1a','🏢','COMPANY','board gir raha...',110,520)+card('e1b','🎤','INTERVIEW','nakli table',640,520)+'<div class="linepath" id="line1" style="left:450px;top:680px;width:180px"></div><div class="packet" id="pkt1" style="left:450px;top:658px"></div>'+warn(1)
    sh[2]=big(2,'Code Test Mein<br><span class="red">Malware Jaal!</span>',96)+term('term2',3,['$ npm test','running code test...','[WARN] unknown script','malware payload?','> postinstall hook','network call out','jaal band ho raha'],top=570,h=430)+warn(2)
    sh[3]=big(3,'FBI <span class="red">Warning</span>')+'<div class="keybig" id="e3a" style="font-size:175px;top:425px">🚨</div><div class="ring" id="ring3"></div>'+card('e3b','🏢','NAKLI OFFICE','blockchain dawa',375,725,330,265)+warn(3)
    sh[4]=big(4,'Naam Tha <span class="red">CITA Lab</span>')+'<div class="signboard" id="e4a"><div class="ic">🏢</div><div class="lb">CITA LAB</div></div><div class="bigicon" id="e4b" style="left:340px;right:auto;width:400px;top:845px;font-size:115px">🌑</div>'+warn(4)
    sh[5]=big(5,'Link <span class="red">Bataya Gaya</span>')+card('e5a','🗺️','MAP','sawal-chinh',110,540)+card('e5b','📰','REPORT','link bataya gaya',640,540)+'<div class="packet" id="pkt5" style="left:450px;top:690px"></div><div class="linepath" id="line5" style="left:450px;top:712px;width:180px"></div>'+warn(5)
    sh[6]=big(6,'Singapore Ka <span class="red">Dawa</span>')+'<div class="signboard" id="e6a" style="border-color:#3df2ff;box-shadow:0 0 60px rgba(0,200,255,.6)"><div class="ic">🌆</div><div class="lb">SINGAPORE?</div></div><div class="bigicon" id="e6b" style="left:340px;right:auto;width:400px;top:845px;font-size:115px">🪑</div>'+warn(6)
    cells=''.join(f'<div class="cell" id="job{j}"><div class="ic">💼</div><div class="lb">JOB {j+1}</div></div>' for j in range(6))
    sh[7]=big(7,'Naukri Listing <span class="red">Jaal</span>')+f'<div class="grid3">{cells}</div><div class="packet" id="pkt7" style="left:150px;top:460px"></div>'+warn(7)
    sh[8]=big(8,'DevOps <span class="red">Nishana</span>')+term('term8',8,['devops dashboard','servers: online','deploy keys ready','access: admin','[TARGET] devops','pipeline running'])+'<div class="packet" id="pkt8" style="left:140px;top:445px"></div>'+warn(8)
    sh[9]=big(9,'Server <span class="cyan">Access</span>')+card('e9a','🖥️','SERVER','rack online',110,540,330,340,True)+'<div class="keybig" id="e9b" style="left:560px;right:auto;width:380px;top:560px;font-size:230px">🔑</div>'+warn(9)
    doms=''.join(f'<div class="domino" id="dom{j}" style="left:{130+j*150}px;top:600px"></div>' for j in range(6))
    sh[10]=big(10,'Ek Galti,<br><span class="red">Poori Company</span>',96)+doms+'<div class="bigicon" id="e10b" style="left:340px;right:auto;width:400px;top:445px;font-size:105px">🏢</div>'+warn(10)
    sh[11]=big(11,'Jaal <span class="red">Test Mein</span> Tha',92)+card('e11a','🎤','INTERVIEW','normal laga',110,540)+card('e11b','🕸️','JAAL','test mein chhupa',640,540)+'<div class="packet" id="pkt11" style="left:450px;top:690px"></div>'+warn(11)
    sh[12]=big(12,'Code Test <span class="cyan">Diya Gaya</span>',92)+card('e12a','🧑‍💻','CANDIDATE','code review',110,540,330,340,True)+card('e12b','📄','CODE TEST','laal nishan',640,540)+'<div class="arrow" id="arr12" style="left:470px;top:660px">➜</div>'+warn(12)
    sh[13]=big(13,'Repo Clone <span class="red">Karo?</span>')+card('e13a','🗄️','GIT SERVER','unka server',80,560,300,320)+card('e13b','💻','LAPTOP','tumhara',700,560,300,320,True)+'<div class="linepath" id="line13" style="left:390px;top:710px;width:300px"></div><div class="packet" id="pkt13" style="left:390px;top:688px"></div>'+warn(13)
    sh[14]=big(14,'Code <span class="red">Chalao?</span>')+'<div class="playbtn" id="e14a">▶</div><div class="bigicon" id="e14b" style="top:900px;font-size:130px">👆</div>'+warn(14)
    sh[15]=big(15,'Malware <span class="red">Aa Gaya</span>')+term('term15',15,['$ run repo','installing...','[ALERT] malware','files badal rahe','network beacon','credential hunt','screen laal'])+warn(15)
    sh[16]=big(16,'Credential <span class="red">Chori?</span>')+card('e16a','🏦','VAULT','darwaza khul raha',110,540)+'<div class="keybig" id="e16b" style="left:560px;right:auto;width:380px;top:570px;font-size:220px">🔐</div>'+warn(16)
    sh[17]=big(17,'Asli Jaisi <span class="red">Website</span>')+card('e17a','🌐','WEBSITE','chamakti hui',110,540,330,340,True)+'<div class="keybig" id="e17b" style="left:560px;right:auto;width:380px;top:570px;font-size:220px">🎭</div>'+warn(17)
    sh[18]=big(18,'Profile = <span class="red">Saboot Nahi</span>',92)+card('e18a','👤','PROFILE','photo card',110,540)+card('e18b','🕳️','PEECHE','khaali hai',640,540)+'<div class="arrow" id="arr18" style="left:470px;top:660px">➜</div>'+warn(18)
    sh[19]=big(19,'<span class="red">$6.3B</span> Reporting Link',92)+'<div class="timerbig" id="e19a">$0.0B</div><div class="countbig" id="e19b" style="font-size:84px">BLOOMBERG REPORTING</div>'+warn(19)
    sh[20]=big(20,'Inkaar <span class="cyan">Bhi Hai</span>')+'<div class="signboard" id="e20a" style="border-color:#3df2ff;box-shadow:0 0 60px rgba(0,200,255,.6)"><div class="ic">🚫</div><div class="lb">INKAAR</div></div><div class="bigicon" id="e20b" style="left:340px;right:auto;width:400px;top:840px;font-size:125px">❓</div>'+warn(20)
    sh[21]=big(21,'Naam Badalkar <span class="red">Phir?</span>')+'<div class="signboard" id="e21a"><div class="ic">🏷️</div><div class="lb" id="e21name">CITA LAB</div></div><div class="bigicon" id="e21b" style="left:340px;right:auto;width:400px;top:845px;font-size:120px">🕸️</div>'+warn(21)
    sh[22]=big(22,'Domain <span class="cyan">Jaancho</span>')+'<div class="signboard" id="e22a" style="border-color:#3df2ff;box-shadow:0 0 60px rgba(0,200,255,.6)"><div class="ic">🌐</div><div class="lb" style="font-size:56px">company-domain.com</div></div><div class="bigicon" id="e22b" style="left:680px;right:auto;width:300px;top:845px;font-size:165px;z-index:25">🔍</div>'+warn(22)
    sh[23]=big(23,'Official Channel Se <span class="cyan">Verify</span>',88)+card('e23a','📞','OFFICIAL CALL','asli number',110,540,330,340,True)+'<div class="keybig" id="e23b" style="left:560px;right:auto;width:380px;top:570px;font-size:220px">✅</div>'+warn(23)
    sh[24]=big(24,'Work Laptop Par <span class="red">Nahi</span>',92)+card('e24a','💻','WORK LAPTOP','kaam ka data',110,540)+'<div class="keybig" id="e24b" style="left:560px;right:auto;width:380px;top:560px;font-size:240px">🚫</div>'+warn(24)
    sh[25]=big(25,'Alag <span class="cyan">Test Machine</span>')+card('e25a','📦','VM BOX','code andar band',110,540,330,340,True)+card('e25b','💻','ASLI LAPTOP','surakshit bahar',640,540,330,340,True)+'<div class="packet" id="pkt25" style="left:450px;top:690px"></div>'+warn(25)
    sh[26]=big(26,'Pehle <span class="red">Net Band</span>')+'<div class="keybig" id="e26a" style="font-size:260px">📶</div><div class="meterwrap"><div class="meterfill" id="meter26"></div></div>'+warn(26)
    sh[27]=big(27,'Saaf Device,<br><span class="cyan">Team Ko Batao</span>',92)+card('e27a','📱','SAAF PHONE','password badlo',110,540,330,340,True)+'<div class="keybig" id="e27b" style="left:560px;right:auto;width:380px;top:570px;font-size:220px">🔔</div>'+warn(27)
    return sh

def build_html(durs):
    starts=[];t=0.0
    for d in durs: starts.append(t);t+=d+0.25
    total=t+0.6
    sh=scenes_html()
    caps={i:f'<div class="caption" id="cap{i}"><span>{S[i][1]}</span></div>' for i in range(len(S))}
    particles=''.join(f'<div class="particle" id="p{i}" style="left:{(i*173)%1040+20}px;top:{(i*311)%1500+80}px;width:{5+(i%3)*4}px;height:{5+(i%3)*4}px;background:{"#ff5a6e" if i%2 else "#59e6ff"};box-shadow:0 0 14px {"#ff2a3c" if i%2 else "#00d5ff"};opacity:.55"></div>' for i in range(26))
    blue={9,12,20,22,23,25,27}
    sections=[]
    for i in range(len(S)):
        sc=i+1; st=starts[i]; en=st+durs[i]+0.25
        if i==len(S)-1: en=total
        bg='bluebg' if sc in blue else 'redbg'
        sections.append(f'<section class="scene clip {bg}" id="sc{sc}" data-start="{st:.2f}" data-duration="{en-st:.2f}" data-track-index="0"><div class="visual" style="position:absolute;inset:0">{sh[sc]}</div>{caps[i]}</section>')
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
        js.append(f'tl.fromTo("#warn{sc}",{{scale:2.1,opacity:0,rotate:-6}},{{scale:1,opacity:1,rotate:-2,duration:.35,ease:"power4.in"}},{st+1.15:.2f});')
        js.append(f'tl.to("#warn{sc}",{{scale:1.06,duration:.45,yoyo:true,repeat:8,ease:"sine.inOut"}},{st+1.65:.2f});')
    def T(i): return starts[i],starts[i]+durs[i]
    # generic card/icon entrances + continuous bob (every scene motion)
    for sc in [1,5,9,11,12,13,16,17,18,23,24,25,27]:
        st,en=T(sc-1)
        js+=[f'tl.fromTo("#e{sc}a",{{x:-110,opacity:.45,rotate:-6}},{{x:0,opacity:1,rotate:0,duration:.55,ease:"back.out(1.5)"}},{st+0.05:.2f});',
             f'tl.fromTo("#e{sc}b",{{x:110,opacity:.45,rotate:6}},{{x:0,opacity:1,rotate:0,duration:.55,ease:"back.out(1.5)"}},{st+0.18:.2f});',
             f'tl.to("#e{sc}a,#e{sc}b",{{y:-30,duration:.72,yoyo:true,repeat:10,ease:"sine.inOut",stagger:.22}},{st+1.4:.2f});']
    for sc in [4,6,20,21,22]:
        st,en=T(sc-1)
        js+=[f'tl.fromTo("#e{sc}a",{{y:-55,opacity:.45,rotate:-4}},{{y:0,opacity:1,rotate:0,duration:.6,ease:"back.out(1.4)"}},{st+0.05:.2f});',
             f'tl.to("#e{sc}a",{{rotate:2.5,y:-14,duration:1.0,yoyo:true,repeat:8,ease:"sine.inOut"}},{st+1.2:.2f});',
             f'tl.fromTo("#e{sc}b",{{scale:.7,opacity:.45}},{{scale:1,opacity:1,duration:.5,ease:"back.out(1.8)"}},{st+0.3:.2f});',
             f'tl.to("#e{sc}b",{{y:-20,scale:1.1,duration:.85,yoyo:true,repeat:8,ease:"sine.inOut"}},{st+1.6:.2f});']
    for sc in [2,8,15]:
        st,en=T(sc-1)
        js+=[f'tl.fromTo("#term{sc}",{{y:140,opacity:1,rotateX:8}},{{y:0,opacity:1,rotateX:0,duration:.8,ease:"power3.out"}},{st+0.25:.2f});',
             f'tl.fromTo("#term{sc}code",{{y:0}},{{y:-80,duration:{max(en-st-0.4,1):.2f},ease:"none"}},{st+0.4:.2f});',
             f'tl.fromTo("#term{sc}scan",{{y:-90}},{{y:500,duration:1.3,yoyo:true,repeat:6,ease:"sine.inOut"}},{st+0.5:.2f});']
    st,en=T(2)
    js+=[f'tl.fromTo("#e3a",{{scale:.5,opacity:1,rotate:-14}},{{scale:1,opacity:1,rotate:0,duration:.6,ease:"back.out(1.7)"}},{st+0.3:.2f});',
         f'tl.to("#e3a",{{scale:1.1,rotate:6,duration:.55,yoyo:true,repeat:10,ease:"sine.inOut"}},{st+1.1:.2f});',
         f'tl.fromTo("#ring3",{{scale:.6,opacity:0}},{{scale:1.15,opacity:1,duration:1.1,yoyo:true,repeat:6,ease:"sine.inOut"}},{st+0.4:.2f});',
         f'tl.fromTo("#e3b",{{y:200,opacity:0}},{{y:0,opacity:1,duration:.6,ease:"back.out(1.5)"}},{st+0.9:.2f});']
    st,en=T(6)
    for j in range(6):
        js.append(f'tl.fromTo("#job{j}",{{y:220,opacity:0,scale:.75,rotate:-5}},{{y:0,opacity:1,scale:1,rotate:0,duration:.5,ease:"back.out(1.6)"}},{st+0.3+j*0.28:.2f});')
        js.append(f'tl.to("#job{j}",{{y:-16,scale:1.05,duration:.8,yoyo:true,repeat:8,ease:"sine.inOut"}},{st+1.6+j*0.15:.2f});')
    js.append(f'tl.fromTo("#pkt7",{{x:0,opacity:1}},{{x:760,duration:2.2,ease:"power2.inOut",yoyo:true,repeat:3}},{st+1.2:.2f});')
    st,en=T(7)
    js+=[f'tl.fromTo("#pkt8",{{x:0,opacity:1}},{{x:760,duration:1.4,ease:"power2.inOut",yoyo:true,repeat:5}},{st+0.6:.2f});']
    st,en=T(9)
    for j in range(6):
        js.append(f'tl.fromTo("#dom{j}",{{y:55,opacity:.45}},{{y:0,opacity:1,duration:.5,ease:"back.out(1.5)"}},{st+0.05+j*0.1:.2f});')
        js.append(f'tl.to("#dom{j}",{{rotate:{38+j*4},duration:.55,ease:"power3.in"}},{st+1.3+j*0.3:.2f});')
    js+=[f'tl.fromTo("#e10b",{{scale:.7,opacity:.45}},{{scale:1,opacity:1,duration:.5,ease:"back.out(1.7)"}},{st+0.15:.2f});',
         f'tl.to("#e10b",{{x:14,rotate:4,duration:.3,yoyo:true,repeat:10,ease:"sine.inOut"}},{st+1.8:.2f});']
    for sc,dist in [(1,120),(5,120),(11,180),(13,240),(25,180)]:
        st,en=T(sc-1)
        js.append(f'tl.fromTo("#pkt{sc}",{{x:0,opacity:1}},{{x:{dist},duration:1.0,ease:"power2.inOut",yoyo:true,repeat:5}},{st+1.1:.2f});')
    for sc in [12,18]:
        st,en=T(sc-1)
        js.append(f'tl.fromTo("#arr{sc}",{{opacity:0,x:-40}},{{opacity:1,x:30,duration:.6,yoyo:true,repeat:6,ease:"sine.inOut"}},{st+1.0:.2f});')
    st,en=T(13)
    js+=[f'tl.fromTo("#e14a",{{scale:.6,opacity:1}},{{scale:1,opacity:1,duration:.6,ease:"back.out(1.8)"}},{st+0.3:.2f});',
         f'tl.to("#e14a",{{scale:1.1,duration:.6,yoyo:true,repeat:8,ease:"sine.inOut"}},{st+1.1:.2f});',
         f'tl.fromTo("#e14b",{{y:120,opacity:0}},{{y:-40,opacity:1,duration:.7,ease:"power3.out"}},{st+0.8:.2f});',
         f'tl.to("#e14b",{{y:10,duration:.45,yoyo:true,repeat:8,ease:"sine.inOut"}},{st+1.7:.2f});']
    st,en=T(18)
    js+=[f'const cnt19={{v:0}};tl.to(cnt19,{{v:6.3,duration:{max(en-st-1.0,1):.2f},ease:"power2.out",onUpdate:()=>{{document.getElementById("e19a").textContent="$"+cnt19.v.toFixed(1)+"B";}}}},{st+0.5:.2f});',
         f'tl.fromTo("#e19b",{{y:80,opacity:0}},{{y:0,opacity:1,duration:.6,ease:"back.out(1.6)"}},{st+0.9:.2f});']
    st,en=T(20)
    js.append(f'tl.call(()=>{{document.getElementById("e21name").textContent="NEW LAB?";}},null,{st+1.8:.2f});')
    js.append(f'tl.call(()=>{{document.getElementById("e21name").textContent="XYZ TECH?";}},null,{st+2.8:.2f});')
    st,en=T(21)
    js.append(f'tl.to("#e22b",{{x:-430,y:-40,duration:1.4,ease:"sine.inOut",yoyo:true,repeat:4}},{st+1.4:.2f});')
    st,en=T(25)
    js+=[f'tl.fromTo("#e26a",{{scale:.6,opacity:1}},{{scale:1,opacity:1,duration:.6,ease:"back.out(1.7)"}},{st+0.3:.2f});',
         f'tl.to("#e26a",{{scale:.82,opacity:.45,rotate:-8,duration:.8,ease:"power3.inOut"}},{st+1.5:.2f});',
         f'tl.fromTo("#meter26",{{scaleX:1}},{{scaleX:0.02,duration:1.6,ease:"power3.inOut"}},{st+1.2:.2f});']
    js.append('window.__timelines["main"]=tl;')
    html=f"""<!doctype html><html lang="en" data-resolution="portrait"><head><meta charset="UTF-8"/>
<meta name="viewport" content="width=1080, height=1920"/>
<script src="https://cdn.jsdelivr.net/npm/gsap@3.15.0/dist/gsap.min.js"></script>
<style>{CSS}</style></head><body>
<div id="root" data-style="dark-neon" data-composition-id="main" data-start="0" data-duration="{total:.2f}" data-width="1080" data-height="1920">
{particles}<div id="progress"></div><div id="badge"><i></i>AIVI DARKNET</div><div id="topic">FAKE INTERVIEW</div>
{''.join(sections)}</div>
<script>{''.join(js)}</script></body></html>"""
    assert 'CYBER SECURITY' not in html
    open('index.html','w').write(html)
    json.dump({'starts':starts,'durs':durs,'total':total},open('timings.json','w'))
    json.dump([{'scene':i+1,'sentence':S[i][0],'subtitle':S[i][1],'title':S[i][2],'kind':S[i][3]} for i in range(len(S))],open('scenes.json','w'),ensure_ascii=False,indent=1)
    json.dump({'style':'dark-neon','wajah':'FBI/North-Korea-linked hacker group, malware code-test — technical/hacker content, Style 2 Dark Neon Terminal'},open('style.json','w'),ensure_ascii=False)
    print('html built total',round(total,1)); return starts,total

def mix_audio(starts,total):
    inputs=[];filters=[]
    for i,st in enumerate(starts):
        inputs+=['-i',f'audio/s{i+1:02d}.mp3']
        filters.append(f'[{i}:a]adelay={int(st*1000)}|{int(st*1000)}[v{i}]')
    n=len(starts)
    inputs+=['-stream_loop','-1','-i','../../assets/music/soft-pad-night.mp3']
    filters.append(f'[{n}:a]volume=0.09,atrim=0:{total:.2f}[mus]')
    whoosh_at=[starts[0]+0.15,starts[2],starts[6],starts[10],starts[14],starts[18],starts[21],starts[26]]
    for j,wt in enumerate(whoosh_at):
        inputs+=['-i','../../assets/sfx/whoosh.mp3']
        filters.append(f'[{n+1+j}:a]volume=0.32,adelay={int(wt*1000)}|{int(wt*1000)}[w{j}]')
    labels=''.join(f'[v{i}]' for i in range(n))+'[mus]'+''.join(f'[w{j}]' for j in range(len(whoosh_at)))
    filters.append(f'{labels}amix=inputs={n+1+len(whoosh_at)}:normalize=0,loudnorm=I=-16:TP=-1.5:LRA=11,atrim=0:{total:.2f}[out]')
    subprocess.run(['ffmpeg','-y','-v','error']+inputs+['-filter_complex',';'.join(filters),'-map','[out]','-c:a','aac','-b:a','160k','final.m4a'],check=True)
    shutil.copy('final.m4a','audio/final.m4a')
    print('audio mixed')

if __name__=='__main__':
    durs=make_voice(); starts,total=build_html(durs); mix_audio(starts,total)
