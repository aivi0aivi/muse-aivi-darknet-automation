# -*- coding: utf-8 -*-
"""TeamViewer Short v2: dark neon, a word-related full-frame visual for every sentence.
Voice clips reused from the old project (same 28 sentences, Voice 1)."""
import os, subprocess, json
HERE = os.path.dirname(os.path.abspath(__file__)); os.chdir(HERE)

CAPS = [
 "TeamViewer <b>update</b> nahi kiya?",
 "<b>10/10</b> wali khami aapke PC ko khula chhod sakti hai!",
 "Ye chhoti warning nahi, ye <b>sabse ooncha</b> khatra score hai.",
 "TeamViewer <b>Remote, Tensor aur ONE</b> clients mein khamiyon ki chain mili hai.",
 "Iska <b>CVE number</b> hai 2026-125690.",
 "CVSS score poora <b>10.0</b> mila hai.",
 "Matlab network se affected device par <b>code chalaya</b> ja sakta tha.",
 "Jo app <b>madad</b> ke liye rakha tha, wahi galat haathon mein darwaza ban sakta tha.",
 "Achhi baat, company ke hisaab se <b>asli hamlo ka saboot</b> abhi nahi mila.",
 "Lekin saboot nahi mila matlab <b>khatra khatm</b> nahi hua.",
 "Company technical jaankari <b>update ke baad</b> share karegi.",
 "<b>DEX, Frontline aur Engage</b> is khami se affected nahi hain.",
 "Server ki taraf se kuch <b>suraksha</b> bhi lagayi gayi hai.",
 "Purana version ab sirf <b>pehle jude partner</b> hi accept karega.",
 "Naye connection ke liye <b>update zaroori</b> hoga.",
 "Yaad rakho, ye suraksha <b>update ki jagah</b> nahi le sakti.",
 "Asli ilaaj ek hi hai, turant <b>latest update</b> karo.",
 "Apne PC aur laptop par TeamViewer kholkar <b>update check</b> karo.",
 "Office ya startup hai to har system ki <b>list banakar</b> check karo.",
 "Koi purana system chhoota to wahi <b>kamzor kadi</b> ban sakta hai.",
 "Abhi update nahi ho sakta to app ya service <b>band rakho</b>.",
 "Kaam khatm hote hi remote access <b>khula mat chhodo</b>.",
 "Shak ho to <b>password badlo</b> aur anjaan connection ki jaanch karo.",
 "Remote tool suvidha hai, lekin <b>update ruka</b> to khatra ban jata hai.",
 "Aaj hi check karo, aapka TeamViewer <b>update hai ya nahi?</b>",
 "Comment mein likho, <b>updated ya purana</b>.",
 "Aisi aasan cyber security seekhne ke liye <b>AIVI DARKNET</b> ko subscribe karo.",
 "Milte hain agli video mein, apna system <b>update rakho</b>.",
]
TITLES = [
 "UPDATE NAHI<br><span class='red'>KIYA?</span>",
 "<span class='red'>10/10</span> WALI<br>KHAMI",
 "SABSE OONCHA<br><span class='red'>SCORE</span>",
 "KHAMIYON KI<br><span class='red'>CHAIN</span>",
 "CVE NUMBER<br><span class='red'>2026-125690</span>",
 "CVSS SCORE<br><span class='red'>10.0</span>",
 "CODE CHAL<br><span class='red'>SAKTA THA</span>",
 "MADAD YA<br><span class='red'>DARWAZA?</span>",
 "SABOOT<br><span class='cyan'>ABHI NAHI</span>",
 "KHATRA KHATM<br><span class='red'>NAHI HUA</span>",
 "UPDATE KE BAAD<br><span class='cyan'>JAANKARI</span>",
 "YE TEEN<br><span class='cyan'>SAFE HAIN</span>",
 "SERVER<br><span class='cyan'>SURAKSHA</span>",
 "PURANA PARTNER<br><span class='red'>HI CHALEGA</span>",
 "UPDATE<br><span class='cyan'>ZAROORI HAI</span>",
 "UPDATE KI JAGAH<br><span class='red'>NAHI LEGI</span>",
 "LATEST UPDATE<br><span class='cyan'>ABHI KARO</span>",
 "UPDATE CHECK<br><span class='cyan'>KARO</span>",
 "LIST BANAKAR<br><span class='cyan'>CHECK KARO</span>",
 "KAMZOR KADI<br><span class='red'>BAN SAKTI HAI</span>",
 "BAND<br><span class='red'>RAKHO</span>",
 "KHULA MAT<br><span class='red'>CHHODO</span>",
 "PASSWORD BADLO<br><span class='cyan'>JAANCH KARO</span>",
 "UPDATE RUKA<br><span class='red'>= KHATRA</span>",
 "UPDATED YA<br><span class='red'>PURANA?</span>",
 "COMMENT MEIN<br><span class='cyan'>LIKHO</span>",
 "<span class='cyan'>AIVI DARKNET</span><br>SUBSCRIBE KARO",
 "SYSTEM UPDATE<br><span class='cyan'>RAKHO</span>",
]

SCENES = r"""
<div class="scene" id="sc0"><div class="win card r" data-d="0">
 <div class="bbar"><i style="background:#ff4657"></i><i style="background:#ffe93c"></i><i style="background:#37f5c8"></i>TeamViewer</div>
 <div class="winbody"><div class="rowline"><span>🖥️ Tumhara PC</span><span class="badge-red pulse">PURANA VERSION</span></div>
 <div class="ver r" data-d=".25">Version: <s>purana</s> <span style="color:#ff5566">⚠ update pending</span></div>
 <div class="bigbtn r" data-d=".45">⬇ UPDATE KARO</div>
 <div class="r note" data-d=".65">Update button abhi tak dabaa hi nahi!</div></div></div></div>

<div class="scene" id="sc1"><div class="center">
 <div class="huge-num r" data-d="0">10.0</div>
 <div class="pcdoor card red-card r" data-d=".3"><div class="door-open">🚪</div><div class="pc-label">🖥️ PC KHULA PADAA HAI</div><div class="note red-t">koi bhi andar aa sakta hai?</div></div>
</div></div>

<div class="scene" id="sc2"><div class="win card red-card r" data-d="0"><div class="winbody">
 <div class="meter-title">⚠ KHATRA METER</div>
 <div class="meter"><div class="meter-fill fillbar"></div><div class="needle"></div></div>
 <div class="meter-scale"><span>0</span><span>5</span><span style="color:#ff4657">10 MAX</span></div>
 <div class="r stamp2" data-d=".5">SABSE OONCHA!</div>
 <div class="note r" data-d=".7">chhoti warning bilkul nahi hai</div></div></div></div>

<div class="scene" id="sc3"><div class="center">
 <div class="app-row">
  <div class="app card red-card r" data-d="0"><span class="ic">🔗</span>Remote<span class="warn-dot">⚠</span></div>
  <div class="app card red-card r" data-d=".2"><span class="ic">🏢</span>Tensor<span class="warn-dot">⚠</span></div>
  <div class="app card red-card r" data-d=".4"><span class="ic">1️⃣</span>ONE<span class="warn-dot">⚠</span></div></div>
 <div class="chain-line r" data-d=".55">🔗 🔗 khamiyon ki chain 🔗 🔗</div>
 <div class="note r" data-d=".72">teen clients, ek judi hui chain</div></div></div>

<div class="scene" id="sc4"><div class="idcard card r" data-d="0">
 <div class="id-head">🪪 KHAMI KI PEHCHAAN</div>
 <div class="type cve-type" data-d=".15" data-text="CVE-2026-125690"></div>
 <div class="underline fillbar"></div>
 <div class="r note" data-d=".6">ye number yaad rakho — isi khami ka naam hai</div></div></div>

<div class="scene" id="sc5"><div class="center">
 <div class="gauge r" data-d="0"><div class="gauge-num">10.0</div><div class="gauge-lab">CVSS SCORE</div></div>
 <div class="r stamp2" data-d=".45">POORA 10 / 10</div>
 <div class="note r" data-d=".65">isse ooncha score hota hi nahi</div></div></div>

<div class="scene" id="sc6"><div class="center">
 <div class="net-row r" data-d="0"><span class="node">🌐</span><span class="net-line">- - - ▶ - - - ▶</span><span class="node">🖥️</span></div>
 <div class="term card red-card r" data-d=".25">
  <div class="type r-t" data-d=".3" data-text="> network se connection..."></div>
  <div class="type y-t" data-d=".5" data-text="> device par code chal raha hai"></div>
  <div class="type r-t" data-d=".72" data-text="> ⚠ bina permission!"></div></div></div></div>

<div class="scene" id="sc7"><div class="center">
 <div class="two-row">
  <div class="half card r" data-d="0"><div class="half-ic">🤝</div><div class="half-lab cyan-t">MADAD<br>ke liye rakha</div></div>
  <div class="arrow-mid r" data-d=".35">➜</div>
  <div class="half card red-card r" data-d=".5"><div class="half-ic">🚪</div><div class="half-lab red-t">DARWAZA<br>galat haathon mein</div></div></div>
 <div class="note r" data-d=".72">wahi app, doosra chehra</div></div></div>

<div class="scene" id="sc8"><div class="win card r" data-d="0"><div class="winbody">
 <div class="meter-title">🔍 HAMLO KI REPORT</div>
 <div class="report-line r" data-d=".2">Asli hamle mile: <b class="cyan-t">0</b></div>
 <div class="report-line r" data-d=".4">Saboot mila: <b class="cyan-t">abhi nahi</b> <span class="badge-yel">ABHI</span></div>
 <div class="big-check r" data-d=".6">✔</div>
 <div class="note r" data-d=".75">company ke hisaab se — abhi tak</div></div></div></div>

<div class="scene" id="sc9"><div class="center">
 <div class="warn-tri r" data-d="0">⚠️</div>
 <div class="r stamp2" data-d=".35">KHATRA KHATM NAHI</div>
 <div class="note r" data-d=".6">saboot nahi mila ≠ safe ho gaya</div>
 <div class="r faded-tick" data-d=".75">✔ wala bharosa abhi mat karo</div></div></div>

<div class="scene" id="sc10"><div class="center">
 <div class="filecard card r" data-d="0"><div class="half-ic">🔒</div><div class="half-lab">TECHNICAL<br>JAANKARI</div><div class="blur-lines">▓▓▓▓▓▓▓▓<br>▓▓▓▓▓▓</div></div>
 <div class="r note-big" data-d=".45">⬇ pehle UPDATE, phir jaankari share hogi</div></div></div>

<div class="scene" id="sc11"><div class="center">
 <div class="app-row">
  <div class="app card safe-card r" data-d="0"><span class="ic">🛡️</span>DEX<span class="safe-lab">SAFE ✔</span></div>
  <div class="app card safe-card r" data-d=".2"><span class="ic">🛡️</span>Frontline<span class="safe-lab">SAFE ✔</span></div>
  <div class="app card safe-card r" data-d=".4"><span class="ic">🛡️</span>Engage<span class="safe-lab">SAFE ✔</span></div></div>
 <div class="note r" data-d=".65">ye teen is khami se affected nahi hain</div></div></div>

<div class="scene" id="sc12"><div class="center">
 <div class="server card r" data-d="0">
  <div class="srv-row"><span class="srv-dot"></span>SERVER 1</div>
  <div class="srv-row"><span class="srv-dot"></span>SERVER 2</div>
  <div class="srv-row"><span class="srv-dot"></span>SERVER 3</div>
  <div class="shield-ring r" data-d=".35">🛡️ 🔒 🔒 🔒</div></div>
 <div class="note r" data-d=".6">server taraf se suraksha lagayi gayi hai</div></div></div>

<div class="scene" id="sc13"><div class="win card r" data-d="0"><div class="winbody">
 <div class="meter-title">👥 PARTNER LIST</div>
 <div class="list-line r" data-d=".15"><span>Partner ID: 1001 (purana)</span><b class="cyan-t">✔ chalega</b></div>
 <div class="list-line r" data-d=".35"><span>Partner ID: 1002 (purana)</span><b class="cyan-t">✔ chalega</b></div>
 <div class="list-line r" data-d=".55"><span>Partner ID: 9999 (naya)</span><b class="red-t">✖ roka gaya</b></div>
 <div class="note r" data-d=".75">purana version = sirf pehle jude partner</div></div></div></div>

<div class="scene" id="sc14"><div class="center">
 <div class="net-row r" data-d="0"><span class="node">💻</span><span class="net-line red-t">- - - ✖ - - -</span><span class="node">🖥️</span></div>
 <div class="r stamp2 cyan-stamp" data-d=".35">NAYA CONNECTION? PEHLE UPDATE!</div>
 <div class="bigbtn r" data-d=".6">⬇ UPDATE ZAROORI</div></div></div>

<div class="scene" id="sc15"><div class="center">
 <div class="two-row">
  <div class="half card r" data-d="0"><div class="half-ic small-ic">🛡️</div><div class="half-lab">server suraksha<br><span class="red-t">kaafi nahi</span></div></div>
  <div class="arrow-mid r" data-d=".3">≠</div>
  <div class="half card safe-card r" data-d=".45"><div class="half-ic">⬇</div><div class="half-lab cyan-t">UPDATE<br>asli ilaaj</div></div></div>
 <div class="note r" data-d=".7">suraksha, update ki jagah nahi le sakti</div></div></div>

<div class="scene" id="sc16"><div class="win card safe-card r" data-d="0"><div class="winbody">
 <div class="meter-title cyan-t">⬇ LATEST UPDATE</div>
 <div class="progress-track"><div class="progress-fill fillbar"></div></div>
 <div class="r note-big" data-d=".4">turant update karo — yahi ek ilaaj hai</div>
 <div class="big-check r" data-d=".65">🛡️✔</div></div></div></div>

<div class="scene" id="sc17"><div class="center">
 <div class="two-row">
  <div class="half card r" data-d="0"><div class="half-ic">🖥️</div><div class="half-lab">PC par<br>TeamViewer kholo</div><div class="gear r" data-d=".4">⚙️ ✔</div></div>
  <div class="half card r" data-d=".2"><div class="half-ic">💻</div><div class="half-lab">Laptop par<br>bhi check karo</div><div class="gear r" data-d=".55">⚙️ ✔</div></div></div>
 <div class="note r" data-d=".72">dono par update check — abhi</div></div></div>

<div class="scene" id="sc18"><div class="win card r" data-d="0"><div class="winbody">
 <div class="meter-title">📋 OFFICE SYSTEM LIST</div>
 <div class="list-line r" data-d=".12"><span>🖥️ System 1 — reception</span><b class="cyan-t">✔ updated</b></div>
 <div class="list-line r" data-d=".3"><span>💻 System 2 — accounts</span><b class="cyan-t">✔ updated</b></div>
 <div class="list-line r" data-d=".48"><span>🖥️ System 3 — store</span><b class="yel-t">? check baki</b></div>
 <div class="list-line r" data-d=".66"><span>💻 System 4 — boss cabin</span><b class="yel-t">? check baki</b></div>
 <div class="note r" data-d=".82">har system list mein, koi chhoote nahi</div></div></div></div>

<div class="scene" id="sc19"><div class="center">
 <div class="chain-big r" data-d="0">⛓️<span class="crack">💥</span>⛓️</div>
 <div class="r stamp2" data-d=".35">EK PURANA SYSTEM = KAMZOR KADI</div>
 <div class="note r" data-d=".62">chain wahi se tootti hai jahan kadi kamzor ho</div></div></div>

<div class="scene" id="sc20"><div class="center">
 <div class="power-btn r" data-d="0">⏻</div>
 <div class="r stamp2" data-d=".35">APP / SERVICE BAND RAKHO</div>
 <div class="note r" data-d=".62">update nahi ho sakta? to chalu bhi mat rakho</div></div></div>

<div class="scene" id="sc21"><div class="center">
 <div class="door-closed card safe-card r" data-d="0"><div class="half-ic">🚪🔒</div><div class="half-lab cyan-t">REMOTE ACCESS BAND</div></div>
 <div class="r note-big" data-d=".45">kaam khatm = darwaza band, taala laga ✔</div></div></div>

<div class="scene" id="sc22"><div class="win card r" data-d="0"><div class="winbody">
 <div class="meter-title">🔑 PASSWORD BADLO</div>
 <div class="field r" data-d=".15">naya password: <span class="yel-t">••••••••••</span></div>
 <div class="list-line r" data-d=".4"><span>🔍 Anjaan connection?</span><b class="red-t">jaanch karo</b></div>
 <div class="list-line r" data-d=".6"><span>📜 Connection history</span><b class="yel-t">check karo</b></div>
 <div class="note r" data-d=".8">shak ho to dono kaam turant</div></div></div></div>

<div class="scene" id="sc23"><div class="center">
 <div class="two-row">
  <div class="half card safe-card r" data-d="0"><div class="half-ic">🛋️</div><div class="half-lab cyan-t">SUVIDHA<br>remote kaam aasan</div></div>
  <div class="half card red-card r" data-d=".3"><div class="half-ic">⏸️</div><div class="half-lab red-t">UPDATE RUKA<br>= KHATRA</div></div></div>
 <div class="note r" data-d=".62">suvidha tabhi, jab update chalta rahe</div></div></div>

<div class="scene" id="sc24"><div class="center">
 <div class="half-ic r" data-d="0" style="font-size:200px">🖥️❓</div>
 <div class="two-row" style="margin-top:20px">
  <div class="choice-btn safe-btn r" data-d=".3">✔ UPDATED</div>
  <div class="choice-btn old-btn r" data-d=".5">⚠ PURANA</div></div>
 <div class="note r" data-d=".72">aaj hi check karo, tumhara kaunsa hai?</div></div></div>

<div class="scene" id="sc25"><div class="center">
 <div class="comment-bubble card r" data-d="0"><div class="comment-head">💬 Comment</div>
 <div class="type comment-type" data-d=".2" data-text="updated / purana"></div></div>
 <div class="note r" data-d=".6">neeche comment mein likho 👇</div></div></div>

<div class="scene" id="sc26"><div class="center">
 <div class="brand r" data-d="0">AIVI<br>DARKNET</div>
 <div class="sub-btn r" data-d=".35">SUBSCRIBE ▶</div>
 <div class="note r" data-d=".62">aasan cyber security, roz seekho 🛡️</div></div></div>

<div class="scene" id="sc27"><div class="center">
 <div class="half-ic r" data-d="0" style="font-size:230px">🖥️🛡️</div>
 <div class="r stamp2 cyan-stamp" data-d=".35">SYSTEM UPDATE RAKHO ✔</div>
 <div class="note r" data-d=".62">milte hain agli video mein 👋</div></div></div>
"""

TEMPLATE = r"""<!doctype html><html><head><meta charset="UTF-8">
<style>
@font-face{font-family:Cond;src:url(fonts/NotoSansDisplay-CondensedBold.ttf)}
@font-face{font-family:SansB;src:url(fonts/NotoSans-Bold.ttf)}
*{margin:0;padding:0;box-sizing:border-box}
html,body{width:1080px;height:1920px;overflow:hidden;background:#02030a;font-family:SansB,sans-serif;color:#eaf9ff}
#bg{position:absolute;inset:0;background:
 radial-gradient(ellipse 900px 700px at 15% 30%,rgba(0,90,255,.35),transparent 60%),
 radial-gradient(ellipse 900px 700px at 88% 62%,rgba(255,30,60,.30),transparent 60%),
 linear-gradient(180deg,#03061a,#010208 60%,#05010d)}
#grid{position:absolute;inset:0;background:
 repeating-linear-gradient(0deg,rgba(0,229,255,.07) 0 2px,transparent 2px 90px),
 repeating-linear-gradient(90deg,rgba(0,229,255,.07) 0 2px,transparent 2px 90px)}
#progress{position:absolute;top:0;left:0;height:10px;width:1080px;background:linear-gradient(90deg,#00e5ff,#ff2a3c);transform-origin:left;z-index:60;box-shadow:0 0 18px #00e5ff}
#badge{position:absolute;top:50px;left:56px;z-index:60;font-size:36px;letter-spacing:3px;color:#aef3ff;text-shadow:0 0 16px #00c8ff}
#badge i{display:inline-block;width:20px;height:20px;border-radius:50%;background:#ff2a3c;box-shadow:0 0 16px #ff2a3c;margin-right:14px}
#topic{position:absolute;top:122px;left:56px;z-index:60;font-size:30px;color:#7df3ff;border:2px solid rgba(0,229,255,.6);padding:10px 26px;border-radius:999px;background:rgba(0,40,70,.55)}
#title{position:absolute;top:205px;left:20px;right:20px;text-align:center;z-index:55;font-family:Cond;text-transform:uppercase;line-height:.98;font-size:112px;text-shadow:0 0 26px rgba(0,200,255,.8),0 6px 30px #000}
#title .red{color:#ff4657;text-shadow:0 0 26px rgba(255,42,60,.95),0 6px 30px #000}
#title .cyan{color:#3df2ff}
.scene{position:absolute;left:0;right:0;top:500px;height:780px;z-index:40;display:none}
#caption{position:absolute;top:1300px;left:0;right:0;text-align:center;z-index:55;padding:0 44px}
#caption span{display:inline-block;background:rgba(2,12,26,.9);border:2px solid rgba(0,229,255,.45);font-size:47px;line-height:1.28;padding:20px 38px;border-radius:26px;max-width:950px;box-shadow:0 0 26px rgba(0,180,255,.3)}
#caption b{color:#ffe93c}
.card{background:rgba(3,18,38,.92);border:3px solid rgba(0,229,255,.55);border-radius:34px;box-shadow:0 0 44px rgba(0,180,255,.35),inset 0 0 60px rgba(0,80,160,.25)}
.red-card{border-color:rgba(255,60,80,.7);box-shadow:0 0 44px rgba(255,40,60,.4)}
.safe-card{border-color:rgba(55,245,200,.65);box-shadow:0 0 44px rgba(55,245,200,.3)}
.center{text-align:center;padding:10px 40px}
.win{width:940px;margin:20px auto 0;overflow:hidden}
.bbar{background:rgba(0,60,110,.7);padding:22px 30px;font-size:38px;color:#aef3ff;text-align:left}
.bbar i{display:inline-block;width:24px;height:24px;border-radius:50%;margin-right:14px}
.winbody{padding:44px 48px 50px;text-align:center}
.rowline{display:flex;justify-content:space-between;align-items:center;font-size:50px}
.badge-red{background:#ff2a3c;color:#fff;font-size:34px;padding:12px 24px;border-radius:999px;box-shadow:0 0 30px rgba(255,42,60,.8)}
.badge-yel{background:#ffe93c;color:#111;font-size:32px;padding:6px 20px;border-radius:999px}
.ver{font-size:46px;margin:44px 0}
.bigbtn{background:linear-gradient(90deg,#00b4ff,#37f5c8);color:#02131f;border-radius:24px;padding:34px;font-size:56px;box-shadow:0 0 44px rgba(0,200,255,.65);margin:10px 30px}
.note{font-size:42px;color:#a8d8ea;margin-top:36px}
.note-big{font-size:50px;margin-top:44px;color:#dff6ff}
.red-t{color:#ff5566}.cyan-t{color:#37f5c8}.yel-t{color:#ffe93c}
.huge-num{font-family:Cond;font-size:330px;line-height:1;color:#ff4657;text-shadow:0 0 70px rgba(255,42,60,.9)}
.pcdoor{width:860px;margin:26px auto 0;padding:36px}
.door-open{font-size:150px}.pc-label{font-size:54px;margin-top:14px}
.meter-title{font-size:52px;letter-spacing:2px;margin-bottom:40px}
.meter{position:relative;height:90px;border-radius:999px;background:linear-gradient(90deg,#37f5c8,#ffe93c,#ff7a3c,#ff2a3c);overflow:visible;box-shadow:0 0 40px rgba(255,42,60,.5)}
.meter-fill{position:absolute;inset:0;border-radius:999px;background:rgba(2,8,20,.55);transform-origin:right}
.needle{position:absolute;left:50%;bottom:-26px;width:10px;height:150px;background:#fff;border-radius:6px;transform-origin:bottom center;box-shadow:0 0 18px #fff}
.meter-scale{display:flex;justify-content:space-between;font-size:42px;margin-top:44px}
.stamp2{display:inline-block;border:6px solid #ff2a3c;color:#ff4657;font-family:Cond;font-size:72px;padding:10px 36px;transform:rotate(-4deg);border-radius:16px;text-shadow:0 0 22px rgba(255,42,60,.8);margin-top:48px}
.cyan-stamp{border-color:#37f5c8;color:#37f5c8;text-shadow:0 0 22px rgba(55,245,200,.8)}
.app-row{display:flex;justify-content:center;gap:34px;margin-top:60px}
.app{width:292px;padding:44px 0 36px;text-align:center;font-size:46px;position:relative}
.app .ic{font-size:110px;display:block;margin-bottom:16px}
.warn-dot{display:block;font-size:52px;margin-top:14px}
.safe-lab{display:block;font-size:36px;color:#37f5c8;margin-top:14px}
.chain-line{font-size:52px;margin-top:70px;color:#ff8a96}
.idcard{width:920px;margin:90px auto 0;padding:60px 50px;text-align:center}
.id-head{font-size:46px;letter-spacing:3px;color:#7df3ff}
.cve-type{font-family:monospace;font-size:84px;color:#ffe93c;margin:50px 0 24px;text-shadow:0 0 30px rgba(255,220,0,.7);min-height:110px}
.underline{height:10px;background:linear-gradient(90deg,#00e5ff,#ff2a3c);border-radius:6px;width:0;margin:0 auto}
.gauge{width:560px;height:560px;border-radius:50%;margin:10px auto 0;border:26px solid #ff2a3c;box-shadow:0 0 70px rgba(255,42,60,.65),inset 0 0 70px rgba(255,42,60,.3);display:flex;flex-direction:column;align-items:center;justify-content:center}
.gauge-num{font-family:Cond;font-size:240px;line-height:1;color:#ff4657;text-shadow:0 0 50px rgba(255,42,60,.9)}
.gauge-lab{font-size:44px;letter-spacing:4px;color:#aef3ff}
.net-row{display:flex;align-items:center;justify-content:center;gap:26px;margin-top:40px}
.node{font-size:170px}.net-line{font-size:64px;color:#3df2ff;letter-spacing:4px}
.term{width:940px;margin:44px auto 0;padding:44px 48px;font-family:monospace;font-size:46px;line-height:1.8;text-align:left;min-height:330px}
.term .type{min-height:82px}
.two-row{display:flex;justify-content:center;align-items:stretch;gap:30px;margin-top:50px}
.half{width:400px;padding:50px 26px;text-align:center}
.half-ic{font-size:170px}.small-ic{font-size:110px}
.half-lab{font-size:48px;line-height:1.3;margin-top:22px}
.arrow-mid{align-self:center;font-size:90px;color:#ffe93c}
.report-line{font-size:52px;margin:34px 0}
.big-check{font-size:150px;color:#37f5c8;text-shadow:0 0 44px rgba(55,245,200,.8)}
.warn-tri{font-size:300px;text-shadow:0 0 60px rgba(255,220,0,.8)}
.faded-tick{font-size:42px;color:#7d93a5;margin-top:34px}
.filecard{width:640px;margin:30px auto 0;padding:54px 30px}
.blur-lines{font-size:52px;color:#4d6b82;margin-top:30px;letter-spacing:6px}
.server{width:780px;margin:30px auto 0;padding:48px 54px;text-align:left}
.srv-row{font-size:52px;padding:26px 0;border-bottom:2px solid rgba(0,229,255,.3)}
.srv-dot{display:inline-block;width:26px;height:26px;border-radius:50%;background:#37f5c8;box-shadow:0 0 16px #37f5c8;margin-right:24px}
.shield-ring{font-size:76px;text-align:center;margin-top:40px}
.list-line{display:flex;justify-content:space-between;gap:20px;font-size:45px;padding:26px 6px;border-bottom:2px solid rgba(0,229,255,.25);text-align:left}
.progress-track{height:64px;border-radius:999px;background:rgba(255,255,255,.1);border:3px solid rgba(55,245,200,.6);overflow:hidden;margin:20px 0}
.progress-fill{height:100%;width:0;background:linear-gradient(90deg,#00b4ff,#37f5c8);box-shadow:0 0 30px rgba(55,245,200,.8)}
.gear{font-size:80px;margin-top:26px}
.chain-big{font-size:260px;margin-top:40px}.crack{font-size:170px}
.power-btn{width:400px;height:400px;border-radius:50%;margin:30px auto 0;border:20px solid #ff2a3c;color:#ff4657;font-size:230px;line-height:360px;box-shadow:0 0 70px rgba(255,42,60,.65)}
.door-closed{width:820px;margin:50px auto 0;padding:60px 30px}
.field{background:rgba(255,255,255,.08);border:2px solid rgba(255,255,255,.35);border-radius:20px;padding:30px;font-size:48px;margin:10px 0 30px;text-align:left}
.choice-btn{width:420px;padding:44px 0;font-size:58px;border-radius:26px;text-align:center}
.safe-btn{background:linear-gradient(90deg,#00b47a,#37f5c8);color:#02131f;box-shadow:0 0 44px rgba(55,245,200,.6)}
.old-btn{background:linear-gradient(90deg,#ff7a3c,#ffe93c);color:#1f1202;box-shadow:0 0 44px rgba(255,200,0,.55)}
.comment-bubble{width:880px;margin:80px auto 0;padding:54px;text-align:left;border-radius:44px}
.comment-head{font-size:46px;color:#7df3ff;margin-bottom:30px}
.comment-type{font-size:72px;color:#ffe93c;min-height:100px}
.brand{font-family:Cond;font-size:210px;line-height:.95;color:#3df2ff;text-shadow:0 0 60px rgba(0,200,255,.9)}
.sub-btn{width:640px;margin:56px auto 0;text-align:center;font-family:Cond;font-size:84px;padding:34px 0;border-radius:28px;background:linear-gradient(90deg,#ff2a3c,#c4002e);box-shadow:0 0 54px rgba(255,42,60,.7)}
</style></head><body>
<div id="bg"></div><div id="grid"></div><div id="progress"></div>
<div id="badge"><i></i>AIVI DARKNET</div><div id="topic">TEAMVIEWER • CVSS 10.0</div>
<div id="title"></div>
__SCENES__
<div id="caption"><span></span></div>
<script>
const STARTS=__STARTS__, DURS=__DURS__, TOTAL=__TOTAL__, CAPS=__CAPS__, TITLES=__TITLES__;
const clamp=x=>Math.max(0,Math.min(1,x));
const ease=x=>1-Math.pow(1-clamp(x),3);
window.renderAt=function(t){
  document.getElementById('progress').style.transform='scaleX('+(t/TOTAL)+')';
  let idx=0; for(let i=0;i<STARTS.length;i++) if(t>=STARTS[i]) idx=i;
  const p=clamp((t-STARTS[idx])/Math.max(DURS[idx],0.1));
  document.getElementById('title').innerHTML=TITLES[idx];
  const tp=ease(p*4);
  document.getElementById('title').style.transform='scale('+(0.85+0.15*tp)+')';
  document.getElementById('title').style.opacity=tp;
  document.querySelector('#caption span').innerHTML=CAPS[idx];
  for(let i=0;i<STARTS.length;i++){
    const sc=document.getElementById('sc'+i);
    sc.style.display=(i===idx)?'block':'none';
    if(i!==idx) continue;
    sc.style.transform='scale('+(1+0.04*p)+')';
    sc.querySelectorAll('.r').forEach(el=>{
      const d=parseFloat(el.dataset.d||0), q=ease((p-d)/0.22);
      el.style.opacity=q;
      const rot=el.classList.contains('stamp2')?' rotate(-4deg)':'';
      el.style.transform='translateY('+((1-q)*70)+'px) scale('+(0.88+0.12*q)+')'+rot;
    });
    sc.querySelectorAll('.type').forEach(el=>{
      const d=parseFloat(el.dataset.d||0), full=el.dataset.text;
      const n=Math.floor(clamp((p-d)/0.25)*full.length);
      el.textContent=full.slice(0,n)+(n<full.length&&n>0?'▌':'');
    });
    sc.querySelectorAll('.fillbar').forEach(el=>{
      if(el.classList.contains('meter-fill')) el.style.transform='scaleX('+(1-ease(p*1.4))+')';
      else el.style.width=(ease(p*1.3)*100)+'%';
    });
    sc.querySelectorAll('.needle').forEach(el=>{
      el.style.transform='translateX(-50%) rotate('+(-78+156*ease(p*1.3))+'deg)';
    });
    sc.querySelectorAll('.pulse').forEach(el=>{
      el.style.transform='scale('+(1+0.08*Math.sin(t*7))+')';
    });
  }
};
window.__ready=true;
</script></body></html>"""

def mix_audio(starts, total):
    inputs, filters = [], []
    n = len(starts)
    for i, st in enumerate(starts):
        inputs += ['-i', f'audio/s{i+1:02d}.mp3']
        filters.append(f'[{i}:a]adelay={int(st*1000)}|{int(st*1000)}[v{i}]')
    inputs += ['-stream_loop', '-1', '-i', '../../assets/music/soft-pad-night.mp3']
    filters.append(f'[{n}:a]volume=0.09,atrim=0:{total:.2f}[mus]')
    whoosh = [starts[1], starts[6], starts[16], starts[24]]
    for j, wt in enumerate(whoosh):
        inputs += ['-i', '../../assets/sfx/whoosh.mp3']
        filters.append(f'[{n+1+j}:a]volume=0.25,adelay={int(wt*1000)}|{int(wt*1000)}[w{j}]')
    labels = ''.join(f'[v{i}]' for i in range(n)) + '[mus]' + ''.join(f'[w{j}]' for j in range(len(whoosh)))
    filters.append(f'{labels}amix=inputs={n+1+len(whoosh)}:normalize=0,loudnorm=I=-16:TP=-1.5:LRA=11,atrim=0:{total:.2f}[out]')
    subprocess.run(['ffmpeg', '-y', '-v', 'error'] + inputs + ['-filter_complex', ';'.join(filters),
        '-map', '[out]', '-c:a', 'aac', '-b:a', '160k', 'audio/final.m4a'], check=True)
    print('audio mixed')

if __name__ == '__main__':
    tm = json.load(open('timings.json'))
    starts, durs, total = tm['starts'], tm['durs'], tm['total']
    assert len(starts) == 28 == len(CAPS) == len(TITLES)
    html = (TEMPLATE.replace('__SCENES__', SCENES)
        .replace('__STARTS__', json.dumps(starts)).replace('__DURS__', json.dumps(durs))
        .replace('__TOTAL__', str(total))
        .replace('__CAPS__', json.dumps(CAPS, ensure_ascii=False))
        .replace('__TITLES__', json.dumps(TITLES, ensure_ascii=False)))
    assert 'CYBER SECURITY • HINDI MEIN' not in html and '🩹' not in html
    open('index.html', 'w', encoding='utf-8').write(html)
    print('html built, total', total)
    mix_audio(starts, total)
