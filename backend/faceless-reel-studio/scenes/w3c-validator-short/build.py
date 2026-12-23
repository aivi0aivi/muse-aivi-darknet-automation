# -*- coding: utf-8 -*-
"""W3C HTML Validator Hack Short FULL 27 scenes (Boss said yes, 23 Dec).
Our own graphic based on the Visual Reference pack reference: W3C logo-badge + validator window.
Redis/Password Leak demo-level animation. Never a footer. The reference is only for this script; do not mix it into another."""
import os, subprocess, json, concurrent.futures, random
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
 ("हमलावर करीब बत्तीस घंटे अंदर रहा।","Attacker <b>32 ghante</b> andar raha."),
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
GROUPS=[[0,1],[2,3,4],[5,6,7,8],[9,10,11,12],[13,14,15],[16,17,18],[19,20,21],[22,23,24],[25,26]]
PAR_GAP={1:0.45,4:0.35,8:0.5,12:0.35,15:0.45,18:0.35,21:0.4,24:0.45}
def make_voice():
    # NATURAL VOICE LOCK (Boss 23 Dec 09:19): paragraph-wise continuous narration,
    # sentence-chunk + fixed pause band. Same script words, natural flow.
    os.makedirs('audio',exist_ok=True)
    def one(g):
        out=f'audio/p{g+1:02d}.mp3'
        if os.path.exists(out) and os.path.getsize(out)>5000: return g,'cached'
        text=' '.join(S[i][0] for i in GROUPS[g])
        r=subprocess.run(['/opt/hatch/bin/tts','speak','--voice',VOICE,'--language','hi','--speed','95','--output',os.path.abspath(out),'--text-stdin'],input=text.encode(),capture_output=True,timeout=300)
        return g,'ok' if r.returncode==0 else 'FAIL '+r.stderr.decode()[-300:]
    with concurrent.futures.ThreadPoolExecutor(max_workers=5) as ex:
        for g,st in ex.map(one,range(len(GROUPS))): print('paragraph voice',g+1,st,flush=True)
    # each scene's real duration from Whisper word timing
    import sys
    sys.path.insert(0,os.path.expanduser('~/workspace/faceless-reel-studio/.venv/lib/python3.12/site-packages'))
    from faster_whisper import WhisperModel
    model=WhisperModel('base',download_root=os.path.expanduser('~/workspace/faceless-reel-studio/.whisper-models'),device='cpu',compute_type='int8')
    durs=[0.0]*len(S)
    for g,grp in enumerate(GROUPS):
        f=f'audio/p{g+1:02d}.mp3'
        r=subprocess.run(['ffprobe','-v','error','-show_entries','format=duration','-of','csv=p=0',f],capture_output=True,text=True)
        pdur=float(r.stdout.strip())
        subprocess.run(['ffmpeg','-y','-v','error','-i',f,'-ar','16000','-ac','1','-f','f32le','audio/tmp.raw'],check=True)
        import numpy as np
        arr=np.fromfile('audio/tmp.raw',dtype=np.float32)
        segs,_=model.transcribe(arr,language='hi',word_timestamps=True)
        words=[]
        for seg in segs:
            for w in (seg.words or []): words.append((w.start,w.end))
        counts=[len(S[i][0].replace('।',' ').replace('!',' ').split()) for i in grp]
        if len(words)>=sum(counts)*0.6 and words:
            bounds=[0.0]; acc=0
            for c in counts[:-1]:
                acc+=c; idx=min(acc,len(words)-1); bounds.append(words[idx][0])
            bounds.append(pdur)
        else:
            chars=[len(S[i][0]) for i in grp]; tot=sum(chars); bounds=[0.0]; acc=0
            for c in chars[:-1]: acc+=c; bounds.append(pdur*acc/tot)
            bounds.append(pdur)
        for j,i in enumerate(grp): durs[i]=max(bounds[j+1]-bounds[j],0.9)
        print('para',g+1,'dur',round(pdur,1),'words',len(words),'scene durs',[round(durs[i],2) for i in grp],flush=True)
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
"""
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
    for i,d in enumerate(durs): starts.append(t);t+=d+PAR_GAP.get(i,0.0)
    total=t+0.6
    caps={i:f'<div class="caption" id="cap{i}"><span>{S[i][1]}</span></div>' for i in range(len(S))}
    particles=''.join(f'<div class="particle" id="p{i}" style="left:{(i*173)%1040+20}px;top:{(i*311)%1500+80}px;width:{5+(i%3)*4}px;height:{5+(i%3)*4}px;background:{"#ff5a6e" if i%2 else "#59e6ff"};box-shadow:0 0 14px {"#ff2a3c" if i%2 else "#00d5ff"};opacity:.55"></div>' for i in range(26))
    sh={}
    sh[1]=('<div class="big" id="big1" style="position:absolute;top:225px;left:0;right:0;font-size:104px">Tool Hi <span class="red">Hack!</span></div>'
      '<div class="valwin" id="val1"><div class="valbar"><i style="background:#ff5f57"></i><i style="background:#febc2e"></i><i style="background:#28c840"></i></div>'
      f'<div class="valbody"><div style="text-align:center">{w3c_logo()}</div>'
      '<div class="urlbar" style="margin-top:30px">validator.w3.org</div>'
      '<div class="checkrow"><div class="tick">✓</div>HTML check chal raha</div>'
      '<div class="checkrow"><div class="cross">✕</div>Andar hamla ho gaya</div></div>'
      '<div class="crack" id="crack1"></div><div class="crack2" id="crack1b"></div></div>'
      '<div class="warntag" id="warn1" style="left:290px;top:1120px">⚠️ VALIDATOR HACK</div>')
    sh[2]=('<div class="big" id="big2" style="position:absolute;top:225px;left:0;right:0;font-size:104px">Password <span class="red">Hash Chori!</span></div>'
      '<div class="server" id="srv2" style="left:80px;top:500px"><div class="slot"><div class="led"></div></div><div class="slot"><div class="led"></div></div><div class="slot"><div class="led"></div></div><div class="slot"><div class="led"></div></div></div>'
      '<div class="hashchip" id="hash2a" style="left:360px;top:580px">$2y$10$****</div>'
      '<div class="hashchip" id="hash2b" style="left:360px;top:720px">hash ****9f2a</div>'
      '<div class="shadowfig" id="shad2">👤</div>'
      '<div class="warntag" id="warn2" style="left:300px;top:1100px">⚠️ HASH BAHAR GAYA</div>')
    sh[3]=('<div class="big" id="big3" style="position:absolute;top:225px;left:0;right:0;font-size:100px">Web Ka <span class="cyan">Standard</span></div>'
      '<div class="globe" id="globe3"><div class="mer" id="mer3"></div><div class="lat"></div><div class="lat2"></div></div>'
      f'<div class="stamp" id="stamp3">{w3c_logo()}</div>')
    sh[4]=('<div class="big" id="big4" style="position:absolute;top:225px;left:0;right:0;font-size:100px">Galtiyan <span class="cyan">Check!</span></div>'
      '<div class="page" id="page4"><div class="pline" style="width:82%"></div><div class="pline bad" style="width:64%"></div><div class="pline" style="width:90%"></div><div class="pline bad" style="width:52%"></div><div class="pline" style="width:76%"></div><div class="pline bad" style="width:68%"></div><div class="pline" style="width:58%"></div>'
      '<div class="errmark" id="err4a" style="top:96px">!</div><div class="errmark" id="err4b" style="top:276px">!</div><div class="errmark" id="err4c" style="top:456px">!</div></div>'
      '<div class="scanline" id="scan4" style="top:470px"></div>'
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

    sh[10]=('<div class="big" id="big10" style="position:absolute;top:225px;left:0;right:0;font-size:100px"><span class="red">32 Ghante</span> Andar!</div>'
      '<div class="clock" id="clock10"><div class="hand hand2" id="hand10b"></div><div class="hand" id="hand10"></div></div>'
      '<div class="bignum" id="num10" style="top:1000px;font-size:150px">0 GHANTE</div>')
    sh[11]=('<div class="big" id="big11" style="position:absolute;top:225px;left:0;right:0;font-size:100px">Hash <span class="red">Copy!</span></div>'
      '<div class="filecard" id="file11a" style="left:80px;top:500px"><div class="ft">PASSWORD HASH</div><div class="fl" style="width:88%"></div><div class="fl" style="width:70%"></div><div class="fl" style="width:80%"></div><div class="fl" style="width:60%"></div></div>'
      '<div class="filecard" id="file11b" style="left:80px;top:500px;border-color:#ffe93c"><div class="ft">COPY</div><div class="fl" style="width:88%"></div><div class="fl" style="width:70%"></div><div class="fl" style="width:80%"></div><div class="fl" style="width:60%"></div></div>'
      '<div class="shadowfig" id="shad11" style="top:560px">👤</div>'
      '<div class="warntag" id="warn11" style="left:290px;top:1120px">⚠️ COPY BAHAR GAYI</div>')
    sh[12]=('<div class="big" id="big12" style="position:absolute;top:225px;left:0;right:0;font-size:96px">Hash ≠ <span class="cyan">Password</span></div>'
      '<div class="hashchip" id="hash12" style="left:110px;top:560px;font-size:48px">$2y$10$****9f2a</div>'
      '<div class="qmark" id="q12" style="left:575px;top:760px;font-size:210px">?</div>'
      '<div class="lockcard" id="lock12" style="right:90px;top:520px;width:320px"><div class="ic" style="font-size:100px;margin-top:30px">🔒</div><div class="lb">ASLI PASSWORD</div></div>'
      '<div class="warntag" id="warn12" style="left:300px;top:1080px">⚠️ KHATRA PHIR BHI</div>')
    sh[13]=('<div class="big" id="big13" style="position:absolute;top:225px;left:0;right:0;font-size:96px">Kitne <span class="red">Account?</span></div>'
      '<div class="acccard" id="acc13a" style="left:60px;top:520px"><div class="ic">👤</div><div class="lb">ACCOUNT</div></div>'
      '<div class="acccard" id="acc13b" style="left:405px;top:520px"><div class="ic">👤</div><div class="lb">ACCOUNT</div></div>'
      '<div class="acccard" id="acc13c" style="right:60px;top:520px"><div class="ic">👤</div><div class="lb">ACCOUNT</div></div>'
      '<div class="bignum" id="num13" style="top:930px;left:150px;right:150px;font-size:140px;color:#ffe93c">? ? ?</div>'
      '<div class="warntag" id="warn13" style="left:290px;top:1130px">🤐 BATAYA NAHI GAYA</div>')
    sh[14]=('<div class="big" id="big14" style="position:absolute;top:225px;left:0;right:0;font-size:100px">Mailbox <span class="red">Padhe!</span></div>'
      '<div class="mailbox" id="mb14a" style="left:70px;top:610px"><div class="ic">📬</div><div class="lb">STAFF MAIL</div></div>'
      '<div class="mailbox" id="mb14b" style="right:70px;top:610px"><div class="ic">📬</div><div class="lb">BOARD MAIL</div></div>'
      '<div class="letter" id="let14a" style="left:150px;top:420px">✉️</div>'
      '<div class="letter" id="let14b" style="left:440px;top:400px">✉️</div>'
      '<div class="letter" id="let14c" style="right:150px;top:420px">✉️</div>'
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
      '<div class="warntag" id="warn16" style="left:230px;top:1125px">❓ MISUSE SABOOT NAHI</div>')
    sh[17]=('<div class="big" id="big17" style="position:absolute;top:225px;left:0;right:0;font-size:96px">Password <span class="cyan">Reset!</span></div>'
      '<div class="acccard" id="acc17a" style="left:60px;top:500px"><div class="ic">👤</div><div class="lb">ACCOUNT 1</div><div class="dots" id="dots17a">••••••</div></div>'
      '<div class="acccard" id="acc17b" style="left:405px;top:500px"><div class="ic">👤</div><div class="lb">ACCOUNT 2</div><div class="dots" id="dots17b">••••••</div></div>'
      '<div class="acccard" id="acc17c" style="right:60px;top:500px"><div class="ic">👤</div><div class="lb">ACCOUNT 3</div><div class="dots" id="dots17c">••••••</div></div>'
      '<div class="bignum" id="spin17" style="top:875px;font-size:170px;color:#35e07a">↻</div>'
      '<div class="warntag" id="warn17" style="left:300px;top:1145px">✅ SAB RESET HUE</div>')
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
      '<div class="room" id="room27a" style="left:50px;top:560px;width:240px;height:320px"><div class="ic">🎬</div><div class="lb">LONG VIDEO</div></div>'
      '<div class="room" id="room27b" style="right:50px;top:560px;width:240px;height:320px"><div class="ic">🔐</div><div class="lb">POORI DETAIL</div></div>'
      '<div class="packet" id="pkt27" style="left:180px;top:640px"></div>'
      '<div class="upbar" style="top:930px;left:240px;right:240px;height:44px"><div class="upfill" id="up27"></div></div>'
      '<div class="bignum" id="logo27" style="top:980px;font-size:120px;color:#ff5a6e">AIVI DARKNET</div>')
    bg=(['redbg','redbg','bluebg','bluebg','redbg','redbg','bluebg','bluebg','redbg','redbg','redbg','bluebg','bluebg','redbg','redbg','bluebg','bluebg','redbg','bluebg','redbg','redbg','bluebg','bluebg','bluebg','bluebg','bluebg','redbg'])
    sections=[]
    for i in range(len(S)):
        sc=i+1; st=starts[i]; en=st+durs[i]+PAR_GAP.get(i,0.0)
        if i==len(S)-1: en=total
        sections.append(f'<section class="scene clip {bg[i]}" id="sc{sc}" data-start="{st:.2f}" data-duration="{en-st:.2f}" data-track-index="0"><div class="visual" style="position:absolute;inset:0">{sh[sc]}</div>{caps[i]}</section>')
    js=[f'window.__timelines=window.__timelines||{{}};const tl=gsap.timeline({{paused:true}});'
        f'tl.fromTo("#progress",{{scaleX:0}},{{scaleX:1,duration:{total:.2f},ease:"none"}},0);']
    for i in range(26):
        js.append(f'tl.to("#p{i}",{{y:-{120+(i%5)*60},opacity:.15,duration:{6+(i%4)*2},yoyo:true,repeat:12,ease:"sine.inOut"}},0);')
    for i in range(len(S)):
        sc=i+1; st=starts[i]; en=st+durs[i]+PAR_GAP.get(i,0.0)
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
         f'tl.to("#val1",{{x:-8,duration:.09,yoyo:true,repeat:7,ease:"sine.inOut"}},{st+1.3:.2f});',
         f'tl.fromTo("#warn1",{{scale:2.2,opacity:0,rotate:-8}},{{scale:1,opacity:1,rotate:-3,duration:.35,ease:"power4.in"}},{st+1.5:.2f});',
         f'tl.to("#warn1",{{scale:1.08,duration:.4,yoyo:true,repeat:8,ease:"sine.inOut"}},{st+2.0:.2f});']
    st,en=T(1)
    js+=[f'tl.fromTo("#srv2",{{x:-160}},{{x:0,duration:.6,ease:"power3.out"}},{st+0.15:.2f});',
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
         f'tl.fromTo("#scan4",{{y:0}},{{y:600,duration:1.7,yoyo:true,repeat:5,ease:"sine.inOut"}},{st+0.5:.2f});']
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

    st,en=T(9)
    js+=[f'tl.fromTo("#clock10",{{scale:.85}},{{scale:1,duration:.6,ease:"back.out(1.4)"}},{st+0.15:.2f});',
         f'tl.fromTo("#hand10",{{rotate:180}},{{rotate:180+720,duration:{max(en-st-0.6,1.2):.2f},ease:"power1.inOut"}},{st+0.4:.2f});',
         f'tl.fromTo("#hand10b",{{rotate:180}},{{rotate:180+120,duration:{max(en-st-0.6,1.2):.2f},ease:"power1.inOut"}},{st+0.4:.2f});',
         f'const h10={{v:0}};tl.to(h10,{{v:32,duration:{max(en-st-0.8,1.2):.2f},ease:"power1.inOut",onUpdate:()=>{{document.getElementById("num10").textContent=Math.round(h10.v)+" GHANTE";}}}},{st+0.4:.2f});']
    st,en=T(10)
    js+=[f'tl.fromTo("#file11a",{{x:-140}},{{x:0,duration:.55,ease:"power3.out"}},{st+0.15:.2f});',
         f'tl.fromTo("#file11b",{{x:0,y:0,opacity:1}},{{x:190,y:130,opacity:1,duration:1.6,ease:"power2.inOut"}},{st+0.8:.2f});',
         f'tl.to("#shad11",{{x:-20,scale:1.06,duration:.7,yoyo:true,repeat:6,ease:"sine.inOut"}},{st+1.6:.2f});',
         f'tl.fromTo("#warn11",{{scale:1.5,opacity:0,rotate:-8}},{{scale:1,opacity:1,rotate:-3,duration:.35,ease:"power4.in"}},{st+1.1:.2f});']
    st,en=T(11)
    js+=[f'tl.fromTo("#hash12",{{x:-160}},{{x:0,duration:.55,ease:"power3.out"}},{st+0.15:.2f});',
         f'tl.fromTo("#lock12",{{x:160}},{{x:0,duration:.55,ease:"power3.out"}},{st+0.4:.2f});',
         f'tl.fromTo("#q12",{{scale:.4,opacity:0}},{{scale:1,opacity:1,duration:.45,ease:"back.out(2)"}},{st+1.0:.2f});',
         f'tl.to("#q12",{{y:-26,scale:1.08,duration:.6,yoyo:true,repeat:6,ease:"sine.inOut"}},{st+1.6:.2f});',
         f'tl.to("#lock12",{{rotate:-2,duration:.18,yoyo:true,repeat:9,ease:"sine.inOut"}},{st+1.8:.2f});',
         f'tl.fromTo("#warn12",{{scale:2,opacity:0,rotate:8}},{{scale:1,opacity:1,rotate:3,duration:.35,ease:"power4.in"}},{st+2.2:.2f});']
    st,en=T(12)
    for j,c in enumerate(['acc13a','acc13b','acc13c']):
        js.append(f'tl.fromTo("#{c}",{{y:120,scale:.9}},{{y:0,scale:1,duration:.55,ease:"back.out(1.5)"}},{st+0.2+j*0.35:.2f});')
        js.append(f'tl.to("#{c}",{{y:-18,duration:.7,yoyo:true,repeat:6,ease:"sine.inOut"}},{st+1.4+j*0.3:.2f});')
    js+=[f'tl.fromTo("#num13",{{scale:.6,opacity:0}},{{scale:1,opacity:1,duration:.45,ease:"back.out(2)"}},{st+1.4:.2f});',
         f'tl.to("#num13",{{scale:1.04,duration:.5,yoyo:true,repeat:6,ease:"sine.inOut"}},{st+2.0:.2f});',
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
         f'tl.fromTo("#warn16",{{scale:1.5,opacity:0,rotate:-8}},{{scale:1,opacity:1,rotate:-3,duration:.35,ease:"power4.in"}},{st+1.9:.2f});']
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
    js+=[f'tl.fromTo("#play27",{{scale:.88,opacity:1}},{{scale:1,opacity:1,duration:.6,ease:"back.out(1.8)"}},{st+0.05:.2f});',
         f'tl.to("#play27",{{scale:1.1,duration:.55,yoyo:true,repeat:8,ease:"sine.inOut"}},{st+1.1:.2f});',
         f'tl.fromTo("#logo27",{{y:40,opacity:1}},{{y:0,opacity:1,duration:.6,ease:"power3.out"}},{st+0.3:.2f});',
         f'tl.fromTo("#room27a",{{x:-120,opacity:1}},{{x:0,opacity:1,duration:.6,ease:"back.out(1.5)"}},{st+0.1:.2f});',
         f'tl.fromTo("#pkt27",{{x:0,y:0,opacity:1}},{{x:640,y:120,duration:{max(en-st-0.8,1.4):.2f},ease:"power2.inOut"}},{st+0.5:.2f});',
         f'tl.fromTo("#up27",{{width:"0%"}},{{width:"100%",duration:{max(en-st-0.8,1.4):.2f},ease:"power2.inOut"}},{st+0.5:.2f});',
         f'tl.fromTo("#room27b",{{x:120,opacity:1}},{{x:0,opacity:1,duration:.6,ease:"back.out(1.5)"}},{st+0.3:.2f});']
    js.append('window.__timelines["main"]=tl;')
    html=f"""<!doctype html><html lang="en" data-resolution="portrait"><head><meta charset="UTF-8"/>
<meta name="viewport" content="width=1080, height=1920"/>
<script src="https://cdn.jsdelivr.net/npm/gsap@3.15.0/dist/gsap.min.js"></script>
<style>{CSS}</style></head><body>
<div id="root" data-style="dark-neon" data-composition-id="main" data-start="0" data-duration="{total:.2f}" data-width="1080" data-height="1920">
{particles}<div id="progress"></div><div id="badge"><i></i>AIVI DARKNET</div><div id="topic">W3C HACK</div>
{''.join(sections)}</div>
<script>{''.join(js)}</script></body></html>"""
    assert 'CYBER SECURITY • HINDI MEIN' not in html
    open('index.html','w').write(html)
    json.dump({'starts':starts,'durs':durs,'total':total},open('timings.json','w'))
    print('html built total',round(total,1)); return starts,total

def mix_audio(starts,total):
    inputs=[];filters=[]
    for g,grp in enumerate(GROUPS):
        st=starts[grp[0]]
        inputs+=['-i',f'audio/p{g+1:02d}.mp3']
        filters.append(f'[{g}:a]adelay={int(st*1000)}|{int(st*1000)}[v{g}]')
    n=len(GROUPS)
    inputs+=['-stream_loop','-1','-i','../../assets/music/soft-pad-night.mp3']
    filters.append(f'[{n}:a]volume=0.09,atrim=0:{total:.2f}[mus]')
    whoosh_at=[starts[0]+0.15,starts[2],starts[4],starts[6],starts[9],starts[16],starts[22]]
    for j,wt in enumerate(whoosh_at):
        inputs+=['-i','../../assets/sfx/whoosh.mp3']
        filters.append(f'[{n+1+j}:a]volume=0.32,adelay={int(wt*1000)}|{int(wt*1000)}[w{j}]')
    labels=''.join(f'[v{i}]' for i in range(n))+'[mus]'+''.join(f'[w{j}]' for j in range(len(whoosh_at)))
    filters.append(f'{labels}amix=inputs={n+1+len(whoosh_at)}:normalize=0,loudnorm=I=-16:TP=-1.5:LRA=11,atrim=0:{total:.2f}[out]')
    subprocess.run(['ffmpeg','-y','-v','error']+inputs+['-filter_complex',';'.join(filters),'-map','[out]','-c:a','aac','-b:a','160k','audio/final.m4a'],check=True)
    print('audio mixed paragraph-wise')

if __name__=='__main__':
    durs=make_voice(); starts,total=build_html(durs); mix_audio(starts,total)
