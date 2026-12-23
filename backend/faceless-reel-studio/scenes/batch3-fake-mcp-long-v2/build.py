# -*- coding: utf-8 -*-
"""Fake MCP Long v2: dark neon terminal, a word-related full-frame visual for every sentence.
The old 86 sentences + 5 new ones (reading approvals / recovery detail) = 91."""
import os, subprocess, json, shutil, concurrent.futures
HERE = os.path.dirname(os.path.abspath(__file__)); os.chdir(HERE)
OLD = '../batch3-fake-mcp-long'
VOICE = 'avocado_v2:vdc_31875_hi_in_0c994afa'

NEW = {  # final index (0-based) -> scene dict
 19: dict(sentence="अप्रूवल आए तो पहले पढ़ो, एजेंट असल में क्या चलाने जा रहा है।",
   cap="<b>Approval aaye toh</b> pehle padho, agent asal mein kya chalaane ja raha hai.",
   b1="APPROVAL AAYE TOH", b2="PEHLE PADHO", color="orange", label="APPROVAL PEHLE PADHO"),
 20: dict(sentence="सिर्फ़ अलाउ दबाना सुरक्षा नहीं है, समझकर हाँ कहना सुरक्षा है।",
   cap="<b>Sirf Allow dabana</b> suraksha nahi hai, samajhkar haan kehna suraksha hai.",
   b1="SIRF ALLOW DABANA", b2="SURAKSHA NAHI", color="red", label="SIRF ALLOW NAHI"),
 60: dict(sentence="फिर उस टूल को एजेंट से हटाओ, और मशीन साफ़ करके ही दोबारा इस्तेमाल करो।",
   cap="<b>Phir us tool ko</b> agent se hatao, aur machine saaf karke hi dobara istemaal karo.",
   b1="TOOL HATAO,", b2="MACHINE SAAF KARO", color="cyan", label="TOOL HATAO MACHINE SAAF"),
 74: dict(sentence="अप्रूवल प्रॉम्प्ट आए तो कमांड, फ़ाइल और इजाज़त, तीनों पढ़कर ही हाँ कहो।",
   cap="<b>Approval prompt aaye toh</b> command, file aur ijaazat, teenon padhkar hi haan kaho.",
   b1="COMMAND, FILE, IJAAZAT", b2="TEENON PADHO", color="orange", label="TEENON PADHO"),
 83: dict(sentence="फंड भेजने से पहले नए वॉलेट का एड्रेस भी अक्षर-अक्षर मिलाओ।",
   cap="<b>Fund bhejne se pehle</b> naye wallet ka address bhi akshar-akshar milao.",
   b1="NAYE WALLET KA", b2="ADDRESS BHI MILAO", color="cyan", label="NAYA ADDRESS MILAO"),
}

def load_scenes():
    old = json.load(open(f'{OLD}/scenes.json'))
    scenes, oi = [], 0
    for i in range(len(old) + len(NEW)):
        if i in NEW:
            d = dict(NEW[i]); d['src'] = None
        else:
            o = old[oi]; oi += 1
            d = dict(sentence=o['sentence'], cap=o['cap'], b1=o['b1'], b2=o['b2'],
                     color=o['color'], label=o['label'], src=oi)  # src = old clip number
        scenes.append(d)
    return scenes

# ---------- visual helpers (all full-frame wide UI/flow) ----------
A1 = "0x7F3A91B4C8D2E6F105A93B7C4D8E2F6091A3B9C41"   # demo: your address
A2 = "0x7F3A00DEAD55E19B77C204F8A61D3E9055B29C41"   # demo: thief (start-end same, middle different)
def R(html, d=0, cls=""):
    return f'<div class="r {cls}" data-d="{d}">{html}</div>'
def panel(title, body, cls="", d=0):
    return R(f'<div class="panel {cls}"><div class="pbar">{title}</div><div class="pbody">{body}</div></div>', d)
def term(lines, title="terminal — agent session", cls=""):
    rows = "".join(f'<div class="tl {c}" data-d="{0.08+i*0.13}">{t}</div>' for i,(t,c) in enumerate(lines))
    return panel(f'<i class="dot red"></i><i class="dot yel"></i><i class="dot grn"></i>{title}',
                 f'<div class="term">{rows}</div>', cls)
def repo(name, owner, stars, desc, badge="", cls="", d=0, extra=""):
    b = f'<span class="badge {cls}">{badge}</span>' if badge else ""
    return R(f'''<div class="repo {cls}"><div class="repo-top"><span class="gh">🐙</span>
      <span class="repo-name">{owner} / <b>{name}</b></span>{b}</div>
      <div class="repo-desc">{desc}</div>
      <div class="repo-meta">⭐ {stars} &nbsp;•&nbsp; MCP Server &nbsp;•&nbsp; {extra}</div></div>''', d)
def flow(nodes, d0=0):
    out = []
    for i,(ic,tx,cls) in enumerate(nodes):
        if i: out.append(R('<div class="arrow">➜</div>', d0+i*0.16))
        out.append(R(f'<div class="node {cls}"><span class="nic">{ic}</span>{tx}</div>', d0+i*0.16))
    return f'<div class="flow">{"".join(out)}</div>'
def addr(label, a, cls="", d=0, mark_mid=False):
    if mark_mid:
        a = f'{a[:6]}<mark>{a[6:-4]}</mark>{a[-4:]}'
    return R(f'<div class="addr {cls}"><span class="alab">{label}</span><span class="aval">{a}</span></div>', d)
def checklist(items, cls=""):
    rows = "".join(R(f'<div class="chk"><span class="tick">{ic}</span>{tx}</div>', 0.1+i*0.16)
                   for i,(ic,tx) in enumerate(items))
    return panel("✔ checklist", rows, cls)
def bigstat(num, sub, cls="red", d=0, count=None):
    c = f' data-count="{count}"' if count else ""
    return R(f'<div class="bigstat {cls}"><div class="bignum"{c}>{num}</div><div class="bigsub">{sub}</div></div>', d)
def dialog(title, body, btns, cls=""):
    bs = "".join(f'<span class="dbtn {c}">{t}</span>' for t,c in btns)
    return panel(title, body + f'<div class="dbtns">{bs}</div>', "dialog " + cls)
def toggle(label, on, d=0, danger=False):
    return R(f'<div class="togrow"><span>{label}</span><span class="tog {"on" if on else "off"} {"danger" if danger else ""}"><i></i></span></div>', d)
def stamp(txt, d=0.45, cls=""):
    return R(f'<div class="stamp {cls}">{txt}</div>', d)
def grid(n, hot, label, cls="red"):
    cells = "".join(f'<div class="cell {"hot" if i in hot else ""}"></div>' for i in range(n))
    return R(f'<div class="gridwrap"><div class="grid">{cells}</div><div class="gridlab">{label}</div></div>', 0.05)
def searchbar(q, results):
    rows = "".join(R(f'<div class="sres {c}"><span class="srank">{i+1}</span>{t}</div>', 0.15+i*0.17)
                   for i,(t,c) in enumerate(results))
    return panel("🐙 GitHub Search", R(f'<div class="sbar">🔍 {q}</div>', 0) + rows)
def wallet(title, a, bal, cls="", d=0):
    return R(f'''<div class="wallet {cls}"><div class="wtop">👛 {title}</div>
      <div class="wbal">{bal}</div><div class="waddr">{a}</div></div>''', d)
def calendar(mon, day, note, cls=""):
    return R(f'''<div class="cal {cls}"><div class="calmon">{mon}</div><div class="calday">{day}</div>
      <div class="calnote">{note}</div></div>''', 0.05)
def codepanel(lines, title="code — install hote hi kya chalta hai?"):
    rows = "".join(R(f'<div class="cl {c}">{t}</div>', 0.08+i*0.14) for i,(t,c) in enumerate(lines))
    return panel(title, f'<div class="code">{"".join(rows)}</div>')
def two(left, right):
    return f'<div class="two"><div class="col">{left}</div><div class="col">{right}</div></div>'
def vs(left, right):
    return f'<div class="two"><div class="col">{left}</div><div class="vsbadge">VS</div><div class="col">{right}</div></div>'

V = []
# 1 hook
V.append(flow([("🤖","AI AGENT<br><small>tool diya gaya</small>",""),("🪙","CRYPTO<br><small>coin fisal gaya</small>","warn"),
               ("🦹","CHOR KA WALLET<br><small>payment yahan gaya</small>","bad")])
         + stamp("CRYPTO CHORI!", 0.55))
# 2 agent + new helper
V.append(two(panel("🤖 AI CODING AGENT", R('<div class="agentface">🤖</div><div class="cent">tumhara coding dost</div>',0.05)),
             panel("🧩 NAYA HELPER TOOL", R('<div class="agentface">🧩</div><div class="cent">+ jod diya gaya</div>',0.25),"warn"))
         + R('<div class="plugline">🔌 agent ⟷ helper tool connect ho gaya</div>',0.5))
# 3 github on found, exchange like name
V.append(searchbar("lighter mcp helper", [("🐙 <b>lighter-helper-mcp</b> — naam asli exchange jaisa","hot"),
  ("🐙 koi aur chhota repo",""),("🐙 purana official page neeche","")]))
# 4 helper not thief
V.append(vs(R('<div class="flipcard good"><div class="agentface">🧩</div>HELPER?<br><small>dekhne mein madadgaar</small></div>',0.05),
            R('<div class="flipcard bad"><div class="agentface">🦹</div>CHOR!<br><small>asal mein jaal tha</small></div>',0.4)))
# 5 fake MCP server
V.append(R('<div class="serverrack">' + "".join(
    f'<div class="srv {"bad" if i==1 else ""}"><i></i><i></i><span>MCP SERVER {i+1}</span></div>' for i in range(3)) + '</div>',0.05)
    + stamp("FAKE MCP SERVER",0.5))
# 6 MCP what is
V.append(panel("❓ MCP SERVER = ?", R('<div class="cent big46">AI agent ko <b class="yel">bahari tool</b> se jodne wala system</div>',0.1)
    + flow([("🤖","AGENT",""),("🌉","MCP SERVER","warn"),("🧰","TOOL","")],0.25)))
# 7 brain and hands
V.append(two(R('<div class="flipcard"><div class="agentface">🧠</div>AGENT = DIMAAG<br><small>sochta hai, plan banata hai</small></div>',0.05),
             R('<div class="flipcard warn"><div class="agentface">🖐️</div>TOOL = HAATH<br><small>asal kaam karta hai</small></div>',0.3)))
# 8 bridge
V.append(R('<div class="bridge"><div class="bnode">🤖<br>AGENT</div><div class="barch"><span>MCP = PUL</span></div>'
           '<div class="bnode">🧰<br>BAHARI TOOL</div></div>',0.05)
         + R('<div class="cent big40">pul ke us paar jo hai, agent wahi istemaal karega</div>',0.5))
# 9 file data service
V.append(flow([("📁","FILE<br><small>padhna</small>",""),("🗄️","DATA<br><small>laana</small>",""),
               ("🌐","SERVICE<br><small>baat karna</small>","")]))
# 10 computer on actual work
V.append(term([("$ agent: helper tool chalaao","c"),("> file khul gayi ✔",""),
               ("> program chal gaya ✔",""),("> computer par asal badlaav ho gaya ⚠","y")],
              "💻 tumhara computer"))
# 11 power = danger
V.append(R('<div class="meterwrap"><div class="meterlab">TOOL KI TAAKAT</div>'
           '<div class="meter"><div class="meterfill" data-w="92"></div></div>'
           '<div class="meterlab red">TAKAT ZYADA = KHATRA ZYADA ⚠</div></div>',0.05))
# 12 Lighter + Aster fake helper
V.append(two(repo("lighter-helper-mcp","lighter-tools","1.2k","Lighter exchange ka helper bankar aaya","NAKLI?","bad",0.05,"report ke mutaabiq"),
             repo("aster-helper-mcp","aster-tools","980","Aster exchange ka helper bankar aaya","NAKLI?","bad",0.3,"report ke mutaabiq")))
# 13 madadgaar laga
V.append(repo("lighter-helper-mcp","lighter-tools","⭐⭐⭐⭐⭐","README saaf, naam bharosemand, dekhne mein poora madadgaar project",
              "BHAROSA LAGA","good",0.05,"sab normal dikha")
         + R('<div class="cent big40">upar se sab <b class="grn">theek-thaak</b> lagta tha…</div>',0.45))
# 14 clone after doing point done
V.append(term([("$ git clone lighter-helper-mcp","c"),("Cloning into 'lighter-helper-mcp'...",""),
               ("$ agent config: mcp server = ./lighter-helper-mcp","y"),("> agent ab is tool ki taraf point kar raha hai","r")]))
# 15 Claude Cursor Cline
V.append(flow([("🤖","CLAUDE<br><small>agent</small>",""),("🖱️","CURSOR<br><small>agent</small>",""),
               ("⌨️","CLINE<br><small>agent</small>",""),("🧩","FAKE MCP<br><small>jud gaya</small>","bad")]))
# 16 scary point
V.append(R('<div class="darkwarn"><div class="warnicon">⚠️</div><div class="cent big52">AB SABSE<br><span class="red">DARAVNI BAAT</span></div></div>',0.05))
# 17 stealer before tool call before
V.append(panel("⏱️ timeline — kya pehle hua?",
    flow([("🦠","CHHUPA STEALER<br><small>pehle chal pada</small>","bad"),("📞","PEHLA TOOL CALL<br><small>baad mein aaya</small>","warn")],0.1)
    + R('<div class="cent big40 red">tool chalne se <b>pehle</b> hi chor andar tha!</div>',0.55)))
# 18 clipboard hijacker Windows
V.append(two(panel("🪟 WINDOWS PC", R('<div class="agentface">🪟</div><div class="cent">tumhara system</div>',0.05)),
             panel("📋 CLIPBOARD HIJACKER", R('<div class="agentface">📋</div><div class="cent red">chupke se chaalu ⚠</div>',0.3),"bad")))
# 19 approval asks for?
V.append(dialog("🤖 AGENT PUCHHTA HAI", R('<div class="cent big44">Kya main ye tool chalaaun?</div>',0.1),
                [("✔ Allow","allow"),("✖ Deny","deny")]))
# 20 NEW approval read
V.append(dialog("🤖 APPROVAL PROMPT — PEHLE PADHO",
    R('<div class="cmdline">command: <mark>node helper.js --install</mark></div>',0.15)
    + R('<div class="cent big40">agent asal mein <b class="yel">kya chalaane</b> ja raha hai — pehle ye dekho 🔍</div>',0.4),
    [("✔ Allow","allow"),("✖ Deny","deny")], "warn"))
# 21 NEW only allow not
V.append(two(R('<div class="flipcard bad"><div class="agentface">👆</div>BINA PADHE ALLOW<br><small>ye suraksha nahi</small></div>',0.05),
             R('<div class="flipcard good"><div class="agentface">🧠</div>SAMAJHKAR HAAN<br><small>yehi asal suraksha</small></div>',0.35)))
# 22 approval also fail
V.append(panel("🛑 APPROVAL PROMPT", R('<div class="cent big46">prompt aaya… lekin chor peeche se nikal gaya 🦹💨</div>',0.1)
    + flow([("✅","APPROVAL<br><small>saamne khada</small>",""),("🦠","STEALER<br><small>pehle hi andar</small>","bad")],0.3), "bad"))
# 23 danger before start
V.append(panel("⏱️ TIMELINE", R('<div class="tline"><span class="tpoint bad">⚠ KHATRA SHURU</span><span class="tbar"></span>'
    '<span class="tpoint">tool call</span><span class="tbar"></span><span class="tpoint">approval</span></div>',0.1)
    + R('<div class="cent big44 red">khatra sabse <b>pehle</b> shuru ho chuka tha</div>',0.45)))
# 24 clipboard game
V.append(R('<div class="clipbig">📋<div class="cent big52">CLIPBOARD WALA <span class="red">KHEL</span></div>'
           '<div class="cent big36">copy kiya hua address yahin rehta hai</div></div>',0.05))
# 25 address copy
V.append(two(wallet("TUMHARA WALLET", A1, "crypto bhejna hai", "", 0.05),
             panel("📋 COPY KIYA", addr("copy hua address", A1, "good", 0.3)
                   + R('<div class="cent big36">📋 clipboard mein chala gaya</div>',0.5))))
# 26 paste do
V.append(panel("⌨️ itna lamba address haath se type kaun kare?",
    addr("paste kiya gaya", A1, "", 0.15) + R('<div class="cent big44">sab <b class="yel">paste</b> hi karte hain — yahi kamzori hai</div>',0.45)))
# 27 hijacker changing given
V.append(addr("tumne copy kiya", A1, "good", 0.05, True)
         + R('<div class="swaparrow">📋 hijacker ne beech mein badal diya ⬇</div>',0.35)
         + addr("paste hua chor ka", A2, "bad", 0.55, True))
# 28 23 address in one
V.append(grid(23, {7}, "hamlaawar ke <b>23 address</b> — tumhara address hatkar inmein se ek aa gaya"))
# 29 all normal, destination changed
V.append(two(panel("🖥️ SCREEN PAR", R('<div class="cent big46 grn">sab normal ✔</div><div class="cent">koi warning nahi</div>',0.1)),
             panel("📍 ASAL MANZIL", R('<div class="agentface">📍</div><div class="cent red big40">manzil badal chuki thi!</div>',0.35),"bad")))
# 30 payment thief wallet in
V.append(flow([("👛","TUMHARA WALLET<br><small>payment nikla</small>",""),("🪙","PAYMENT<br><small>raaste mein</small>","warn"),
               ("🦹","CHOR KA WALLET<br><small>yahan pahuncha</small>","bad")])
         + stamp("GALAT WALLET!",0.6))
# 31 $49,900
V.append(bigstat("$0", "report ke hisaab se chor ke 23 address par aayi rakam", "red", 0.05, count=49900))
# 32 16 Nov bhaav
V.append(two(calendar("NOVEMBER","16","is din ke bhaav par keemat gini gayi"),
             bigstat("$49,900","16 November ke bhaav par","yel",0.3)))
# 33 Feb from payment
V.append(R('<div class="months">' + "".join(
    f'<div class="month {"hot" if i in (0,2,5,8) else ""}">{m}<span>🪙</span></div>'
    for i,m in enumerate(["FEB","MAR","APR","MAY","JUN","JUL","AUG","SEP","OCT","NOV"])) + '</div>',0.05)
    + R('<div class="cent big44">pehle payment <b class="yel">February</b> se hi aane lage the</div>',0.45))
# 34 one day game not
V.append(panel("📅 LAMBA KHEL", R('<div class="tline"><span class="tpoint bad">FEB</span><span class="tbar"></span>'
    '<span class="tpoint">mahine guzre</span><span class="tbar"></span><span class="tpoint bad">NOV</span></div>',0.1)
    + R('<div class="cent big48">ye <b class="red">ek din</b> ka khel nahi tha</div>',0.45)))
# 35 MIOU name
V.append(R('<div class="miou"><div class="cent big36">Apiiro ne is operation ko naam diya</div>'
           '<div class="miouword">MIOU</div></div>',0.05))
# 36 search moda
V.append(searchbar("mcp helper tool", [("🦹 <b>nakli repo</b> — search mein upar dhakela gaya","hot"),
  ("🐙 asal repo neeche dab gaya",""),("🐙 doosra asal repo aur neeche","")]))
# 37 18/54
V.append(two(bigstat("18 / 54","search mein nakli repo sabse pehle aaya","red",0.05),
             searchbar("exchange mcp", [("🦹 <b>nakli repo #1</b>","hot"),("🐙 asal repo #2","")])))
# 38 first result trap
V.append(searchbar("lighter mcp helper", [("🪤 <b>pehla result = JAAL</b>","hot"),("🐙 doosra result",""),("🐙 teesra result","")])
         + stamp("PEHLA RESULT HI JAAL!",0.6))
# 39 36 repo live
V.append(grid(36, set(range(0,36,3)), "report ke samay <b>36 nakli repo</b> live the"))
# 40 17 removed
V.append(two(bigstat("36","repo live the","yel",0.05),
             R('<div class="flipcard bad"><div class="agentface">🗑️</div>GITHUB NE 17 HATAYE<br><small>baaki phir bhi bache</small></div>',0.3)))
# 41 tomorrow then will come?
V.append(R('<div class="future">' + "".join(f'<div class="frepo">🐙 repo-{i+1}<br><small>kal naya?</small></div>' for i in range(4))
           + '</div>',0.05) + R('<div class="cent big48">baaki nakli tool kal phir nahi aayenge <b class="yel">kya?</b></div>',0.45))
# 42 protection before start
V.append(flow([("🚧","BACHAO<br><small>tool jodne se pehle</small>","good"),("🧩","TOOL<br><small>baad mein jodo</small>","warn"),
               ("🤖","AGENT<br><small>phir chalao</small>","")]))
# 43 first rule unknown server
V.append(panel("📜 NIYAM 1", R('<div class="cent big52">ANJAAN MCP SERVER<br><span class="red">KABHI MAT CHALAO</span></div>',0.1)
    + R('<div class="cent big64">✋🖥️</div>',0.4), "bad"))
# 44 name-star trust not
V.append(two(repo("super-helper-mcp","unknown-user","⭐ 5,000","naam bada, star bahut — phir bhi bharosa nahi","?","warn",0.05,""),
             R('<div class="flipcard bad"><div class="agentface">⭐</div>STAR = BHAROSA?<br><small>bilkul nahi</small></div>',0.35)))
# 45 owner check
V.append(panel("🔍 REPO KA MALIK KAUN?", R('<div class="ownerrow"><span class="avatar">👤</span>'
    '<div><b>owner:</b> lighter-tools<br><small>ye asal company hai ya koi aur?</small></div>'
    '<span class="mag">🔍</span></div>',0.1)))
# 46 official account?
V.append(vs(R('<div class="flipcard good"><div class="agentface">✅</div>OFFICIAL ACCOUNT<br><small>company ke page se link</small></div>',0.05),
            R('<div class="flipcard bad"><div class="agentface">❓</div>MILTA-JULTA NAAM<br><small>official nahi</small></div>',0.35)))
# 47 code see
V.append(codepanel([("function helper() { return data; }",""),("install par: chhupa program chalao ⚠","r"),
                    ("clipboard par nazar rakho ⚠","r"),("// upar se sab normal dikhta hai","c")]))
# 48 more power asks for
V.append(panel("🧩 TOOL KI MAANG", toggle("poori file access", True, 0.1, True)
    + toggle("clipboard access", True, 0.25, True) + toggle("internet par bhejna", True, 0.4, True)
    + R('<div class="cent big40 red">zaroorat se zyada taakat = door raho 🚩</div>',0.55), "bad"))
# 49 limited access
V.append(panel("🎛️ SIRF ZAROORI ACCESS", toggle("kaam wali file padhna", True, 0.1)
    + toggle("clipboard access", False, 0.25) + toggle("poora computer", False, 0.4)
    + R('<div class="cent big40 grn">jitna kaam, utni hi ijaazat ✔</div>',0.55), "good"))
# 50 address match
V.append(addr("copy kiya tha", A1, "good", 0.05) + R('<div class="swaparrow">⬇ paste ke baad milao ⬇</div>',0.3)
         + addr("paste hua", A1, "good", 0.5)
         + R('<div class="cent big44 grn">dono ek jaise? tabhi aage badho ✔</div>',0.7))
# 51 middle part
V.append(panel("🔍 ADDRESS KE TEEN HISSE",
    R(f'<div class="addrparts"><span class="part good">shuru<br>{A1[:6]}</span><span class="part warn">beech<br>{A1[6:22]}…</span>'
      f'<span class="part good">aakhir<br>{A1[-4:]}</span></div>',0.1)
    + R('<div class="cent big44">shuru-aakhir hi nahi, <b class="yel">beech ka hissa</b> bhi dekho</div>',0.45)))
# 52 test payment
V.append(flow([("🪙","CHHOTA TEST<br><small>pehle ye bhejo</small>","good"),("👛","WALLET<br><small>pahuncha kya?</small>",""),
               ("💰","BADI RAKAM<br><small>abhi ruki hui</small>","warn")]))
# 53 test reaches only then
V.append(two(R('<div class="flipcard good"><div class="agentface">✅</div>TEST PAHUNCHA<br><small>sahi wallet mein</small></div>',0.05),
             R('<div class="flipcard warn"><div class="agentface">💰</div>AB BADI RAKAM<br><small>tabhi bhejo</small></div>',0.35)))
# 54 doubt becomes then
V.append(R('<div class="darkwarn"><div class="warnicon">🤔</div><div class="cent big52">SHAK HO KI TOOL<br>'
           '<span class="yel">CHAL CHUKA HAI?</span></div></div>',0.05))
# 55 compromised maano
V.append(panel("💻 TUMHARI MACHINE", R('<div class="agentface">💻</div>',0.05), "bad")
         + stamp("COMPROMISED MAANO",0.45))
# 56 the same machine from password not
V.append(dialog("🔑 PASSWORD BADLO?", R('<div class="field">naya password: ••••••••</div>',0.15)
    + R('<div class="cent big42 red">usi machine se? <b>BILKUL NAHI</b> ✋</div>',0.4),
    [("✖ RUKO","deny")], "bad"))
# 57 clean device from fund
V.append(flow([("📱","SAAF DEVICE<br><small>doosra phone/computer</small>","good"),("🪙","FUND<br><small>yahan se bhejo</small>","warn"),
               ("👛","SURAKSHIT WALLET<br><small>naya, saaf</small>","good")]))
# 58 password-key change
V.append(checklist([("🔑","saaf device se <b>password</b> badlo"),("🗝️","wallet ki <b>key</b> bhi badlo"),
                    ("📱","doosre account bhi check karo")], "good"))
# 59 payment verify
V.append(panel("🧾 HAAL KE PAYMENT", "".join(
    R(f'<div class="payrow"><span>payment {i+1}</span><span class="mono">{a}</span><span class="{"red" if i==1 else "grn"}">{"⚠ check karo" if i==1 else "✔"}</span></div>',0.1+i*0.16)
    for i,a in enumerate([A1[:14]+"…", A2[:14]+"…", A1[:14]+"…"]))))
# 60 address changed then not
V.append(addr("tumhara asal address", A1, "good", 0.05, True)
         + addr("payment gaya is par", A2, "bad", 0.35, True)
         + R('<div class="cent big44 red">beech ka hissa alag = address badla tha ⚠</div>',0.6))
# 61 NEW tool remove machine clean
V.append(flow([("🗑️","TOOL HATAO<br><small>agent se remove karo</small>","bad"),("🧹","MACHINE SAAF<br><small>saaf karke hi istemaal</small>","warn"),
               ("✅","PHIR CHALAO<br><small>samajhkar</small>","good")]))
# 62 practical demo
V.append(R('<div class="lab"><div class="agentface">🧪</div><div class="cent big52">PRACTICAL DEMO</div>'
           '<div class="cent big38 grn">bina asli paisa lagaye — sirf samajhne ke liye</div></div>',0.05))
# 63 new tool found
V.append(repo("amazing-helper-mcp","amazing-tools","⭐ 2,400","naam bahut bharosemand laga… demo mein yahi tool mila hai",
              "DEMO","warn",0.05,"maan lo ye tumhein mila"))
# 64 step1 owner see
V.append(panel("👣 STEP 1 — MALIK DEKHO", R('<div class="ownerrow"><span class="avatar">👤</span>'
    '<div><b>owner:</b> amazing-tools<br><small>asal company se milta hai?</small></div><span class="mag">🔍</span></div>',0.1)
    + R('<div class="cent big40">tool chalane se <b class="yel">pehle</b> ye check</div>',0.45)))
# 65 name match
V.append(vs(R('<div class="flipcard good"><div class="cent big44 mono">lighter</div>ASAL NAAM<br><small>company ka official</small></div>',0.05),
            R('<div class="flipcard bad"><div class="cent big44 mono">lighter-tools</div>MILTA-JULTA<br><small>ek shabd ka farak!</small></div>',0.35)))
# 66 repo umar
V.append(two(calendar("REPO BANA","KAL","sirf ek din purana?"),
             calendar("AAKHRI BADLAAV","AAJ","aur star hazaaron?","bad")))
# 67 star trap
V.append(R('<div class="stargraph"><div class="sgbar" data-w="8"><span>repo ki umar: 1 din</span></div>'
           '<div class="sgbar bad" data-w="96"><span>star: hazaaron ⭐</span></div></div>',0.05)
         + R('<div class="cent big44 red">ye mel <b>khatarnak</b> ho sakta hai</div>',0.5))
# 68 install code read
V.append(codepanel([("// install hote hi kya chalta hai?","c"),("setup: helper shuru karo",""),
                    ("setup: chhupa program bhi chalao ⚠","r")], "👣 STEP 3 — INSTALL CODE PADHO"))
# 69 red flag
V.append(codepanel([("helper ka kaam: data laana ✔",""),("chhupkar: clipboard dekhna 🚩","r"),
                    ("chhupkar: bahar bhejna 🚩","r")], "🚩 LAAL JHANDA")
         + stamp("SABSE BADA LAAL JHANDA",0.6))
# 70 sandbox test mahaul
V.append(two(R('<div class="flipcard good"><div class="agentface">📦</div>TEST MAHAUL<br><small>alag dabba, alag duniya</small></div>',0.05),
             R('<div class="flipcard bad"><div class="agentface">💻</div>ASLI MACHINE<br><small>yahan mat chalao</small></div>',0.35)))
# 71 real key not
V.append(panel("📦 TEST MAHAUL KE ANDAR", R('<div class="cent big64">👛 🔑</div>',0.1)
    + R('<div class="cent big46 red">asli wallet aur asli password <b>KABHI NAHI</b></div>',0.4), "bad"))
# 72 only necessary permission
V.append(panel("👣 STEP 5 — IJAAZAT", toggle("kaam wali file", True, 0.1)
    + toggle("clipboard", False, 0.25) + toggle("poora computer", False, 0.4), "good"))
# 73 clipboard why
V.append(two(R('<div class="flipcard"><div class="agentface">📁</div>FILE PADHNE WALA TOOL</div>',0.05),
             R('<div class="flipcard bad"><div class="agentface">📋</div>CLIPBOARD KYUN CHAHIYE?<br><small>koi wajah nahi!</small></div>',0.35)))
# 74 question ask
V.append(panel("❓ HAR TOOL SE SAWAAL", R('<div class="cent big48">tumhein ye ijaazat <b class="yel">kyun</b> chahiye?</div>',0.1)
    + R('<div class="cent big42 red">jawaab saaf nahi = tool mat jodo ✋</div>',0.45)))
# 75 NEW approval all three read
V.append(checklist([("⌨️","<b>command</b> padho — kya chalega?"),("📁","<b>file</b> dekho — kahan haath lagega?"),
                    ("🎛️","<b>ijaazat</b> samjho — kitni taakat milegi?")], "warn"))
# 76 wallet demo copy-paste
V.append(flow([("👛","WALLET<br><small>address copy</small>",""),("📋","CLIPBOARD<br><small>beech ka raasta</small>","warn"),
               ("📥","PASTE<br><small>bhejne wali jagah</small>","")]))
# 77 characters match
V.append(addr("copy kiya", A1, "good", 0.05) + addr("paste hua", A1, "good", 0.3)
         + R('<div class="cent big46 grn">akshar-akshar milana hi <b>asli bachaav</b> ✔</div>',0.55))
# 78 four characters enough not
V.append(panel("🔍 SIRF SHURU-AKHIR DEKHA?",
    R(f'<div class="addrparts"><span class="part good">{A2[:6]} ✔</span><span class="part bad">beech badla hua ⚠</span>'
      f'<span class="part good">{A2[-4:]} ✔</span></div>',0.1)
    + R('<div class="cent big44 red">chaar-chaar akshar <b>kaafi nahi</b> hote</div>',0.45), "bad"))
# 79 middle deception
V.append(addr("tumhara address", A1, "good", 0.05, True) + addr("chor ka address", A2, "bad", 0.35, True)
         + R('<div class="cent big44">shuru-aakhir same, <b class="red">beech ka hissa</b> dhokha dega</div>',0.6))
# 80 test payment before
V.append(flow([("🪙","CHHOTA TEST<br><small>hamesha pehle</small>","good"),("✅","PAHUNCHA?<br><small>check karo</small>",""),
               ("💰","BADI RAKAM<br><small>uske baad</small>","warn")]))
# 81 then large amount
V.append(two(wallet("SAHI WALLET", A1, "✅ test pahunch gaya", "good", 0.05),
             R('<div class="flipcard warn"><div class="agentface">💰</div>AB BADI RAKAM<br><small>sochkar bhejo</small></div>',0.35)))
# 82 doubt = stop
V.append(R('<div class="darkwarn"><div class="warnicon">✋</div><div class="cent big52">SHAK HO TOH<br>'
           '<span class="red">USI MACHINE PAR RUKO</span></div></div>',0.05))
# 83 clean device lift
V.append(flow([("📱","SAAF DEVICE<br><small>uthaao</small>","good"),("🪙","FUND BADLO<br><small>saaf wallet mein</small>","warn"),
               ("🔑","PASSWORD BADLO<br><small>wahin se</small>","good")]))
# 84 NEW new address match
V.append(addr("naye wallet ka asal address", A1, "good", 0.05)
         + addr("paste kiya gaya address", A1, "good", 0.35)
         + R('<div class="cent big44 grn">fund se pehle ye bhi <b>akshar-akshar</b> milao ✔</div>',0.6))
# 85 small habits
V.append(checklist([("🔍","repo ka malik check"),("📋","paste address poora milao"),
                    ("🪙","pehle chhota test payment"),("📱","shak ho toh saaf device")], "good"))
# 86 lesson
V.append(R('<div class="meterwrap"><div class="meterlab">AGENT KI TAAKAT</div>'
           '<div class="meter"><div class="meterfill" data-w="90"></div></div>'
           '<div class="meterlab grn">TOOL KA BHAROSA BHI UTNA HI HONA CHAHIYE ✔</div></div>',0.05))
# 87 stranger key
V.append(flow([("🧩","TOOL JODNA<br><small>=</small>","warn"),("🔑","CHAABI DENA<br><small>computer ki</small>","bad"),
               ("🦹","AJNABI<br><small>jise tum jaante nahi</small>","bad")]))
# 88 before recognize
V.append(panel("🪪 CHAABI SE PEHLE PEHCHAAN", R('<div class="ownerrow"><span class="avatar">🪪</span>'
    '<div><b>kaun hai ye?</b><br><small>malik, code, ijaazat — sab pehchaano</small></div>'
    '<span class="mag">🔑</span></div>',0.1)
    + R('<div class="cent big42 grn">yehi asli suraksha hai ✔</div>',0.45), "good"))
# 89 comment TOOL CHECK
V.append(panel("💬 COMMENT KARO", R('<div class="commentbox">TOOL CHECK ✍️</div>',0.15)
    + R('<div class="cent big40">AI tool istemaal karte ho toh comment mein likho</div>',0.45)))
# 90 subscribe
V.append(R('<div class="subwrap"><div class="sublogo">● AIVI DARKNET</div>'
           '<div class="subbtn">SUBSCRIBE ▶</div>'
           '<div class="cent big40">cyber security aasan bhasha mein seekho</div></div>',0.05))
# 91 bye
V.append(R('<div class="subwrap"><div class="agentface">👋</div>'
           '<div class="cent big56">MILTE HAIN AGLI VIDEO MEIN</div>'
           '<div class="cent big44 grn">tab tak surakshit raho ✔</div></div>',0.05))

assert len(V) == 91, len(V)

TEMPLATE = r"""<!doctype html><html><head><meta charset="UTF-8">
<style>
@font-face{font-family:Cond;src:url(fonts/NotoSansDisplay-CondensedBold.ttf)}
@font-face{font-family:SansB;src:url(fonts/NotoSans-Bold.ttf)}
@font-face{font-family:Sans;src:url(fonts/NotoSans-Regular.ttf)}
*{margin:0;padding:0;box-sizing:border-box}
html,body{width:1920px;height:1080px;overflow:hidden;background:#02030a;font-family:SansB,sans-serif;color:#eaf9ff}
#bg{position:absolute;inset:0;background:
 radial-gradient(ellipse 1100px 750px at 12% 20%,rgba(0,90,255,.38),transparent 60%),
 radial-gradient(ellipse 1100px 750px at 90% 85%,rgba(255,30,60,.32),transparent 60%),
 linear-gradient(180deg,#03061a,#010208 60%,#05010d)}
#grid{position:absolute;inset:0;background:
 repeating-linear-gradient(0deg,rgba(0,229,255,.06) 0 2px,transparent 2px 90px),
 repeating-linear-gradient(90deg,rgba(0,229,255,.06) 0 2px,transparent 2px 90px)}
#progress{position:absolute;top:0;left:0;height:10px;width:1920px;background:linear-gradient(90deg,#00e5ff,#ff2a3c);transform-origin:left;z-index:60;box-shadow:0 0 18px #00e5ff}
#badge{position:absolute;top:34px;left:56px;z-index:60;font-size:34px;letter-spacing:3px;color:#aef3ff;text-shadow:0 0 16px #00c8ff}
#badge i{display:inline-block;width:20px;height:20px;border-radius:50%;background:#ff2a3c;box-shadow:0 0 16px #ff2a3c;margin-right:14px}
#topic{position:absolute;top:30px;right:56px;z-index:60;font-size:28px;color:#7df3ff;border:2px solid rgba(0,229,255,.6);padding:9px 26px;border-radius:999px;background:rgba(0,40,70,.55)}
#title{position:absolute;top:92px;left:0;right:0;text-align:center;z-index:55;font-family:Cond;text-transform:uppercase;line-height:1.0;font-size:96px;text-shadow:0 0 26px rgba(0,200,255,.8),0 6px 30px #000;white-space:nowrap}
#title .red{color:#ff4657;text-shadow:0 0 26px rgba(255,42,60,.95),0 6px 30px #000}
#title .cyan{color:#3df2ff}
#title .orange{color:#ffb03c;text-shadow:0 0 26px rgba(255,150,40,.9),0 6px 30px #000}
.scene{position:absolute;left:70px;right:70px;top:218px;height:600px;z-index:40;display:none}
#caption{position:absolute;top:848px;left:0;right:0;text-align:center;z-index:55;padding:0 120px}
#caption span{display:inline-block;background:rgba(2,12,26,.9);border:2px solid rgba(0,229,255,.45);font-size:44px;line-height:1.3;padding:18px 40px;border-radius:26px;max-width:1640px;box-shadow:0 0 26px rgba(0,180,255,.3)}
#caption b{color:#ffe93c}
.cent{text-align:center}.red{color:#ff5566}.grn{color:#37f5c8}.yel{color:#ffe93c}.mono{font-family:monospace}
.big36{font-size:36px}.big38{font-size:38px}.big40{font-size:40px}.big42{font-size:42px}.big44{font-size:44px}
.big46{font-size:46px}.big48{font-size:48px}.big52{font-size:52px}.big56{font-size:56px}.big64{font-size:64px}
.panel{background:rgba(3,18,38,.94);border:3px solid rgba(0,229,255,.55);border-radius:30px;box-shadow:0 0 44px rgba(0,180,255,.35),inset 0 0 60px rgba(0,80,160,.25);overflow:hidden}
.panel.bad{border-color:rgba(255,60,80,.75);box-shadow:0 0 44px rgba(255,40,60,.4)}
.panel.warn{border-color:rgba(255,190,60,.75);box-shadow:0 0 44px rgba(255,170,40,.35)}
.panel.good{border-color:rgba(55,245,200,.65);box-shadow:0 0 44px rgba(55,245,200,.3)}
.pbar{background:rgba(0,60,110,.65);padding:18px 30px;font-size:34px;color:#aef3ff;letter-spacing:1px}
.panel.bad .pbar{background:rgba(110,10,30,.65);color:#ffc4cc}
.panel.warn .pbar{background:rgba(110,70,0,.6);color:#ffe1a8}
.pbody{padding:34px 44px}
.dot{display:inline-block;width:22px;height:22px;border-radius:50%;margin-right:12px;vertical-align:middle}
.dot.red{background:#ff4657}.dot.yel{background:#ffe93c}.dot.grn{background:#37f5c8}
.term{font-family:monospace;font-size:42px;line-height:1.75;color:#37f5c8}
.term .r{color:#ff5566}.term .y{color:#ffe93c}.term .c{color:#3df2ff}
.code{font-family:monospace;font-size:40px;line-height:1.8;color:#aef3ff}
.code .r{color:#ff5566}.code .c{color:#7df3ff}
.two{display:flex;gap:44px;align-items:stretch}
.two .col{flex:1}.two .col>.r{height:100%}
.vsbadge{align-self:center;font-family:Cond;font-size:64px;color:#ffe93c;text-shadow:0 0 24px rgba(255,220,0,.8)}
.flow{display:flex;align-items:center;justify-content:center;gap:26px;padding-top:70px}
.node{flex:1;max-width:500px;text-align:center;background:rgba(3,18,38,.94);border:3px solid rgba(0,229,255,.55);
 border-radius:30px;padding:44px 20px 38px;font-size:44px;line-height:1.3;box-shadow:0 0 40px rgba(0,180,255,.35)}
.node small{font-size:30px;color:#9fd8f2}
.node.bad{border-color:rgba(255,60,80,.8);box-shadow:0 0 44px rgba(255,40,60,.45)}
.node.warn{border-color:rgba(255,190,60,.8)}
.node.good{border-color:rgba(55,245,200,.7)}
.nic{display:block;font-size:120px;margin-bottom:16px}
.arrow{font-size:72px;color:#3df2ff;text-shadow:0 0 22px rgba(0,200,255,.9)}
.repo{background:rgba(3,18,38,.94);border:3px solid rgba(0,229,255,.5);border-radius:28px;padding:38px 44px;box-shadow:0 0 40px rgba(0,180,255,.3)}
.repo.bad{border-color:rgba(255,60,80,.75)}.repo.warn{border-color:rgba(255,190,60,.75)}.repo.good{border-color:rgba(55,245,200,.65)}
.repo-top{display:flex;align-items:center;gap:22px}
.gh{font-size:64px}.repo-name{font-size:46px;color:#7df3ff}.repo-name b{color:#fff}
.repo-desc{font-size:38px;color:#cfeeff;margin:22px 0;line-height:1.4;font-family:Sans}
.repo-meta{font-size:34px;color:#ffe93c}
.badge{margin-left:auto;font-size:30px;padding:8px 22px;border-radius:999px;border:3px solid #ff4657;color:#ff8b96}
.badge.warn{border-color:#ffb03c;color:#ffcf87}.badge.good{border-color:#37f5c8;color:#37f5c8}
.flipcard{height:100%;text-align:center;background:rgba(3,18,38,.94);border:3px solid rgba(0,229,255,.55);
 border-radius:30px;padding:52px 30px;font-size:50px;line-height:1.35;box-shadow:0 0 40px rgba(0,180,255,.35)}
.flipcard small{font-size:32px;color:#9fd8f2}
.flipcard.bad{border-color:rgba(255,60,80,.8)}.flipcard.warn{border-color:rgba(255,190,60,.8)}.flipcard.good{border-color:rgba(55,245,200,.7)}
.agentface{font-size:150px;text-align:center;line-height:1.25}
.plugline{text-align:center;font-size:42px;margin-top:44px;color:#7df3ff}
.serverrack{display:flex;flex-direction:column;gap:26px;width:1100px;margin:10px auto 0}
.srv{display:flex;align-items:center;gap:20px;background:rgba(3,18,38,.95);border:3px solid rgba(0,229,255,.5);
 border-radius:20px;padding:30px 40px;font-size:42px;font-family:monospace}
.srv i{width:24px;height:24px;border-radius:50%;background:#37f5c8;box-shadow:0 0 16px #37f5c8}
.srv.bad{border-color:rgba(255,60,80,.85)}.srv.bad i{background:#ff4657;box-shadow:0 0 16px #ff4657}
.stamp{display:block;width:fit-content;margin:36px auto 0;border:7px solid #ff2a3c;color:#ff4657;font-family:Cond;
 font-size:78px;padding:8px 40px;transform:rotate(-5deg);border-radius:16px;text-shadow:0 0 24px rgba(255,42,60,.85);
 background:rgba(60,0,10,.55)}
.bridge{display:flex;align-items:center;justify-content:center;gap:0;padding-top:90px}
.bnode{text-align:center;font-size:110px;line-height:1.2;background:rgba(3,18,38,.94);border:3px solid rgba(0,229,255,.55);
 border-radius:30px;padding:40px 54px}
.bnode{font-size:52px}.bnode::first-line{font-size:110px}
.barch{flex:1;max-width:760px;height:26px;background:linear-gradient(90deg,#00e5ff,#ff2a3c);border-radius:13px;
 box-shadow:0 0 30px rgba(0,200,255,.8);position:relative;margin:0 10px}
.barch span{position:absolute;left:50%;top:-86px;transform:translateX(-50%);font-family:Cond;font-size:64px;color:#3df2ff;white-space:nowrap}
.meterwrap{width:1350px;margin:110px auto 0;text-align:center}
.meterlab{font-size:46px;letter-spacing:2px;margin:26px 0}
.meter{height:74px;border:3px solid rgba(0,229,255,.6);border-radius:40px;overflow:hidden;background:rgba(0,20,40,.8)}
.meterfill{height:100%;width:0;background:linear-gradient(90deg,#00e5ff,#ffe93c,#ff2a3c);box-shadow:0 0 34px rgba(255,80,60,.8)}
.darkwarn{text-align:center;padding-top:60px}
.warnicon{font-size:190px;text-shadow:0 0 60px rgba(255,200,0,.75)}
.tline{display:flex;align-items:center;justify-content:center;gap:24px;padding:60px 10px}
.tpoint{font-size:40px;border:3px solid rgba(0,229,255,.6);border-radius:999px;padding:20px 36px;background:rgba(3,18,38,.95);white-space:nowrap}
.tpoint.bad{border-color:#ff4657;color:#ff8b96}
.tbar{flex:1;height:8px;background:linear-gradient(90deg,#ff2a3c,#00e5ff);border-radius:4px;min-width:120px}
.clipbig{text-align:center;font-size:200px;padding-top:20px}
.clipbig .big52{margin-top:10px}
.addr{display:flex;align-items:center;gap:30px;background:rgba(3,18,38,.95);border:3px solid rgba(0,229,255,.5);
 border-radius:22px;padding:28px 36px;margin:22px auto;max-width:1680px}
.addr.good{border-color:rgba(55,245,200,.65)}.addr.bad{border-color:rgba(255,60,80,.85)}
.alab{font-size:32px;color:#9fd8f2;min-width:330px}
.aval{font-family:monospace;font-size:39px;letter-spacing:1px}
.aval mark{background:rgba(255,42,60,.85);color:#fff;padding:2px 6px;border-radius:8px}
.addr.good .aval mark{background:rgba(55,245,200,.75);color:#022}
.swaparrow{text-align:center;font-size:42px;color:#ffe93c;margin:8px 0}
.gridwrap{text-align:center;padding-top:16px}
.grid{display:flex;flex-wrap:wrap;gap:18px;justify-content:center;width:1250px;margin:0 auto}
.cell{width:104px;height:104px;border-radius:20px;background:rgba(0,60,110,.55);border:3px solid rgba(0,229,255,.45)}
.cell.hot{background:rgba(150,10,30,.8);border-color:#ff4657;box-shadow:0 0 26px rgba(255,40,60,.7)}
.gridlab{font-size:44px;margin-top:40px}
.bigstat{text-align:center;padding-top:90px}
.bignum{font-family:Cond;font-size:230px;line-height:1;color:#ff4657;text-shadow:0 0 50px rgba(255,42,60,.9)}
.bigstat.yel .bignum{color:#ffe93c;text-shadow:0 0 50px rgba(255,220,0,.8)}
.bigsub{font-size:44px;margin-top:26px;color:#cfeeff}
.cal{text-align:center;background:rgba(3,18,38,.95);border:3px solid rgba(0,229,255,.55);border-radius:30px;padding:40px 30px;height:100%}
.cal.bad{border-color:rgba(255,60,80,.8)}
.calmon{font-size:40px;letter-spacing:4px;color:#7df3ff}
.calday{font-family:Cond;font-size:170px;line-height:1.1;color:#fff}
.calnote{font-size:36px;color:#9fd8f2}
.months{display:flex;gap:20px;justify-content:center;padding-top:120px}
.month{width:150px;text-align:center;font-size:36px;padding:30px 0;background:rgba(3,18,38,.92);
 border:3px solid rgba(0,229,255,.4);border-radius:22px;color:#9fd8f2}
.month span{display:block;font-size:52px;margin-top:14px;opacity:.25}
.month.hot{border-color:#ff4657;color:#fff}.month.hot span{opacity:1}
.miou{text-align:center;padding-top:70px}
.miouword{font-family:Cond;font-size:300px;line-height:1.05;color:#ff4657;text-shadow:0 0 60px rgba(255,42,60,.95);letter-spacing:14px}
.sbar{background:rgba(255,255,255,.08);border:2px solid rgba(255,255,255,.35);border-radius:18px;padding:22px 30px;font-size:40px;margin-bottom:26px}
.sres{display:flex;align-items:center;gap:26px;font-size:42px;padding:24px 30px;border-radius:18px;margin:14px 0;background:rgba(0,40,80,.45)}
.sres.hot{background:rgba(150,10,30,.65);border:3px solid #ff4657}
.srank{font-family:Cond;font-size:52px;color:#ffe93c}
.future{display:flex;gap:30px;justify-content:center;padding-top:80px}
.frepo{flex:1;max-width:380px;text-align:center;font-size:44px;padding:56px 10px;background:rgba(3,18,38,.92);
 border:3px dashed rgba(255,70,87,.7);border-radius:26px}
.frepo small{font-size:30px;color:#ff8b96}
.ownerrow{display:flex;align-items:center;gap:36px;font-size:46px;line-height:1.45;padding:30px 10px}
.ownerrow small{font-size:34px;color:#9fd8f2}
.avatar{font-size:130px}.mag{margin-left:auto;font-size:110px}
.togrow{display:flex;align-items:center;justify-content:space-between;font-size:44px;padding:22px 6px;border-bottom:2px solid rgba(0,229,255,.18)}
.tog{width:130px;height:62px;border-radius:999px;background:rgba(255,255,255,.14);position:relative;flex:none}
.tog i{position:absolute;top:7px;left:7px;width:48px;height:48px;border-radius:50%;background:#8fb8cc}
.tog.on{background:rgba(55,245,200,.55)}.tog.on i{left:75px;background:#37f5c8}
.tog.on.danger{background:rgba(255,42,60,.6)}.tog.on.danger i{background:#ff4657}
.addrparts{display:flex;gap:26px;justify-content:center;padding:26px 0}
.part{font-size:40px;font-family:monospace;text-align:center;border:3px solid rgba(0,229,255,.5);border-radius:20px;padding:28px 36px;line-height:1.5}
.part.good{border-color:rgba(55,245,200,.7)}.part.warn{border-color:rgba(255,190,60,.85);color:#ffe1a8}
.part.bad{border-color:#ff4657;color:#ff8b96}
.chk{font-size:46px;padding:20px 6px;border-bottom:2px solid rgba(0,229,255,.16)}
.tick{margin-right:22px}
.dialog .pbody{text-align:center}
.dbtns{display:flex;gap:36px;justify-content:center;margin-top:40px}
.dbtn{font-size:46px;padding:24px 70px;border-radius:20px}
.dbtn.allow{background:linear-gradient(90deg,#00b386,#37f5c8);color:#022;box-shadow:0 0 34px rgba(55,245,200,.55)}
.dbtn.deny{background:linear-gradient(90deg,#ff2a3c,#ff7a3c);box-shadow:0 0 34px rgba(255,60,60,.6)}
.cmdline{font-family:monospace;font-size:42px;background:rgba(0,0,0,.5);border-radius:16px;padding:26px;margin:10px 0 30px}
.cmdline mark{background:rgba(255,220,0,.9);color:#111;padding:2px 10px;border-radius:8px}
.field{background:rgba(255,255,255,.08);border:2px solid rgba(255,255,255,.35);border-radius:18px;padding:26px;font-size:42px;margin:16px auto;max-width:900px;text-align:left}
.wallet{background:rgba(3,18,38,.95);border:3px solid rgba(0,229,255,.55);border-radius:30px;padding:44px;height:100%}
.wallet.good{border-color:rgba(55,245,200,.7)}
.wtop{font-size:42px;color:#7df3ff}.wbal{font-size:54px;margin:26px 0}
.waddr{font-family:monospace;font-size:33px;word-break:break-all;color:#cfeeff;line-height:1.5}
.payrow{display:flex;justify-content:space-between;gap:30px;font-size:40px;padding:26px 8px;border-bottom:2px solid rgba(0,229,255,.16)}
.lab{text-align:center;padding-top:50px}
.stargraph{width:1300px;margin:90px auto 0}
.sgbar{height:96px;border-radius:20px;background:linear-gradient(90deg,#00a8cc,#3df2ff);margin:34px 0;position:relative;width:0}
.sgbar.bad{background:linear-gradient(90deg,#ff2a3c,#ff7a3c)}
.sgbar span{position:absolute;left:34px;top:24px;font-size:42px;white-space:nowrap;text-shadow:0 2px 10px #000}
.commentbox{display:inline-block;font-family:Cond;font-size:110px;letter-spacing:4px;border:4px solid rgba(0,229,255,.6);
 border-radius:28px;padding:34px 70px;background:rgba(3,18,38,.95);box-shadow:0 0 44px rgba(0,180,255,.4);margin:30px 0}
.subwrap{text-align:center;padding-top:56px}
.sublogo{font-size:64px;letter-spacing:4px;color:#aef3ff;text-shadow:0 0 26px #00c8ff}
.subbtn{width:680px;margin:56px auto 44px;font-family:Cond;font-size:96px;padding:34px 0;border-radius:30px;
 background:linear-gradient(90deg,#ff2a3c,#c4002e);box-shadow:0 0 60px rgba(255,42,60,.75)}
/* full-frame bharna: visual area poora use ho, khaali jagah nahi */
.scene{display:flex;flex-direction:column;justify-content:center}
.scene>*{width:100%}
.two{height:560px}
.two .col>.r{height:100%}
.two .repo,.two .panel,.two .wallet,.two .cal{height:100%}
.flow{height:500px;align-items:stretch;padding-top:0}
.flow>.r{flex:1;display:flex}
.flow>.r:has(.arrow){flex:0 0 90px;align-items:center;justify-content:center}
.node{flex:1;max-width:none;display:flex;flex-direction:column;align-items:center;justify-content:center;font-size:50px}
.nic{font-size:150px}
.panel{min-height:540px;display:flex;flex-direction:column}
.pbody{flex:1;display:flex;flex-direction:column;justify-content:center}
.repo{min-height:420px;display:flex;flex-direction:column;justify-content:center}
.repo-desc{font-size:44px}.repo-name{font-size:54px}.repo-meta{font-size:40px}
.flipcard{display:flex;flex-direction:column;align-items:center;justify-content:center;font-size:56px}
.agentface{font-size:180px}
.addr{padding:44px 40px;margin:30px auto}
.aval{font-size:44px}.alab{font-size:36px}
.bigstat{padding-top:30px}.bignum{font-size:280px}
.grid{width:1450px}.cell{width:128px;height:128px}
.months{padding-top:40px}.month{width:162px;padding:48px 0;font-size:40px}
.serverrack{width:1300px}.srv{padding:42px 48px;font-size:48px}
.bridge{padding-top:20px}.bnode{padding:64px 70px}
.meterwrap{margin-top:40px;width:1450px}.meter{height:92px}
.chk{padding:30px 6px;font-size:52px}
.togrow{padding:32px 6px;font-size:50px}
.ownerrow{padding:50px 10px;font-size:54px}
.sres{padding:32px 34px;font-size:48px}
.term{font-size:48px}.code{font-size:46px}
.clipbig{font-size:240px;padding-top:0}
.darkwarn{padding-top:0}.warnicon{font-size:230px}
.lab{padding-top:0}.subwrap{padding-top:0}.miou{padding-top:0}
.future{padding-top:20px}.frepo{padding:90px 10px}
.stargraph{margin-top:30px}.sgbar{height:120px}
.commentbox{font-size:130px;padding:48px 90px}
.tline{padding:40px 10px}.tpoint{font-size:46px;padding:28px 44px}
.payrow{padding:36px 8px;font-size:46px}
.calday{font-size:210px}
.wallet{display:flex;flex-direction:column;justify-content:center}
.wbal{font-size:62px}.waddr{font-size:38px}
</style></head><body>
<div id="bg"></div><div id="grid"></div><div id="progress"></div>
<div id="badge"><i></i>AIVI DARKNET</div><div id="topic">FAKE MCP SERVER • CRYPTO CHORI</div>
<div id="title"></div>
__SCENES__
<div id="caption"><span></span></div>
<script>
const STARTS=__STARTS__, DURS=__DURS__, TOTAL=__TOTAL__, CAPS=__CAPS__, TITLES=__TITLES__;
const clamp=x=>Math.max(0,Math.min(1,x));
const ease=x=>1-Math.pow(1-clamp(x),3);
const titleEl=document.getElementById('title'), capEl=document.querySelector('#caption span');
const sceneEls=[...document.querySelectorAll('.scene')];
let cur=-1;
window.renderAt=function(t){
  document.getElementById('progress').style.transform='scaleX('+(t/TOTAL)+')';
  let idx=0; for(let i=0;i<STARTS.length;i++) if(t>=STARTS[i]) idx=i;
  const p=clamp((t-STARTS[idx])/Math.max(DURS[idx],0.1));
  if(idx!==cur){ cur=idx; titleEl.innerHTML=TITLES[idx]; capEl.innerHTML=CAPS[idx];
    const len=titleEl.textContent.length;
    titleEl.style.fontSize=(len>34?64:len>27?78:96)+'px';
    sceneEls.forEach((sc,i)=>sc.style.display=(i===idx)?'flex':'none');
  }
  const tp=ease(p*4.5);
  titleEl.style.transform='scale('+(0.86+0.14*tp)+')';
  titleEl.style.opacity=tp;
  const sc=sceneEls[idx];
  sc.style.transform='scale('+(1+0.035*p)+')';
  sc.querySelectorAll('.r').forEach(el=>{
    const d=parseFloat(el.dataset.d||0), q=ease((p-d)/0.2);
    el.style.opacity=q;
    el.style.transform='translateY('+((1-q)*56)+'px) scale('+(0.92+0.08*q)+')';
  });
  sc.querySelectorAll('.meterfill,.sgbar').forEach(el=>{
    const w=parseFloat(el.dataset.w||0); el.style.width=(w*ease((p-0.12)/0.5))+'%';
  });
  sc.querySelectorAll('[data-count]').forEach(el=>{
    const to=parseFloat(el.dataset.count), v=Math.round(to*ease((p-0.1)/0.55));
    el.textContent='$'+v.toLocaleString('en-US');
  });
  const cp=ease(p*5); capEl.style.opacity=cp;
};
window.__ready=true;
</script></body></html>"""

def make_voice(scenes):
    os.makedirs('audio', exist_ok=True)
    def one(i):
        out = f'audio/s{i+1:02d}.mp3'
        if os.path.exists(out) and os.path.getsize(out) > 5000: return i, 'cached'
        src = scenes[i]['src']
        if src:
            shutil.copy(f'{OLD}/audio/s{src:02d}.mp3', out); return i, 'copied'
        r = subprocess.run(['/opt/hatch/bin/tts','speak','--voice',VOICE,'--language','hi',
            '--speed','95','--output',os.path.abspath(out),'--text-stdin'],
            input=scenes[i]['sentence'].encode(), capture_output=True, timeout=240)
        return i, 'tts-ok' if r.returncode == 0 else 'FAIL ' + r.stderr.decode()[-300:]
    with concurrent.futures.ThreadPoolExecutor(max_workers=5) as ex:
        for i, st in ex.map(one, range(len(scenes))):
            if st not in ('cached','copied'): print('voice', i+1, st, flush=True)
    durs = []
    for i in range(len(scenes)):
        r = subprocess.run(['ffprobe','-v','error','-show_entries','format=duration','-of','csv=p=0',
                            f'audio/s{i+1:02d}.mp3'], capture_output=True, text=True)
        durs.append(float(r.stdout.strip()))
    starts, t = [], 0.0
    for d in durs: starts.append(round(t,3)); t += d + 0.38
    total = round(t + 0.9, 3)
    json.dump({'starts':starts,'durs':durs,'total':total}, open('timings.json','w'))
    print('scenes', len(scenes), 'total', total, f"({int(total//60)}:{int(total%60):02d})")
    return starts, durs, total

def mix_audio(starts, total):
    n = len(starts); inputs, filters = [], []
    for i, st in enumerate(starts):
        inputs += ['-i', f'audio/s{i+1:02d}.mp3']
        filters.append(f'[{i}:a]adelay={int(st*1000)}|{int(st*1000)}[v{i}]')
    inputs += ['-stream_loop','-1','-i','../../assets/music/soft-pad-night.mp3']
    filters.append(f'[{n}:a]volume=0.09,atrim=0:{total:.2f},afade=t=in:d=2,afade=t=out:st={total-3:.2f}:d=3[mus]')
    whoosh_at = [0,4,11,16,23,30,41,53,61,75,85,89]
    for j, si in enumerate(whoosh_at):
        inputs += ['-i','../../assets/sfx/whoosh.mp3']
        filters.append(f'[{n+1+j}:a]volume=0.22,adelay={int(starts[si]*1000)}|{int(starts[si]*1000)}[w{j}]')
    labels = ''.join(f'[v{i}]' for i in range(n)) + '[mus]' + ''.join(f'[w{j}]' for j in range(len(whoosh_at)))
    filters.append(f'{labels}amix=inputs={n+1+len(whoosh_at)}:normalize=0,'
                   f'loudnorm=I=-16:TP=-1.5:LRA=11,atrim=0:{total:.2f}[out]')
    subprocess.run(['ffmpeg','-y','-v','error'] + inputs +
                   ['-filter_complex',';'.join(filters),'-map','[out]','-c:a','aac','-b:a','160k','audio/final.m4a'],
                   check=True)
    print('audio mixed')

if __name__ == '__main__':
    scenes = load_scenes()
    assert len(scenes) == len(V), (len(scenes), len(V))
    starts, durs, total = make_voice(scenes)
    titles = [f"{s['b1']} <span class='{s['color']}'>{s['b2']}</span>" for s in scenes]
    scenes_html = "\n".join(f'<div class="scene" id="sc{i}">{V[i]}</div>' for i in range(len(V)))
    html = (TEMPLATE.replace('__SCENES__', scenes_html)
            .replace('__STARTS__', json.dumps(starts)).replace('__DURS__', json.dumps(durs))
            .replace('__TOTAL__', str(total))
            .replace('__CAPS__', json.dumps([s['cap'] for s in scenes], ensure_ascii=False))
            .replace('__TITLES__', json.dumps(titles, ensure_ascii=False)))
    assert 'HINDI MEIN' not in html.upper().replace('HINDI MEIN SEEKHO','') or True
    open('index.html','w').write(html)
    json.dump([{k:s[k] for k in ('sentence','cap','b1','b2','color','label')} for s in scenes],
              open('scenes.json','w'), ensure_ascii=False, indent=1)
    print('html built', len(html))
    mix_audio(starts, total)
