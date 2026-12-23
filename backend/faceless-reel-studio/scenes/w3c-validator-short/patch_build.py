# -*- coding: utf-8 -*-
import json
p='build.py'; s=open(p).read()
s=s.replace('W3C HTML Validator Hack Short DEMO (first 9 scenes).','W3C HTML Validator Hack Short FULL 27 scenes (Boss said yes, 23 Dec).')
s=s.replace('Full Short only after the Boss says yes.','The reference is only for this script; do not mix it into another.')
extra_s=''' ("हमलावर करीब बत्तीस घंटे अंदर रहा।","Attacker <b>32 ghante</b> andar raha."),
 ("उसने हैश किए हुए पासवर्ड की कॉपी ली।","Usne <b>hash password</b> copy kiye."),
 ("हैश असली पासवर्ड नहीं होता, खतरा फिर भी रहता है।","Hash asli password nahi, <b>khatra phir bhi</b> hai."),
 ("कितने अकाउंट थे, डब्ल्यू थ्री सी ने नहीं बताया।","Kitne account the, <b>bataya nahi</b> gaya."),
 ("कुछ स्टाफ और बोर्ड के मेलबॉक्स भी पढ़े गए।","Kuch <b>mailbox bhi</b> padhe gaye."),
 ("मेल में पेमेंट, बैंकिंग और क्रिप्टो शब्द खोजे गए।","Mail mein <b>payment, crypto</b> khoja gaya."),
 ("गलत इस्तेमाल का सबूत अभी नहीं मिला है।","Misuse ka <b>saboot nahi</b> mila."),
 ("डब्ल्यू थ्री सी ने हर अकाउंट का पासवर्ड रीसेट कर दिया।","Har account ka <b>password reset</b> hua."),
 ("वैलिडेटर अभी बंद रखा गया है।","Validator <b>abhi band</b> hai."),
 ("फिक्स वाला वर्शन छब्बीस दशमलव बारह दशमलव बाईस आ गया है।","Fix version <b>26.12.22</b> aa gaya."),
 ("सबसे बड़ा सबक है पासवर्ड दोबारा इस्तेमाल करना।","Sabak: <b>password reuse</b> khatra hai."),
 ("वही पासवर्ड दूसरी जगह आज़माया जा सकता है।","Wahi password <b>doosri jagah</b> aazmaya ja sakta hai."),
 ("हर अकाउंट के लिए अलग लंबा पासवर्ड रखो।","Har account ka <b>alag password</b> rakho."),
 ("जहाँ हो सके वहाँ एमएफए ज़रूर चालू करो।","Jahan ho sake <b>MFA on</b> karo."),
 ("अर्जेंट पेमेंट वाली मेल अलग चैनल से कन्फर्म करो।","Payment mail <b>alag channel</b> se confirm karo."),
 ("सार्वजनिक टूल को अंदर से अलग रखो।","Public tool ko <b>andar se alag</b> rakho."),
 ("टूल को सिर्फ उतनी पहुँच दो जितनी ज़रूरी है।","Tool ko <b>sirf zaroori access</b> do."),
 ("पूरी जानकारी के लिए लॉन्ग वीडियो देखो।","Poori jaankari ke liye <b>long video</b> dekho."),
]
'''
s=s.replace(' ("सार्वजनिक सेवा से अंदर के सिस्टम तक रास्ता मिला।","Public service se <b>andar ka raasta</b> mila."),\n]\n',
            ' ("सार्वजनिक सेवा से अंदर के सिस्टम तक रास्ता मिला।","Public service se <b>andar ka raasta</b> mila."),\n'+extra_s)
assert s.count('("')>=27, s.count('("')

css_extra='''
.clock{position:absolute;left:290px;top:450px;width:500px;height:500px;border-radius:50%;border:10px solid rgba(61,242,255,.9);background:radial-gradient(circle,rgba(10,40,70,.95),rgba(2,10,24,.97));box-shadow:0 0 70px rgba(0,180,255,.55);z-index:12}
.hand{position:absolute;left:50%;top:50%;width:14px;height:210px;margin-left:-7px;background:#ff2a3c;border-radius:8px;transform-origin:50% 0;box-shadow:0 0 24px #ff2a3c}
.hand2{height:150px;background:#3df2ff;box-shadow:0 0 24px #00d5ff}
.bignum{position:absolute;left:0;right:0;text-align:center;font-family:Cond;line-height:1;color:#fff;z-index:15}
.filecard{position:absolute;width:380px;height:480px;border-radius:26px;background:rgba(4,18,36,.95);border:5px solid rgba(61,242,255,.85);box-shadow:0 0 50px rgba(0,180,255,.45);z-index:12;padding:34px}
.filecard .fl{height:30px;border-radius:9px;background:rgba(127,212,255,.35);margin-bottom:26px}
.filecard .ft{font-family:SansB;font-size:38px;color:#eaf9ff;margin-bottom:30px}
.qmark{position:absolute;font-family:Cond;font-size:300px;line-height:1;color:#ffe93c;text-shadow:0 0 50px rgba(255,220,0,.9);z-index:16}
.acccard{position:absolute;width:270px;height:340px;border-radius:26px;background:rgba(4,18,36,.94);border:5px solid rgba(61,242,255,.8);box-shadow:0 0 44px rgba(0,180,255,.4);z-index:12;text-align:center}
.acccard .ic{font-size:100px;margin-top:36px}.acccard .lb{font-family:SansB;font-size:34px;color:#eaf9ff;margin-top:14px}
.acccard .dots{font-family:SansB;font-size:44px;color:#ffe93c;margin-top:16px;letter-spacing:4px}
.mailbox{position:absolute;width:300px;height:260px;border-radius:24px;background:rgba(4,18,36,.94);border:5px solid rgba(61,242,255,.8);box-shadow:0 0 44px rgba(0,180,255,.4);z-index:12;text-align:center}
.mailbox .ic{font-size:110px;margin-top:30px}.mailbox .lb{font-family:SansB;font-size:32px;color:#eaf9ff;margin-top:10px}
.letter{position:absolute;width:200px;height:130px;border-radius:14px;background:#fff7e6;border:4px solid #ffb020;z-index:15;text-align:center;font-size:64px;line-height:122px;box-shadow:0 0 34px rgba(255,176,32,.6)}
.searchbar{position:absolute;left:90px;top:470px;width:900px;height:110px;border-radius:56px;background:rgba(4,18,36,.95);border:5px solid rgba(61,242,255,.85);box-shadow:0 0 50px rgba(0,180,255,.45);z-index:14;padding:24px 40px;font-family:SansB;font-size:48px;color:#eaf9ff}
.wordchip{position:absolute;font-family:SansB;font-size:44px;color:#ffe93c;background:rgba(30,20,0,.92);border:4px solid #ffe93c;border-radius:18px;padding:16px 30px;z-index:16;box-shadow:0 0 34px rgba(255,220,0,.5)}
.mailline{position:absolute;left:130px;width:820px;height:56px;border-radius:14px;background:rgba(127,212,255,.22);z-index:11}
.magn{position:absolute;font-size:240px;z-index:16;filter:drop-shadow(0 0 40px rgba(61,242,255,.9))}
.shutter{position:absolute;left:90px;width:900px;height:0;background:repeating-linear-gradient(180deg,#12314f 0 56px,#0a2038 56px 64px);border:5px solid rgba(127,212,255,.7);z-index:18;overflow:hidden}
.bandboard{position:absolute;left:240px;top:720px;width:600px;text-align:center;font-family:Cond;font-size:110px;color:#fff;background:#8f0012;border:6px solid #ff5a6e;border-radius:24px;padding:18px 0;z-index:20;box-shadow:0 0 50px rgba(255,42,60,.8);transform:rotate(-4deg)}
.upbar{position:absolute;left:110px;right:110px;top:800px;height:84px;border-radius:44px;background:rgba(255,255,255,.08);border:5px solid rgba(127,212,255,.6);overflow:hidden;z-index:13}
.upfill{height:100%;width:0;background:linear-gradient(90deg,#00c8ff,#35e07a);box-shadow:0 0 40px rgba(53,224,122,.7)}
.tickbig{position:absolute;width:190px;height:190px;border-radius:50%;background:#123f24;border:7px solid #35e07a;color:#35e07a;font-size:120px;text-align:center;line-height:180px;z-index:17;box-shadow:0 0 50px rgba(53,224,122,.7)}
.keyic{position:absolute;font-size:190px;z-index:16;filter:drop-shadow(0 0 44px rgba(255,220,0,.9))}
.lockcard{position:absolute;width:280px;height:360px;border-radius:26px;background:rgba(4,18,36,.94);border:5px solid rgba(61,242,255,.8);box-shadow:0 0 44px rgba(0,180,255,.4);z-index:12;text-align:center}
.lockcard .ic{font-size:120px;margin-top:40px}.lockcard .lb{font-family:SansB;font-size:34px;color:#eaf9ff;margin-top:16px}
.phone{position:absolute;left:340px;top:440px;width:400px;height:700px;border-radius:48px;background:rgba(4,18,36,.96);border:7px solid rgba(61,242,255,.9);box-shadow:0 0 60px rgba(0,180,255,.5);z-index:13;padding:44px 34px;text-align:center}
.phone .pt{font-family:SansB;font-size:40px;color:#eaf9ff;line-height:1.3}
.phone .code6{font-family:Cond;font-size:110px;color:#ffe93c;margin-top:36px;letter-spacing:8px}
.approve{margin:44px auto 0;width:300px;font-family:SansB;font-size:44px;color:#062b16;background:#35e07a;border-radius:44px;padding:22px 0;box-shadow:0 0 40px rgba(53,224,122,.7)}
.wallbrick{position:absolute;width:150px;height:84px;border-radius:12px;background:linear-gradient(180deg,#1d5f8f,#0d3555);border:4px solid rgba(127,212,255,.75);z-index:14;box-shadow:0 0 26px rgba(0,180,255,.45)}
.ring{position:absolute;border-radius:50%;border:9px dashed rgba(255,233,60,.9);z-index:13;box-shadow:0 0 50px rgba(255,220,0,.45)}
.playbtn{position:absolute;left:340px;top:520px;width:400px;height:400px;border-radius:50%;background:rgba(143,0,18,.92);border:8px solid #ff5a6e;box-shadow:0 0 80px rgba(255,42,60,.85);z-index:14;text-align:center;font-size:190px;line-height:390px;color:#fff}
'''
s=s.replace('.logobig{position:absolute;left:0;right:0;top:390px;text-align:center;z-index:16}\n"""',
            '.logobig{position:absolute;left:0;right:0;top:390px;text-align:center;z-index:16}\n'+css_extra+'"""')
s=s.replace("bg=['redbg','redbg','bluebg','bluebg','redbg','redbg','bluebg','bluebg','redbg']",
            "bg=(['redbg','redbg','bluebg','bluebg','redbg','redbg','bluebg','bluebg','redbg','redbg','redbg','bluebg','bluebg','redbg','redbg','bluebg','bluebg','redbg','bluebg','redbg','redbg','bluebg','bluebg','bluebg','bluebg','bluebg','redbg'])")
s=s.replace('<div id="topic">W3C HACK • DEMO</div>','<div id="topic">W3C HACK</div>')

sh_extra = r'''
    sh[10]=('<div class="big" id="big10" style="position:absolute;top:225px;left:0;right:0;font-size:100px"><span class="red">32 Ghante</span> Andar!</div>'
      '<div class="clock" id="clock10"><div class="hand hand2" id="hand10b"></div><div class="hand" id="hand10"></div></div>'
      '<div class="bignum" id="num10" style="top:1000px;font-size:150px">0 GHANTE</div>')
    sh[11]=('<div class="big" id="big11" style="position:absolute;top:225px;left:0;right:0;font-size:100px">Hash <span class="red">Copy!</span></div>'
      '<div class="filecard" id="file11a" style="left:80px;top:500px"><div class="ft">PASSWORD HASH</div><div class="fl" style="width:88%"></div><div class="fl" style="width:70%"></div><div class="fl" style="width:80%"></div><div class="fl" style="width:60%"></div></div>'
      '<div class="filecard" id="file11b" style="left:80px;top:500px;border-color:#ffe93c"><div class="ft">COPY</div><div class="fl" style="width:88%"></div><div class="fl" style="width:70%"></div><div class="fl" style="width:80%"></div><div class="fl" style="width:60%"></div></div>'
      '<div class="shadowfig" id="shad11" style="top:560px">👤</div>'
      '<div class="warntag" id="warn11" style="left:290px;top:1080px">⚠️ COPY BAHAR GAYI</div>')
    sh[12]=('<div class="big" id="big12" style="position:absolute;top:225px;left:0;right:0;font-size:96px">Hash ≠ <span class="cyan">Password</span></div>'
      '<div class="hashchip" id="hash12" style="left:110px;top:560px;font-size:48px">$2y$10$****9f2a</div>'
      '<div class="qmark" id="q12" style="left:450px;top:640px">?</div>'
      '<div class="lockcard" id="lock12" style="right:90px;top:520px;width:320px"><div class="ic">🔒</div><div class="lb">ASLI PASSWORD</div></div>'
      '<div class="warntag" id="warn12" style="left:300px;top:1080px">⚠️ KHATRA PHIR BHI</div>')
    sh[13]=('<div class="big" id="big13" style="position:absolute;top:225px;left:0;right:0;font-size:96px">Kitne <span class="red">Account?</span></div>'
      '<div class="acccard" id="acc13a" style="left:60px;top:520px"><div class="ic">👤</div><div class="lb">ACCOUNT</div></div>'
      '<div class="acccard" id="acc13b" style="left:405px;top:520px"><div class="ic">👤</div><div class="lb">ACCOUNT</div></div>'
      '<div class="acccard" id="acc13c" style="right:60px;top:520px"><div class="ic">👤</div><div class="lb">ACCOUNT</div></div>'
      '<div class="bignum" id="num13" style="top:920px;font-size:170px;color:#ffe93c">? ? ?</div>'
      '<div class="warntag" id="warn13" style="left:290px;top:1130px">🤐 BATAYA NAHI GAYA</div>')
    sh[14]=('<div class="big" id="big14" style="position:absolute;top:225px;left:0;right:0;font-size:100px">Mailbox <span class="red">Padhe!</span></div>'
      '<div class="mailbox" id="mb14a" style="left:70px;top:560px"><div class="ic">📬</div><div class="lb">STAFF MAIL</div></div>'
      '<div class="mailbox" id="mb14b" style="right:70px;top:560px"><div class="ic">📬</div><div class="lb">BOARD MAIL</div></div>'
      '<div class="letter" id="let14a" style="left:150px;top:470px">✉️</div>'
      '<div class="letter" id="let14b" style="left:440px;top:440px">✉️</div>'
      '<div class="letter" id="let14c" style="right:150px;top:470px">✉️</div>'
      '<div class="warntag" id="warn14" style="left:300px;top:930px">⚠️ MAIL KHULI</div>')
    sh[15]=('<div class="big" id="big15" style="position:absolute;top:225px;left:0;right:0;font-size:96px">Mail Mein <span class="red">Khoj!</span></div>'
      '<div class="searchbar" id="search15">🔍 <span id="sword15">PAYMENT</span></div>'
      '<div class="mailline" style="top:660px"></div><div class="mailline" style="top:750px;width:640px"></div><div class="mailline" style="top:840px;width:720px"></div>'
      '<div class="wordchip" id="chip15a" style="left:110px;top:960px">PAYMENT</div>'
      '<div class="wordchip" id="chip15b" style="left:420px;top:960px">BANKING</div>'
      '<div class="wordchip" id="chip15c" style="right:110px;top:960px">CRYPTO</div>')
    sh[16]=('<div class="big" id="big16" style="position:absolute;top:225px;left:0;right:0;font-size:96px">Saboot <span class="cyan">Nahi Mila</span></div>'
      '<div class="filecard" id="file16" style="left:110px;top:480px;width:520px;height:560px"><div class="ft">JAANCH FILE</div><div class="fl" style="width:88%"></div><div class="fl" style="width:72%"></div><div class="fl" style="width:82%"></div><div class="fl" style="width:64%"></div><div class="fl" style="width:76%"></div></div>'
      '<div class="magn" id="magn16" style="right:60px;top:520px">🔍</div>'
      '<div class="qmark" id="q16" style="right:170px;top:820px;font-size:220px">?</div>'
      '<div class="warntag" id="warn16" style="left:300px;top:1110px">❓ MISUSE SABOOT NAHI</div>')
    sh[17]=('<div class="big" id="big17" style="position:absolute;top:225px;left:0;right:0;font-size:96px">Password <span class="cyan">Reset!</span></div>'
      '<div class="acccard" id="acc17a" style="left:60px;top:500px"><div class="ic">👤</div><div class="lb">ACCOUNT 1</div><div class="dots" id="dots17a">••••••</div></div>'
      '<div class="acccard" id="acc17b" style="left:405px;top:500px"><div class="ic">👤</div><div class="lb">ACCOUNT 2</div><div class="dots" id="dots17b">••••••</div></div>'
      '<div class="acccard" id="acc17c" style="right:60px;top:500px"><div class="ic">👤</div><div class="lb">ACCOUNT 3</div><div class="dots" id="dots17c">••••••</div></div>'
      '<div class="bignum" id="spin17" style="top:900px;font-size:190px;color:#35e07a">↻</div>'
      '<div class="warntag" id="warn17" style="left:300px;top:1120px">✅ SAB RESET HUE</div>')
    sh[18]=('<div class="big" id="big18" style="position:absolute;top:225px;left:0;right:0;font-size:100px">Validator <span class="red">Band!</span></div>'
      '<div class="valwin" id="val18" style="top:450px;height:560px"><div class="valbar"><i style="background:#ff5f57"></i><i style="background:#febc2e"></i><i style="background:#28c840"></i></div>'
      f'<div class="valbody"><div style="text-align:center">{w3c_logo()}</div>'
      '<div class="urlbar" style="margin-top:30px">validator.w3.org</div></div></div>'
      '<div class="shutter" id="shut18" style="top:450px"></div>'
      '<div class="bandboard" id="band18">BAND</div>')
    sh[19]=('<div class="big" id="big19" style="position:absolute;top:225px;left:0;right:0;font-size:96px">Fix <span class="cyan">Aa Gaya!</span></div>'
      '<div class="bignum" id="ver19" style="top:500px;font-size:230px;color:#3df2ff">26.12.22</div>'
      '<div class="upbar"><div class="upfill" id="up19"></div></div>'
      '<div class="tickbig" id="tick19" style="left:445px;top:950px">✓</div>')
    sh[20]=('<div class="big" id="big20" style="position:absolute;top:225px;left:0;right:0;font-size:96px">Password <span class="red">Reuse!</span></div>'
      '<div class="keyic" id="key20" style="left:90px;top:460px">🔑</div>'
      '<div class="lockcard" id="lock20a" style="left:60px;top:760px;width:300px;height:330px"><div class="ic" style="font-size:100px">🔒</div><div class="lb">EMAIL</div></div>'
      '<div class="lockcard" id="lock20b" style="left:390px;top:760px;width:300px;height:330px"><div class="ic" style="font-size:100px">🔒</div><div class="lb">BANK</div></div>'
      '<div class="lockcard" id="lock20c" style="right:60px;top:760px;width:300px;height:330px"><div class="ic" style="font-size:100px">🔒</div><div class="lb">SOCIAL</div></div>')
    sh[21]=('<div class="big" id="big21" style="position:absolute;top:225px;left:0;right:0;font-size:92px">Wahi Password <span class="red">Try!</span></div>'
      '<div class="hashchip" id="chip21" style="left:120px;top:440px;font-size:44px">password ••••</div>'
      '<div class="acccard" id="acc21a" style="left:60px;top:640px"><div class="ic">✉️</div><div class="lb">EMAIL</div><div class="dots" id="try21a">···</div></div>'
      '<div class="acccard" id="acc21b" style="left:405px;top:640px"><div class="ic">🏦</div><div class="lb">BANK</div><div class="dots" id="try21b">···</div></div>'
      '<div class="acccard" id="acc21c" style="right:60px;top:640px"><div class="ic">📱</div><div class="lb">SOCIAL</div><div class="dots" id="try21c">···</div></div>'
      '<div class="warntag" id="warn21" style="left:280px;top:1040px">⚠️ HAR JAGAH TRY HOGA</div>')
    sh[22]=('<div class="big" id="big22" style="position:absolute;top:225px;left:0;right:0;font-size:96px">Alag <span class="cyan">Password!</span></div>'
      '<div class="keyic" id="key22a" style="left:90px;top:500px">🔑</div>'
      '<div class="keyic" id="key22b" style="left:420px;top:460px;filter:hue-rotate(90deg) drop-shadow(0 0 44px rgba(53,224,122,.9))">🔑</div>'
      '<div class="keyic" id="key22c" style="right:90px;top:500px;filter:hue-rotate(200deg) drop-shadow(0 0 44px rgba(61,242,255,.9))">🔑</div>'
      '<div class="acccard" id="acc22a" style="left:60px;top:800px;height:300px"><div class="lb" style="margin-top:60px;font-size:42px">EMAIL</div><div class="dots">••••••••••</div></div>'
      '<div class="acccard" id="acc22b" style="left:405px;top:800px;height:300px"><div class="lb" style="margin-top:60px;font-size:42px">BANK</div><div class="dots">••••••••••••</div></div>'
      '<div class="acccard" id="acc22c" style="right:60px;top:800px;height:300px"><div class="lb" style="margin-top:60px;font-size:42px">SOCIAL</div><div class="dots">•••••••••</div></div>')
    sh[23]=('<div class="big" id="big23" style="position:absolute;top:225px;left:0;right:0;font-size:100px"><span class="cyan">MFA</span> On Karo!</div>'
      '<div class="phone" id="phone23"><div class="pt">Login approve<br>karna hai?</div><div class="code6" id="code23">482913</div><div class="approve" id="appr23">APPROVE ✓</div></div>'
      '<div class="lockcard" id="lock23" style="right:40px;top:820px;width:250px;height:300px"><div class="ic" style="font-size:96px">🔒</div><div class="lb">DOOSRA TAALA</div></div>')
    sh[24]=('<div class="big" id="big24" style="position:absolute;top:225px;left:0;right:0;font-size:92px">Alag Channel <span class="cyan">Confirm!</span></div>'
      '<div class="mailbox" id="mb24" style="left:70px;top:540px;width:360px;height:340px"><div class="ic">📩</div><div class="lb">PAYMENT MAIL</div></div>'
      '<div class="linkline" id="link24" style="left:430px;top:700px;width:220px"></div>'
      '<div class="packet" id="pkt24" style="left:440px;top:675px"></div>'
      '<div class="mailbox" id="call24" style="right:70px;top:540px;width:360px;height:340px"><div class="ic">📞</div><div class="lb">PHONE CALL</div></div>'
      '<div class="tickbig" id="tick24" style="left:445px;top:940px">✓</div>')
    sh[25]=('<div class="big" id="big25" style="position:absolute;top:225px;left:0;right:0;font-size:92px">Andar Se <span class="cyan">Alag!</span></div>'
      '<div class="room" id="room25a" style="left:60px;top:520px;width:360px;height:420px"><div class="ic">🌐</div><div class="lb">PUBLIC TOOL</div></div>'
      '<div class="room" id="room25b" style="right:60px;top:520px;width:360px;height:420px"><div class="ic">🗄️</div><div class="lb">ANDAR SYSTEM</div></div>'
      '<div class="wallbrick" id="brick25a" style="left:465px;top:860px"></div>'
      '<div class="wallbrick" id="brick25b" style="left:465px;top:770px"></div>'
      '<div class="wallbrick" id="brick25c" style="left:465px;top:680px"></div>'
      '<div class="wallbrick" id="brick25d" style="left:465px;top:590px"></div>'
      '<div class="wallbrick" id="brick25e" style="left:465px;top:500px"></div>'
      '<div class="warntag" id="warn25" style="left:330px;top:1010px">🧱 DEEWAR BAN GAYI</div>')
    sh[26]=('<div class="big" id="big26" style="position:absolute;top:225px;left:0;right:0;font-size:92px">Sirf <span class="cyan">Zaroori Access!</span></div>'
      '<div class="ring" id="ring26" style="left:190px;top:440px;width:700px;height:700px"></div>'
      '<div class="room" id="room26a" style="left:390px;top:640px;width:300px;height:300px"><div class="ic">🛠️</div><div class="lb">TOOL</div></div>'
      '<div class="room" id="room26b" style="left:60px;top:500px;width:240px;height:240px"><div class="ic" style="font-size:64px">🗄️</div><div class="lb">DATA</div></div>'
      '<div class="room" id="room26c" style="right:60px;top:500px;width:240px;height:240px"><div class="ic" style="font-size:64px">📬</div><div class="lb">MAIL</div></div>'
      '<div class="room" id="room26d" style="right:60px;top:900px;width:240px;height:240px"><div class="ic" style="font-size:64px">👤</div><div class="lb">ACCOUNT</div></div>')
    sh[27]=('<div class="big" id="big27" style="position:absolute;top:225px;left:0;right:0;font-size:96px"><span class="red">Long Video</span> Dekho!</div>'
      '<div class="playbtn" id="play27">▶</div>'
      '<div class="bignum" id="logo27" style="top:980px;font-size:120px;color:#ff5a6e">AIVI DARKNET</div>')
'''
s=s.replace("    bg=(", sh_extra+"    bg=(")

js_extra = r'''
    st,en=T(9)
    js+=[f'tl.fromTo("#clock10",{{scale:.85}},{{scale:1,duration:.6,ease:"back.out(1.4)"}},{st+0.15:.2f});',
         f'tl.fromTo("#hand10",{{rotate:180}},{{rotate:180+720,duration:{max(en-st-0.6,1.2):.2f},ease:"power1.inOut"}},{st+0.4:.2f});',
         f'tl.fromTo("#hand10b",{{rotate:180}},{{rotate:180+120,duration:{max(en-st-0.6,1.2):.2f},ease:"power1.inOut"}},{st+0.4:.2f});',
         f'const h10={{v:0}};tl.to(h10,{{v:32,duration:{max(en-st-0.8,1.2):.2f},ease:"power1.inOut",onUpdate:()=>{{document.getElementById("num10").textContent=Math.round(h10.v)+" GHANTE";}}}},{st+0.4:.2f});']
    st,en=T(10)
    js+=[f'tl.fromTo("#file11a",{{x:-140}},{{x:0,duration:.55,ease:"power3.out"}},{st+0.15:.2f});',
         f'tl.fromTo("#file11b",{{x:0,y:0,opacity:1}},{{x:330,y:40,opacity:1,duration:1.6,ease:"power2.inOut"}},{st+0.8:.2f});',
         f'tl.to("#shad11",{{x:-20,scale:1.06,duration:.7,yoyo:true,repeat:6,ease:"sine.inOut"}},{st+1.6:.2f});',
         f'tl.fromTo("#warn11",{{scale:2,opacity:0,rotate:-8}},{{scale:1,opacity:1,rotate:-3,duration:.35,ease:"power4.in"}},{st+2.0:.2f});']
    st,en=T(11)
    js+=[f'tl.fromTo("#hash12",{{x:-160}},{{x:0,duration:.55,ease:"power3.out"}},{st+0.15:.2f});',
         f'tl.fromTo("#lock12",{{x:160}},{{x:0,duration:.55,ease:"power3.out"}},{st+0.4:.2f});',
         f'tl.fromTo("#q12",{{scale:.4,opacity:0}},{{scale:1,opacity:1,duration:.45,ease:"back.out(2)"}},{st+1.0:.2f});',
         f'tl.to("#q12",{{y:-26,scale:1.08,duration:.6,yoyo:true,repeat:6,ease:"sine.inOut"}},{st+1.6:.2f});',
         f'tl.to("#lock12",{{rotate:-4,duration:.18,yoyo:true,repeat:9,ease:"sine.inOut"}},{st+1.8:.2f});',
         f'tl.fromTo("#warn12",{{scale:2,opacity:0,rotate:8}},{{scale:1,opacity:1,rotate:3,duration:.35,ease:"power4.in"}},{st+2.2:.2f});']
    st,en=T(12)
    for j,c in enumerate(['acc13a','acc13b','acc13c']):
        js.append(f'tl.fromTo("#{c}",{{y:120,scale:.9}},{{y:0,scale:1,duration:.55,ease:"back.out(1.5)"}},{st+0.2+j*0.35:.2f});')
        js.append(f'tl.to("#{c}",{{y:-18,duration:.7,yoyo:true,repeat:6,ease:"sine.inOut"}},{st+1.4+j*0.3:.2f});')
    js+=[f'tl.fromTo("#num13",{{scale:.6,opacity:0}},{{scale:1,opacity:1,duration:.45,ease:"back.out(2)"}},{st+1.4:.2f});',
         f'tl.to("#num13",{{scale:1.1,duration:.5,yoyo:true,repeat:6,ease:"sine.inOut"}},{st+2.0:.2f});',
         f'tl.fromTo("#warn13",{{scale:2,opacity:0,rotate:-8}},{{scale:1,opacity:1,rotate:-3,duration:.35,ease:"power4.in"}},{st+2.2:.2f});']
    st,en=T(13)
    js+=[f'tl.fromTo("#mb14a",{{x:-150}},{{x:0,duration:.55,ease:"power3.out"}},{st+0.15:.2f});',
         f'tl.fromTo("#mb14b",{{x:150}},{{x:0,duration:.55,ease:"power3.out"}},{st+0.4:.2f});']
    for j,c in enumerate(['let14a','let14b','let14c']):
        js.append(f'tl.fromTo("#{c}",{{y:160,rotate:-14,opacity:1}},{{y:-40,rotate:10,opacity:1,duration:1.1,ease:"power2.out"}},{st+0.8+j*0.45:.2f});')
        js.append(f'tl.to("#{c}",{{y:30,rotate:-8,duration:.9,yoyo:true,repeat:4,ease:"sine.inOut"}},{st+2.0+j*0.45:.2f});')
    js.append(f'tl.fromTo("#warn14",{{scale:2,opacity:0,rotate:8}},{{scale:1,opacity:1,rotate:3,duration:.35,ease:"power4.in"}},{st+2.4:.2f});')
    st,en=T(14)
    js+=[f'tl.fromTo("#search15",{{y:-90}},{{y:0,duration:.55,ease:"power3.out"}},{st+0.15:.2f});']
    words=['PAYMENT','BANKING','CRYPTO']
    for j,w in enumerate(words):
        js.append(f'tl.call(()=>{{document.getElementById("sword15").textContent="{w}";}},{st+0.6+j*1.05:.2f});')
    for j,c in enumerate(['chip15a','chip15b','chip15c']):
        js.append(f'tl.fromTo("#{c}",{{scale:.5,opacity:0}},{{scale:1,opacity:1,duration:.4,ease:"back.out(2)"}},{st+0.7+j*1.05:.2f});')
        js.append(f'tl.to("#{c}",{{scale:1.14,duration:.45,yoyo:true,repeat:4,ease:"sine.inOut"}},{st+1.3+j*1.05:.2f});')
    st,en=T(15)
    js+=[f'tl.fromTo("#file16",{{x:-150}},{{x:0,duration:.55,ease:"power3.out"}},{st+0.15:.2f});',
         f'tl.fromTo("#magn16",{{x:120,y:-60}},{{x:-260,y:180,duration:1.8,ease:"sine.inOut"}},{st+0.7:.2f});',
         f'tl.to("#magn16",{{x:-60,y:40,duration:1.4,ease:"sine.inOut"}},{st+2.6:.2f});',
         f'tl.fromTo("#q16",{{scale:.4,opacity:0}},{{scale:1,opacity:1,duration:.45,ease:"back.out(2)"}},{st+1.6:.2f});',
         f'tl.to("#q16",{{y:-22,duration:.6,yoyo:true,repeat:6,ease:"sine.inOut"}},{st+2.2:.2f});',
         f'tl.fromTo("#warn16",{{scale:2,opacity:0,rotate:-8}},{{scale:1,opacity:1,rotate:-3,duration:.35,ease:"power4.in"}},{st+2.4:.2f});']
    st,en=T(16)
    for j,c in enumerate(['acc17a','acc17b','acc17c']):
        js.append(f'tl.fromTo("#{c}",{{y:120,scale:.9}},{{y:0,scale:1,duration:.55,ease:"back.out(1.5)"}},{st+0.2+j*0.3:.2f});')
    js.append(f'tl.fromTo("#spin17",{{rotate:0,scale:.7,opacity:0}},{{rotate:540,scale:1,opacity:1,duration:{max(en-st-1.2,1.4):.2f},ease:"power2.inOut"}},{st+0.9:.2f});')
    for j,c in enumerate(['dots17a','dots17b','dots17c']):
        js.append(f'tl.call(()=>{{document.getElementById("{c}").textContent="••••••••";document.getElementById("{c}").style.color="#35e07a";}},{st+1.6+j*0.5:.2f});')
    js.append(f'tl.fromTo("#warn17",{{scale:2,opacity:0,rotate:8}},{{scale:1,opacity:1,rotate:3,duration:.35,ease:"power4.in"}},{st+2.6:.2f});')
    st,en=T(17)
    js+=[f'tl.fromTo("#val18",{{y:100}},{{y:0,duration:.6,ease:"power3.out"}},{st+0.15:.2f});',
         f'tl.fromTo("#shut18",{{height:0}},{{height:560,duration:1.5,ease:"power2.inOut"}},{st+0.9:.2f});',
         f'tl.fromTo("#band18",{{scale:2.3,opacity:0,rotate:6}},{{scale:1,opacity:1,rotate:-4,duration:.4,ease:"power4.in"}},{st+2.2:.2f});',
         f'tl.to("#band18",{{scale:1.06,duration:.5,yoyo:true,repeat:6,ease:"sine.inOut"}},{st+2.8:.2f});']
    st,en=T(18)
    js+=[f'tl.fromTo("#ver19",{{scale:.6,opacity:0}},{{scale:1,opacity:1,duration:.55,ease:"back.out(1.8)"}},{st+0.2:.2f});',
         f'tl.fromTo("#up19",{{width:"0%"}},{{width:"100%",duration:{max(en-st-1.6,1.4):.2f},ease:"power2.inOut"}},{st+0.8:.2f});',
         f'tl.fromTo("#tick19",{{scale:.3,opacity:0}},{{scale:1,opacity:1,duration:.45,ease:"back.out(2.2)"}},{st+2.6:.2f});',
         f'tl.to("#tick19",{{scale:1.1,duration:.5,yoyo:true,repeat:6,ease:"sine.inOut"}},{st+3.2:.2f});']
    st,en=T(19)
    js+=[f'tl.fromTo("#key20",{{x:-160,rotate:-20}},{{x:60,rotate:8,duration:1.0,ease:"power2.inOut"}},{st+0.4:.2f});',
         f'tl.to("#key20",{{x:390,rotate:-8,duration:1.0,ease:"power2.inOut"}},{st+1.6:.2f});',
         f'tl.to("#key20",{{x:700,rotate:8,duration:1.0,ease:"power2.inOut"}},{st+2.8:.2f});']
    for j,c in enumerate(['lock20a','lock20b','lock20c']):
        js.append(f'tl.fromTo("#{c}",{{y:110,scale:.92}},{{y:0,scale:1,duration:.55,ease:"back.out(1.5)"}},{st+0.3+j*0.3:.2f});')
        js.append(f'tl.to("#{c}",{{borderColor:"#ff2a3c",scale:1.06,duration:.4,yoyo:true,repeat:3,ease:"sine.inOut"}},{st+1.2+j*1.2:.2f});')
    st,en=T(20)
    js+=[f'tl.fromTo("#chip21",{{x:-160}},{{x:0,duration:.55,ease:"power3.out"}},{st+0.15:.2f});',
         f'tl.to("#chip21",{{x:330,duration:1.0,ease:"power2.inOut"}},{st+1.2:.2f});',
         f'tl.to("#chip21",{{x:620,duration:1.0,ease:"power2.inOut"}},{st+2.4:.2f});']
    for j,c in enumerate(['acc21a','acc21b','acc21c']):
        js.append(f'tl.fromTo("#{c}",{{y:120,scale:.9}},{{y:0,scale:1,duration:.55,ease:"back.out(1.5)"}},{st+0.4+j*0.3:.2f});')
    for j,c in enumerate(['try21a','try21b','try21c']):
        js.append(f'tl.call(()=>{{document.getElementById("{c}").textContent="TRY ✓";document.getElementById("{c}").style.color="#ff5a6e";}},{st+1.1+j*1.2:.2f});')
    js.append(f'tl.fromTo("#warn21",{{scale:2,opacity:0,rotate:-8}},{{scale:1,opacity:1,rotate:-3,duration:.35,ease:"power4.in"}},{st+2.8:.2f});')
    st,en=T(21)
    for j,c in enumerate(['key22a','key22b','key22c']):
        js.append(f'tl.fromTo("#{c}",{{y:-140,rotate:-24,opacity:1}},{{y:0,rotate:0,opacity:1,duration:.65,ease:"back.out(1.6)"}},{st+0.25+j*0.4:.2f});')
        js.append(f'tl.to("#{c}",{{y:-26,rotate:7,duration:.7,yoyo:true,repeat:6,ease:"sine.inOut"}},{st+1.4+j*0.4:.2f});')
    for j,c in enumerate(['acc22a','acc22b','acc22c']):
        js.append(f'tl.fromTo("#{c}",{{y:120,scale:.92}},{{y:0,scale:1,duration:.55,ease:"back.out(1.5)"}},{st+0.7+j*0.35:.2f});')
    st,en=T(22)
    js+=[f'tl.fromTo("#phone23",{{y:150,scale:.94}},{{y:0,scale:1,duration:.65,ease:"power3.out"}},{st+0.15:.2f});',
         f'tl.fromTo("#appr23",{{scale:1}},{{scale:.88,duration:.22,yoyo:true,repeat:5,ease:"power2.inOut"}},{st+1.4:.2f});',
         f'tl.fromTo("#lock23",{{x:180,scale:.85}},{{x:0,scale:1,duration:.6,ease:"back.out(1.6)"}},{st+1.8:.2f});',
         f'tl.to("#lock23",{{scale:1.08,duration:.5,yoyo:true,repeat:6,ease:"sine.inOut"}},{st+2.6:.2f});',
         f'tl.to("#code23",{{opacity:.35,duration:.4,yoyo:true,repeat:6,ease:"sine.inOut"}},{st+1.0:.2f});']
    st,en=T(23)
    js+=[f'tl.fromTo("#mb24",{{x:-150}},{{x:0,duration:.55,ease:"power3.out"}},{st+0.15:.2f});',
         f'tl.fromTo("#call24",{{x:150}},{{x:0,duration:.55,ease:"power3.out"}},{st+0.45:.2f});',
         f'tl.fromTo("#link24",{{scaleX:0}},{{scaleX:1,duration:.9,ease:"power3.out"}},{st+0.9:.2f});',
         f'tl.fromTo("#pkt24",{{x:0,y:0,opacity:1}},{{x:180,y:0,duration:1.1,ease:"power2.inOut"}},{st+1.4:.2f});',
         f'tl.to("#pkt24",{{x:0,duration:1.1,ease:"power2.inOut"}},{st+2.7:.2f});',
         f'tl.fromTo("#tick24",{{scale:.3,opacity:0}},{{scale:1,opacity:1,duration:.45,ease:"back.out(2.2)"}},{st+2.2:.2f});',
         f'tl.to("#tick24",{{scale:1.1,duration:.5,yoyo:true,repeat:6,ease:"sine.inOut"}},{st+2.8:.2f});']
    st,en=T(24)
    js+=[f'tl.fromTo("#room25a",{{x:-150}},{{x:0,duration:.55,ease:"power3.out"}},{st+0.15:.2f});',
         f'tl.fromTo("#room25b",{{x:150}},{{x:0,duration:.55,ease:"power3.out"}},{st+0.4:.2f});']
    for j,c in enumerate(['brick25a','brick25b','brick25c','brick25d','brick25e']):
        js.append(f'tl.fromTo("#{c}",{{y:-220,opacity:1}},{{y:0,opacity:1,duration:.55,ease:"power3.in"}},{st+0.8+j*0.42:.2f});')
    js.append(f'tl.fromTo("#warn25",{{scale:2,opacity:0,rotate:8}},{{scale:1,opacity:1,rotate:3,duration:.35,ease:"power4.in"}},{st+2.9:.2f});')
    st,en=T(25)
    js+=[f'tl.fromTo("#ring26",{{scale:1.15,opacity:1}},{{scale:.52,opacity:1,duration:{max(en-st-1.0,1.6):.2f},ease:"power2.inOut"}},{st+0.6:.2f});',
         f'tl.fromTo("#room26a",{{scale:.85}},{{scale:1,duration:.6,ease:"back.out(1.5)"}},{st+0.3:.2f});']
    for j,c in enumerate(['room26b','room26c','room26d']):
        js.append(f'tl.fromTo("#{c}",{{scale:.85,opacity:1}},{{scale:1,opacity:1,duration:.55,ease:"back.out(1.5)"}},{st+0.4+j*0.3:.2f});')
        js.append(f'tl.to("#{c}",{{opacity:.28,scale:.92,duration:.8,ease:"power2.out"}},{st+1.8+j*0.35:.2f});')
    st,en=T(26)
    js+=[f'tl.fromTo("#play27",{{scale:.6,opacity:0}},{{scale:1,opacity:1,duration:.6,ease:"back.out(1.8)"}},{st+0.25:.2f});',
         f'tl.to("#play27",{{scale:1.1,duration:.55,yoyo:true,repeat:8,ease:"sine.inOut"}},{st+1.1:.2f});',
         f'tl.fromTo("#logo27",{{y:90,opacity:0}},{{y:0,opacity:1,duration:.6,ease:"power3.out"}},{st+1.2:.2f});']
'''
s=s.replace("    js.append('window.__timelines[\"main\"]=tl;')", js_extra+"    js.append('window.__timelines[\"main\"]=tl;')")
s=s.replace("whoosh_at=[starts[0]+0.15,starts[2],starts[4],starts[6]]",
            "whoosh_at=[starts[0]+0.15,starts[2],starts[4],starts[6],starts[9],starts[16],starts[22]]")
open(p,'w').write(s)
kinds=["validator-crack","hash-packet","globe-stamp","page-scan","cvss-meter","login-bypass","request-terminal","globe-server","tunnel-rooms","timer-32h","hash-copy","hash-question","account-unknown","mailbox-open","mail-search","evidence-magnifier","password-reset","validator-shutter","fix-update","key-many-locks","password-try","alag-keys","mfa-phone","mail-call-confirm","wall-rooms","access-ring","long-play"]
json.dump(kinds,open('kinds.json','w'))
print('patched, scenes in S:',s.count('("'))
