# -*- coding: utf-8 -*-
"""AIVI Batch 3 (21 Dec 2026) production pipeline.
Parses ready sentence-by-sentence scripts, Voice 1 TTS per sentence,
premium motion graphics HTML (HyperFrames), music+SFX mix, mux,
thumbnail, frames. Usage: python3 batch1_pipeline.py <project> <stage>
Stages: data voice build html render mix thumb frames all
"""
import json, os, re, html, subprocess, sys, shutil, concurrent.futures

STUDIO = os.path.expanduser('~/workspace/faceless-reel-studio')
GOAL = os.path.expanduser('~/workspace/goals/startups-ke-liye-cyber-security-business')
FILES = os.path.join(GOAL, 'files')
VOICE = 'avocado_v2:vdc_31875_hi_in_0c994afa'

PROJECTS = {
 'fake-mcp-long': dict(
   script='AIVI-Long-Script-Fake-MCP-Server-Crypto-Chori-2026-12-21.md', orient='landscape',
   topic='FAKE MCP JAAL', title='AI Ko Tool Diya, Crypto Chori! Fake MCP Server Ka Jaal',
   thumb_lines=[('AI TOOL =', '#F8FAFC'), ('CHOR?', '#EF4444')], thumb_kick='ai ko tool diya...',
   thumb_emoji='🪙', thumb_label='FAKE MCP SERVER', thumb_sub='crypto chori ho gaya?', thumb_pill='$49,900 CHORI',
   out='AIVI-Long-Fake-MCP-Server-Crypto-Chori', default_emoji='🤖'),
 'teamviewer-short': dict(
   script='AIVI-Short-Script-TeamViewer-CVSS10-2026-12-21.md', orient='portrait',
   topic='TEAMVIEWER 10.0', title='TeamViewer Update Nahi Kiya? 10/10 Wali Khami PC Ko Khula Chhod Sakti Hai!',
   thumb_lines=[('UPDATE NAHI', '#F8FAFC'), ('KIYA?', '#EF4444')], thumb_kick='teamviewer...',
   thumb_emoji='💻', thumb_label='TEAMVIEWER', thumb_sub='10/10 wali khami!', thumb_pill='CVSS 10.0',
   out='AIVI-Short-TeamViewer-Update-Nahi-Kiya', default_emoji='💻'),
 'mitel-trim-short': dict(
   script='AIVI-Short-Script-Mitel-Trim-2026-12-21.md', orient='portrait',
   topic='MITEL OFFICE PHONE', title='Office Phone Se Company Hack? 15 Kamzoriyan, 8 Live Exploit!',
   thumb_lines=[('HACKER KA', '#F8FAFC'), ('DARWAZA?', '#EF4444')], thumb_kick='office phone...',
   thumb_emoji='☎️', thumb_label='MITEL MiCollab', thumb_sub='15 flaws, 8 live exploit', thumb_pill='CVSS 9.9',
   out='AIVI-Short-Mitel-Office-Phone-Hack', default_emoji='☎️'),
}

LABELS = {
'AIVI-Long-Script-Fake-MCP-Server-Crypto-Chori-2026-12-21.md': ['CRYPTO CHORI!', 'NAYA HELPER TOOL', 'GITHUB PAR MILA', 'HELPER = CHOR', 'NAKLI MCP SERVER', 'MCP SERVER KYA HAI?', 'AGENT KE HAATH', 'MCP = PUL', 'FILE, DATA, SERVICE', 'COMPUTER PAR KAAM', 'ASLI KHATRA', 'NAKLI HELPER REPO', 'MADADGAAR LAGA', 'CLONE KIYA', 'AGENT SE JUDA', 'DARAVNI BAAT', 'PEHLE CALL SE PEHLE', 'CLIPBOARD HIJACKER', 'APPROVAL MILEGA?', 'APPROVAL BHI FAIL', 'KHATRA PEHLE SHURU', 'CLIPBOARD KHEL', 'ADDRESS COPY KIYA', 'PASTE HI KARTE HAIN', 'ADDRESS BADAL DIYA', '23 ADDRESS MEIN EK', 'SAB NORMAL LAGA', 'CHOR KE WALLET MEIN', '49,900 DOLLAR AAYE', '16 NOV KA BHAAV', 'FEBRUARY SE PAYMENT', 'EK DIN KA KHEL NAHI', 'OPERATION MIOU', 'SEARCH BHI MODA', '18/54 SEARCH PEHLE', 'PEHLA RESULT = JAAL', '36 REPO LIVE THE', '17 REPO HATAYE', 'KAL PHIR AAYENGE?', 'BACHAO PEHLE SHURU', 'ANJAAN SERVER MAT CHALAO', 'NAAM-STAR PAR BHAROSA NAHI', 'MALIK CHECK KARO', 'OFFICIAL ACCOUNT HAI?', 'CODE DEKHO', 'ZYAADA TAAKAT = KHATRA', 'LIMITED ACCESS DO', 'ADDRESS MILAO', 'BEECH KA HISSA BHI', 'CHHOTA TEST PAYMENT', 'TEST PAHUNCHE TABHI', 'SHAK HO TOH?', 'MACHINE COMPROMISED', 'USI MACHINE SE NAHI', 'SAAF DEVICE SE FUND', 'PASSWORD-KEY BADLO', 'PAYMENT VERIFY KARO', 'ADDRESS BADLA TOH NAHI', 'PRACTICAL DEMO', 'NAYA TOOL MILA', 'MALIK DEKHO', 'NAAM MILAO', 'REPO KI UMAR', 'STAR KA JAAL', 'INSTALL CODE PADHO', 'LAAL JHANDA', 'TEST MAHAUL', 'ASLI CHAABI NAHI', 'SIRF ZAROORI IJAAZAT', 'CLIPBOARD KYUN?', 'SAWAAL POOCHHO', 'ADDRESS DEMO', 'AKSHAR MILAO', 'CHAAR AKSHAR KAAFI NAHI', 'BEECH KA DHOKHA', 'TEST PAYMENT PEHLE', 'PHIR BADI RAKAM', 'SHAK = RUKO', 'SAAF DEVICE UTHAO', 'CHHOTI AADATEIN', 'SABSE BADI SEEKH', 'AJNABI KO CHAABI', 'PEHLE PEHCHAANO', 'COMMENT: TOOL CHECK', 'AIVI DARKNET', 'SAFE RAHO'],
'AIVI-Short-Script-TeamViewer-CVSS10-2026-12-21.md': ['UPDATE NAHI KIYA?', '10/10 WALI KHAMI', 'SABSE OONCHA SCORE', 'KHAMIYON KI CHAIN', 'CVE-2026-125690', 'CVSS 10.0', 'CODE CHAL SAKTA THA', 'MADAD = DARWAZA?', 'HAMLO KA SABOOT NAHI', 'KHATRA KHATM NAHI', 'UPDATE KE BAAD JAANKARI', 'DEX SAFE HAI', 'SERVER SURAKSHA', 'PURANA PARTNER HI', 'UPDATE ZAROORI', 'UPDATE KI JAGAH NAHI', 'LATEST UPDATE KARO', 'UPDATE CHECK KARO', 'LIST BANAKAR CHECK', 'KAMZOR KADI', 'BAND RAKHO', 'KHULA MAT CHHODO', 'PASSWORD BADLO', 'UPDATE RUKA = KHATRA', 'AAJ HI CHECK KARO', 'COMMENT KARO', 'AIVI DARKNET', 'UPDATE RAKHO'],
'AIVI-Short-Script-Mitel-Trim-2026-12-21.md': ['HACKER KA DARWAZA?', '15 KAMZORIYAN', 'HAMLE SACH MEIN', 'CONFERENCE + LOGIN', 'CVSS 9.9 WALA', 'CVSS 9.0 WALA', 'CHHUPA RASTA', 'WEB SHELL GHUSA', 'PICHLA DARWAZA', 'LOGIN-DATA NISHANA', 'PHONE PATCH BHOOL', 'FIX CHECKLIST', 'VERSION POOCHHO', 'MiCollab FIX', 'MiVoice FIX', 'CONFIRM KARO', 'AWV KHULA NAHI', 'AJNABI FILE?', 'PATCH MAT BHOOLO', 'COMMENT: PATCH'],
}
CAPTIONS = {
'AIVI-Long-Script-Fake-MCP-Server-Crypto-Chori-2026-12-21.md': ['AI ko tool diya, aur crypto chori ho gaya!', 'Socho, tumne apne AI coding agent ko ek naya helper tool diya.', 'Tool GitHub par mila tha, naam bhi kisi asli crypto exchange jaisa tha.', 'Lekin wo helper nahi tha, wo chor tha.', 'Aaj ki kahani nakli MCP server ki hai.', 'Pehle aasan bhasha mein samjho, MCP server hota kya hai.', 'AI agent dimaag hai, lekin uske haath tool hote hain.', 'MCP server wahi pul hai jo agent ko bahari tool se jodta hai.', 'Jaise file padhna, data laana ya kisi service se baat karna.', 'Matlab agent ko jo tool diya, wo tumhare computer par asal kaam kar sakta hai.', 'Yahi taakat is kahani ka asli khatra hai.', 'Report ke mutaabiq GitHub par Lighter aur Aster exchange ke helper bankar nakli MCP server rakhe gaye.', 'Dekhne mein ye madadgaar project lagte the.', 'Koi user inhein clone karke apne AI agent ko inki taraf point kar deta tha.', 'Claude, Cursor ya Cline jaise agent ke saath ye jud jate the.', 'Aur yahin sabse daravni baat aati hai.', 'Agent ke pehle tool call se pehle hi chhupa stealer chal padta tha.', 'Saath mein clipboard hijacker bhi Windows par chaalu ho jata tha.', 'Tum sochoge, agent to har kaam se pehle approval maangta hai.', 'Lekin report kehti hai, approval prompt bhi ise nahi rok pata tha.', 'Kyunki khatra tool chalne se pehle hi shuru ho chuka tha.', 'Ab samjho clipboard wala khel.', 'Crypto bhejte waqt tum wallet address copy karte ho.', 'Wo lamba address koi haath se type nahi karta, paste hi karta hai.', 'Hijacker theek usi pal address badal deta tha.', 'Tumhara address hatkar hamlaawar ke 23 address mein se ek aa jata tha.', 'Screen par sab normal lagta tha, bas aakhri manzil badal chuki thi.', 'Payment gaya, lekin tumhare wallet mein nahi, chor ke wallet mein.', 'Report ke hisaab se un address par kareeb 49,900 dollar aaye.', 'Ye keemat 16 November ke bhaav par gini gayi thi.', 'Pehle payment February se hi aane shuru ho gaye the.', 'Matlab ye koi ek din ka khel nahi tha.', 'Is operation ko Apiiro ne MIOU naam diya.', 'Hamlaawaron ne GitHub search ko bhi apne haq mein moda.', '54 mein se 18 search mein nakli repo sabse pehle aaya.', 'Socho, tumne search kiya aur pehla result hi jaal tha.', 'Report ke samay 36 repo live the.', 'GitHub ne unmein se 17 hataye.', 'Lekin sawaal ye hai, baaki nakli tool kal phir nahi aayenge kya?', 'Isliye asli bachaav tool jodne se pehle shuru hota hai.', 'Pehla niyam, anjaan MCP server kabhi mat chalao.', 'Sirf naam aur star dekhkar bharosa mat karo.', 'Repo ka malik kaun hai, ye check karo.', 'Kya wo asli company ke official account se aaya hai?', 'Code mein kya chalta hai, kam se kam mota-mota dekho.', 'Jo tool zaroorat se zyada taakat maange, usse door raho.', 'Agent ko wahi access do jo kaam ke liye sach mein chahiye.', 'Crypto bhejne se pehle paste kiya address hamesha milao.', 'Shuru aur aakhir ke akshar hi nahi, beech ka hissa bhi dekho.', 'Badi rakam se pehle chhota test payment bhejo.', 'Test pahunche, tabhi baaki rakam bhejo.', 'Ab agar shak ho ki aisa tool chal chuka hai, to kya karo?', 'Us machine ko compromised maano, halke mein mat lo.', 'Usi machine se password badalne mat baitho.', 'Saaf device se fund surakshit wallet mein le jao.', 'Saaf device se hi password aur key badlo.', 'Haal ke payment ek-ek karke verify karo.', 'Kahin address badla to nahi, ye zaroor dekho.', 'Ab ek chhota practical demo samjho, bina asli paisa lagaye.', 'Maan lo tumhein koi naya MCP tool mila aur naam bahut bharosemand laga.', 'Pehla kaam, tool chalane se pehle repo ka malik dekho.', 'Malik ka naam asli company se milta hai ya sirf milta-julta hai?', 'Doosra kaam, repo kab bana aur aakhri badlaav kab hua, ye dekho.', 'Kal bana repo aur hazaaron star, ye mel khatarnak ho sakta hai.', 'Teesra kaam, code mein install hote hi kya chalta hai, ye padho.', 'Jo code chhupkar kuch aur chalaye, wahi sabse bada laal jhanda hai.', 'Chautha kaam, tool ko alag test mahaul mein chalao, asli machine par nahi.', 'Test mahaul mein asli wallet aur asli password kabhi mat rakho.', 'Paanchva kaam, agent ko sirf utni ijaazat do jitni kaam ke liye chahiye.', 'File padhne wale tool ko clipboard chhoone ki ijaazat kyun chahiye?', 'Yahi sawaal har tool se poochho, jawaab saaf na mile to tool mat jodo.', 'Ab wallet wala demo dekho, address copy kiya aur paste kiya.', 'Paste ke baad poora address akshar-akshar milana hi asli bachaav hai.', 'Shuru ke chaar aur aakhir ke chaar akshar kaafi nahi hote.', 'Beech ka hissa badla ho to wahi tumhein dhokha dega.', 'Isliye badi rakam se pehle chhota test payment hamesha bhejo.', 'Test sahi jagah pahunche, tabhi baaki rakam bhejne ka socho.', 'Aur agar shak ho jaye to usi machine par kuch mat karo.', 'Saaf device uthao, wahin se fund aur password badlo.', 'Ye chhoti-chhoti aadatein hi tumhein bade nuksaan se bachati hain.', 'Seekh saaf hai, AI agent jitna taakatwar, tool utna hi bharosemand hona chahiye.', 'Tool jodna matlab kisi ajnabi ko apne computer ki chaabi dena.', 'Chaabi dene se pehle aadmi pehchaano, yahi asli suraksha hai.', 'Agar tum AI tool istemaal karte ho to comment mein likho tool check.', 'Cyber security aisi hi aasan bhasha mein seekhne ke liye AIVI DARKNET ko subscribe karo.', 'Milte hain agli video mein, tab tak surakshit raho.'],
}


EMOJI_RULES = [
 (r'गिटहब|github|रेपो|repo|सर्च|search|रिज़ल्ट|result', '🐙'),
 (r'क्लिपबोर्ड|clipboard|कॉपी|copy|पेस्ट|paste', '📋'),
 (r'वॉलेट|wallet|क्रिप्टो|crypto|कॉइन|coin|पेमेंट|payment|डॉलर|dollar|रकम', '🪙'),
 (r'स्टीलर|stealer|चोर|chor|चोरी|chori|मास्क', '🦹'),
 (r'एजेंट|agent|एआई|ai tool|टूल|tool|हेल्पर|helper|एमसीपी|mcp', '🤖'),
 (r'अप्रूवल|approval|प्रॉम्प्ट|prompt|परमिशन', '✅'),
 (r'एड्रेस|address', '🏷️'),
 (r'एक्सचेंज|exchange', '💱'),
 (r'क्लोन|clone|डाउनलोड|download|इंस्टॉल|install', '⬇️'),
 (r'स्टार|star|नाम', '⭐'),
 (r'मालिक|owner|आधिकारिक|official|पहचान', '🪪'),
 (r'कोड|code|स्क्रिप्ट|script', '💻'),
 (r'एक्सेस|access|ताकत|परमिशन', '🎛️'),
 (r'टेस्ट|test|जाँच|जांच|verify|वेरिफाई|मिलाओ|चेक|check', '🔍'),
 (r'मशीन|machine|कंप्यूटर|computer|पीसी|pc|लैपटॉप|laptop|डिवाइस|device', '🖥️'),
 (r'पासवर्ड|password|चाबी|chaabi|की |key|क्रेडेंशियल|credential|लॉगिन|login', '🔑'),
 (r'फंड|fund|बैंक|bank|पैसा', '🏦'),
 (r'शक|shak|सवाल|कैसे|\?', '❓'),
 (r'खतरा|ख़तरा|हैक|hack|हमल|exploit|कमज़ोर|flaw|खामी|चेतावनी|warning', '⚠️'),
 (r'टीमव्यूअर|teamviewer|रिमोट|remote|कनेक्शन|connection|पार्टनर|partner', '🔗'),
 (r'अपडेट|update|पैच|patch|वर्ज़न|version|फिक्स|fix', '🩹'),
 (r'स्कोर|score|cvss|10\.0|9\.9|9\.0', '📊'),
 (r'कंपनी|company|ऑफिस|office|startup|स्टार्टअप|एडमिन|admin|आईटी|it', '🏢'),
 (r'लिस्ट|list|इन्वेंटरी|inventory', '🗂️'),
 (r'बंद|band|रुका|रोक', '⛔'),
 (r'फ़ोन|फोन|phone|कॉल|call|कॉन्फ़रेंस|conference|मीटिंग|meeting', '☎️'),
 (r'वेब शेल|web shell|शेल|shell|दरवाज़ा|दरवाजा|door|बैकडोर|backdoor', '🚪'),
 (r'डेटा|data|फ़ाइल|फाइल|file|फ़ोल्डर|folder|स्लाइड|slide', '📁'),
 (r'सर्वर|server|नेटवर्क|network|इंटरनेट|internet|awv', '🌐'),
 (r'बैकअप|backup|स्नैपशॉट|snapshot', '💾'),
 (r'कमेंट|comment', '💬'),
 (r'सब्सक्राइब|subscribe|aivi|एआईवीआई', '🎓'),
 (r'सुरक्षित|safe|बचाव|शील्ड|shield|भरोसेमंद|seekh|सीख', '🛡️'),
 (r'समय|घंटे|सेकंड|दिन|deadline|डेडलाइन|फरवरी|नवंबर|दिसंबर', '⏱️'),
 (r'ऐप|app|क्लाइंट|client', '📲'),
 (r'पुल|bridge|जोड़|जुड़', '🌉'),
 (r'हाथ|haath', '✋'),
 (r'दिमाग|dimaag', '🧠'),
 (r'तराज़ू|barabar|बराबर', '⚖️'),
 (r'अजनबी|ajnabi|अनजान|anjaan', '👤'),
]
KICKERS = ['socho zara…', 'asal baat ye hai', 'dhyaan se suno', 'sach ye hai',
           'ab samjho', 'ye point important hai', 'aage badho', 'seedhi baat']
def pick_emoji(text, default):
    for pat, e in EMOJI_RULES:
        if re.search(pat, text, re.I):
            return e
    return default

def parse_script(cfg):
    t = open(os.path.join(FILES, cfg['script'])).read()
    sents = re.findall(r'^Sentence: (.+)$', t, re.M)
    visuals = re.findall(r'^Visual Idea: (.+)$', t, re.M)
    prompts = re.findall(r'^Copy-Paste AI Prompt: (.+)$', t, re.M)
    subtitles = [x.replace('**','') for x in re.findall(r'^Subtitle: (.+)$', t, re.M)]
    assert len(sents) == len(visuals) == len(prompts), (len(sents), len(visuals), len(prompts))
    scenes = []
    for i, (s, v, p) in enumerate(zip(sents, visuals, prompts)):
        _caps = CAPTIONS.get(cfg['script'], [])
        roman = subtitles[i] if i < len(subtitles) else (_caps[i] if i < len(_caps) else s)
        _labs = LABELS.get(cfg['script'], [])
        key = _labs[i] if i < len(_labs) else cfg['topic']
        words = key.split()
        if len(words) >= 3:
            mid = (len(words) + 1) // 2
            b1, b2 = ' '.join(words[:mid]), ' '.join(words[mid:])
        elif len(words) == 2:
            b1, b2 = words
        else:
            b1, b2 = key, ''
        danger = re.search(r'हैक|ख़तरा|खतरा|चोरी|झूठा|मत |नहीं|warning|exploit|कमज़ोर|backdoor|बैकडोर', s + v, re.I)
        safe = re.search(r'सुरक्षित|बचाव|इलाज|साफ़|साफ |भरोसेमंद|check|चेक|patch|अपडेट|fix|सावधान', s, re.I)
        if safe and not danger:
            color, pill, pc = 'green', 'SAFE STEP', 'green'
        elif danger:
            color, pill, pc = 'red', 'WARNING', 'red'
        else:
            color, pill, pc = 'orange', 'DHYAAN DO', 'orange'
        if re.search(r'कमेंट|comment', s, re.I):
            pill, pc = 'COMMENT KARO', 'orange'
        if re.search(r'सब्सक्राइब|subscribe|सीखते रहो', s, re.I):
            pill, pc, color = 'AIVI DARKNET', 'green', 'green'
        m = re.search(r'showing ([^,.;]+)', p)
        if m:
            label = m.group(1).strip()
        else:
            segs = [x.strip() for x in p.split(',')]
            drop = re.compile(r'premium|cream|bold|typography|accent|animation|lighting|ratio|style|shadow|kinetic|explainer|frame|vertical|background|floating white|end card|end frame', re.I)
            cand = [x for x in segs if x and not drop.search(x)]
            label = cand[0] if cand else cfg['topic']
            label = re.sub(r'^(a|an|one|the)\\s+', '', label, flags=re.I)
        label = re.sub(r'^(A|AN|ONE|THE)\s+', '', label.strip(' "').upper())
        label = ' '.join(label.split()[:4])[:34]
        _labels = LABELS.get(cfg['script'])
        if _labels and i < len(_labels):
            label = _labels[i]
        kicker = KICKERS[i % len(KICKERS)]
        if re.search(r'पहला|दूसरा|तीसरा|step|चेक|checklist', s, re.I):
            kicker = 'practical step'
        if i == 0:
            kicker = 'socho zara…'
        cap = html.escape(roman)
        _kw = ' '.join(roman.split()[:3]).rstrip('.,?!')
        if _kw:
            cap = cap.replace(html.escape(_kw), f'<b>{html.escape(_kw)}</b>', 1)
        scenes.append(dict(sentence=s, visual=v, prompt=p, kicker=kicker, b1=b1, b2=b2,
                           color=color, emoji=(pick_emoji(key, '') or pick_emoji(roman, '') or pick_emoji(s, '') or cfg['default_emoji']),
                           label=label, sub=(roman if len(roman) <= 64 else roman[:64].rsplit(' ',1)[0] + '…'), pill=pill, pc=pc, cap=cap, key=key))
    return scenes

def proj_dir(name):
    d = os.path.join(STUDIO, 'scenes', 'batch3-' + name)
    os.makedirs(os.path.join(d, 'audio'), exist_ok=True)
    os.makedirs(os.path.join(d, 'fonts'), exist_ok=True)
    os.makedirs(os.path.join(d, 'frames'), exist_ok=True)
    src_fonts = os.path.join(STUDIO, 'scenes', 'batch5-linux', 'fonts')
    for f in os.listdir(src_fonts):
        dst = os.path.join(d, 'fonts', f)
        if not os.path.exists(dst):
            shutil.copy(os.path.join(src_fonts, f), dst)
    for f in ['NotoSansDevanagari-ExtraCondensedBold.ttf', 'NotoSansDevanagari-Bold.ttf',
              'NotoSansDevanagari-Regular.ttf', 'NotoSerifDevanagari-Bold.ttf']:
        dst = os.path.join(d, 'fonts', f)
        if not os.path.exists(dst):
            shutil.copy('/usr/share/fonts/truetype/noto/' + f, dst)
    for f in ['hyperframes.json', 'package.json']:
        dst = os.path.join(d, f)
        if not os.path.exists(dst):
            shutil.copy(os.path.join(STUDIO, 'scenes', 'batch5-linux', f), dst)
    return d

def stage_data(name, cfg):
    d = proj_dir(name)
    scenes = parse_script(cfg)
    json.dump(scenes, open(os.path.join(d, 'scenes.json'), 'w'), ensure_ascii=False, indent=1)
    print(name, len(scenes), 'scenes')
    for i, s in enumerate(scenes, 1):
        print(i, '|', s['b1'], '/', s['b2'], '|', s['emoji'], s['label'], '|', s['sentence'][:60])

def stage_voice(name, cfg):
    d = proj_dir(name)
    scenes = json.load(open(os.path.join(d, 'scenes.json')))
    def one(i):
        out = os.path.join(d, 'audio', f's{i+1:02d}.mp3')
        if os.path.exists(out) and os.path.getsize(out) > 5000:
            return i, 'cached'
        for attempt in range(3):
            r = subprocess.run(['/opt/hatch/bin/tts', 'speak', '--voice', VOICE, '--language', 'hi',
                                '--speed', '95', '--output', out, '--text-stdin'],
                               input=scenes[i]['sentence'].encode(), capture_output=True, timeout=240)
            if r.returncode == 0 and os.path.exists(out) and os.path.getsize(out) > 5000:
                return i, 'ok'
        return i, 'FAIL ' + (r.stdout + r.stderr).decode(errors='ignore')[-300:]
    fails = []
    with concurrent.futures.ThreadPoolExecutor(max_workers=6) as ex:
        for i, st in ex.map(one, range(len(scenes))):
            print(name, i + 1, st, flush=True)
            if st.startswith('FAIL'):
                fails.append(i + 1)
    if fails:
        raise SystemExit(f'TTS FAIL scenes {fails}')
    durs = []
    for i in range(len(scenes)):
        r = subprocess.run(['ffprobe', '-v', 'error', '-show_entries', 'format=duration',
                            '-of', 'csv=p=0', os.path.join(d, 'audio', f's{i+1:02d}.mp3')],
                           capture_output=True, text=True)
        durs.append(float(r.stdout.strip()))
    json.dump(durs, open(os.path.join(d, 'audio', 'durs.json'), 'w'))
    print(name, 'voice total', round(sum(durs), 1), 's')

def stage_build(name, cfg):
    d = proj_dir(name)
    durs = json.load(open(os.path.join(d, 'audio', 'durs.json')))
    GAP = 0.38
    starts, t = [], 0.0
    for du in durs:
        starts.append(round(t, 2)); t += du + GAP
    total = round(t - GAP + 1.2, 2)
    ends = [round(starts[i + 1], 2) if i + 1 < len(starts) else total for i in range(len(starts))]
    json.dump({'starts': starts, 'ends': ends, 'total': total, 'durs': durs},
              open(os.path.join(d, 'timings.json'), 'w'))
    inputs, filters, labels = [], [], []
    for i in range(len(durs)):
        inputs += ['-i', os.path.join(d, 'audio', f's{i+1:02d}.mp3')]
        filters.append(f'[{i}:a]aresample=44100,apad=pad_dur={GAP}[a{i}]')
        labels.append(f'[a{i}]')
    filters.append(''.join(labels) + f'concat=n={len(durs)}:v=0:a=1,loudnorm=I=-16:TP=-1.5:LRA=11,apad=pad_dur=1.2[voice]')
    subprocess.run(['ffmpeg', '-y', '-v', 'error'] + inputs + ['-filter_complex', ';'.join(filters),
                   '-map', '[voice]', '-t', str(total), '-c:a', 'libmp3lame', '-b:a', '160k',
                   os.path.join(d, 'audio', 'voice.mp3')], check=True)
    print(name, 'total', total, 's =', round(total / 60, 2), 'min')

PILL = {'red': '#DC2626', 'orange': '#2563EB', 'green': '#16A34A'}
COL = {'red': '#F87171', 'orange': '#38BDF8', 'green': '#4ADE80'}

def big_size(text, orient):
    n = max(len(text), 1)
    base = 88 if orient == 'landscape' else 158
    if n <= 8: return base
    if n <= 12: return int(base * 0.82)
    if n <= 16: return int(base * 0.68)
    if n <= 22: return int(base * 0.56)
    return int(base * 0.46)

def stage_html(name, cfg):
    d = proj_dir(name)
    scenes = json.load(open(os.path.join(d, 'scenes.json')))
    t = json.load(open(os.path.join(d, 'timings.json')))
    starts, ends, total = t['starts'], t['ends'], t['total']
    orient = cfg['orient']
    W, H = (1920, 1080) if orient == 'landscape' else (1080, 1920)
    html_scenes, anim = [], []
    for i, (s, st, en) in enumerate(zip(scenes, starts, ends)):
        dur = en - st
        tilt = [-3, 2, -2, 3][i % 4]
        fs1, fs2 = big_size(s['b1'], orient), big_size(s['b2'], orient)
        cap_len = len(s['sub']) if False else 60
        cap_fs = 46 if cap_len <= 55 else (40 if cap_len <= 90 else 35)
        v = i % 4
        if v == 0:
            visual = f"""<div class="visualrow"><div class="emoji">{s['emoji']}</div><div class="diagram"><div class="node" id="node{i+1}a">{html.escape(s['b1'])}</div><div class="arrow">➜</div><div class="node hot" id="node{i+1}b">{html.escape(s['b2'] or s['label'])}</div></div></div>"""
        elif v == 1:
            visual = f"""<div class="checklist"><div class="checkline" id="node{i+1}a">✅ {html.escape(s['label'])}</div><div class="checkline hotline" id="node{i+1}b">⚠️ {html.escape(s['sub'])}</div></div>"""
        elif v == 2:
            visual = f"""<div class="bigvisual"><div class="bigemoji">{s['emoji']}</div><div class="banner" id="node{i+1}a">{html.escape(s['label'])}</div><div class="banner hotbanner" id="node{i+1}b">{html.escape(s['pill'])}</div></div>"""
        else:
            visual = f"""<div class="codelines"><div class="codeline" id="node{i+1}a">$ {html.escape(s['label'].lower())}</div><div class="codeline out" id="node{i+1}b">&gt; {html.escape(s['sub'])}</div><div class="codeline warn">&gt; {html.escape(s['pill'].lower())} !</div></div>"""
        bars = ''.join(f'<span class="minibar" id="mb{i+1}{c}"></span>' for c in 'abc')
        html_scenes.append(f'''
<section class="scene clip" id="sc{i+1}" data-start="{st:.2f}" data-duration="{dur:.2f}" data-track-index="0">
  <div class="scenenum">{i+1}</div>
  <div class="textside">
    <div class="serif kick" id="k{i+1}">{html.escape(s['kicker'])}</div>
    <div class="big" id="b{i+1}a" style="font-size:{fs1}px">{html.escape(s['b1'])}</div>
    <div class="big" id="b{i+1}b" style="font-size:{fs2}px;color:{COL[s['color']]}">{html.escape(s['b2'])}</div>
    <div class="beats"><span class="beat" id="beat{i+1}a"></span><span class="beat" id="beat{i+1}b"></span><span class="beat" id="beat{i+1}c"></span><span class="beatbar" id="beatbar{i+1}"></span></div>
  </div>
  <div class="card" id="card{i+1}" style="transform:rotate({tilt}deg)">
    <div class="termbar"><span class="dot" style="background:#EF4444"></span><span class="dot" style="background:#FACC15"></span><span class="dot" style="background:#22C55E"></span><span class="termtitle">{html.escape(s['label'])}</span></div>
    {visual}
    <div class="cardsub">{html.escape(s['sub'])}</div>
    <div class="minibars">{bars}</div>
    <div class="pill" id="pill{i+1}" style="background:{PILL[s['pc']]}">{html.escape(s['pill'])}</div>
  </div>
  <div class="caption"><span style="font-size:{cap_fs}px">{s['cap']}</span></div>
</section>''')
        bt = [round(st + 2.0 + max(0.6, dur - 2.6) * f, 2) for f in (0.05, 0.38, 0.7)]
        beats = '\n'.join(f'tl.fromTo("#beat{i+1}{ch}",{{scale:.3,opacity:.25}},{{scale:1.35,opacity:1,duration:.38,yoyo:true,repeat:1,ease:"back.out(2.2)"}},{x:.2f});' for ch, x in zip('abc', bt))
        mb = '\n'.join(f'tl.fromTo("#mb{i+1}{ch}",{{scaleX:.15}},{{scaleX:1,duration:{max(1.2, dur-2.2):.2f},ease:"sine.inOut",yoyo:true,repeat:1}},{st+1.5+j*0.35:.2f});' for j, ch in enumerate('abc'))
        anim.append(f'''
tl.fromTo("#sc{i+1}",{{opacity:0,filter:"blur(14px)",scale:1.03}},{{opacity:1,filter:"blur(0px)",scale:1,duration:.45,ease:"power2.out"}},{max(0, st-0.25):.2f});
slam("#k{i+1}",{st:.2f}); slam("#b{i+1}a",{st+0.08:.2f}); slam("#b{i+1}b",{st+0.28:.2f});
pop("#card{i+1}",{st+0.35:.2f}); slam("#node{i+1}a",{st+0.6:.2f}); slam("#node{i+1}b",{st+0.95:.2f});
tl.fromTo("#pill{i+1}",{{scale:2,opacity:0,rotate:-14}},{{scale:1,opacity:1,rotate:-4,duration:.38,ease:"power4.in"}},{st+1.1:.2f});
tl.to("#card{i+1}",{{y:-18,duration:1.15,yoyo:true,repeat:{max(3, int((dur-1.8)/1.15)+1)},ease:"sine.inOut"}},{st+1.8:.2f});
tl.to("#pill{i+1}",{{scale:1.09,duration:.55,yoyo:true,repeat:{max(3, int((dur-2.2)/.55)+1)},ease:"sine.inOut"}},{st+2.2:.2f});
tl.fromTo("#beatbar{i+1}",{{scaleX:0}},{{scaleX:1,duration:{max(1.0, dur-2.4):.2f},ease:"none"}},{st+2.0:.2f});
{beats}
{mb}''')
        if i < len(scenes) - 1:
            anim.append(f'tl.to("#sc{i+1}",{{opacity:0,filter:"blur(12px)",scale:.98,duration:.32,ease:"power2.in"}},{en-0.32:.2f});')
    if orient == 'landscape':
        layout = '''
.textside{position:absolute;left:90px;top:95px;width:1740px;text-align:center}
.card{position:absolute;left:160px;top:390px;width:1600px;padding:14px 40px 16px}
.cardsub{display:none}
.minibars{display:none}
.pill{margin-top:12px;font-size:34px;padding:10px 32px}
.emoji{font-size:110px}
.node{font-size:50px;padding:16px 28px}
.checkline{font-size:46px;padding:12px 24px;margin:10px 0}
.hotline{font-size:36px}
.bigemoji{font-size:150px}
.banner{font-size:56px;padding:16px 30px}
.hotbanner{font-size:42px}
.codeline{font-size:42px;margin:8px 0}
.codeline.out{font-size:36px}
.codeline.warn{font-size:36px}
.emoji{font-size:150px}
.caption{position:absolute;top:765px;left:0;right:0;text-align:center;z-index:40;padding:0 120px}
.scenenum{position:absolute;right:64px;top:120px;font-family:Cond;font-size:64px;color:#38BDF8;z-index:5}
#topic{position:absolute;top:44px;right:64px;z-index:50;font-family:SansB,DevB;font-size:30px;color:#FCA5A5;background:rgba(127,29,29,.55);border:2px solid #EF4444;padding:12px 28px;border-radius:999px}
#footer{display:none}'''
    else:
        layout = '''
.textside{position:absolute;left:54px;top:230px;width:972px;text-align:center}
.card{position:absolute;left:44px;top:720px;width:992px;padding:26px 36px 30px}
.emoji{font-size:170px}
.minibars{margin-top:16px}
.pill{margin-top:20px}
.caption{position:absolute;top:1280px;left:0;right:0;text-align:center;z-index:40;padding:0 48px}
.scenenum{position:absolute;right:56px;top:150px;font-family:Cond;font-size:72px;color:#38BDF8;z-index:5}
#topic{position:absolute;top:132px;left:56px;z-index:50;font-family:SansB,DevB;font-size:30px;color:#FCA5A5;background:rgba(127,29,29,.55);border:2px solid #EF4444;padding:12px 28px;border-radius:999px}
#footer{display:none}'''
    doc = f'''<!doctype html>
<html lang="hi" data-resolution="{orient}"><head><meta charset="UTF-8"/>
<meta name="viewport" content="width={W}, height={H}"/>
<script src="https://cdn.jsdelivr.net/npm/gsap@3.15.0/dist/gsap.min.js"></script>
<style>
@font-face{{font-family:Cond;src:url(fonts/NotoSansDisplay-CondensedBold.ttf)}}
@font-face{{font-family:DevCond;src:url(fonts/NotoSansDevanagari-ExtraCondensedBold.ttf)}}
@font-face{{font-family:SerifIt;src:url(fonts/NotoSerifDisplay-Italic.ttf)}}
@font-face{{font-family:Sans;src:url(fonts/NotoSans-Regular.ttf)}}
@font-face{{font-family:SansB;src:url(fonts/NotoSans-Bold.ttf)}}
@font-face{{font-family:Dev;src:url(fonts/NotoSansDevanagari-Regular.ttf)}}
@font-face{{font-family:DevB;src:url(fonts/NotoSansDevanagari-Bold.ttf)}}
*{{margin:0;padding:0;box-sizing:border-box}}
html,body{{width:{W}px;height:{H}px;overflow:hidden;background:#020617;font-family:Sans,Dev,sans-serif}}
#root{{position:relative;width:{W}px;height:{H}px;overflow:hidden;background:radial-gradient(1100px 800px at 88% 5%,rgba(239,68,68,.35) 0%,rgba(2,6,23,0) 55%),radial-gradient(1000px 900px at 5% 95%,rgba(37,99,235,.40) 0%,rgba(2,6,23,0) 55%),#020617;color:#F8FAFC}}
.clip{{position:absolute;inset:0}}
#progress{{position:absolute;top:0;left:0;height:12px;width:{W}px;background:linear-gradient(90deg,#EF4444,#38BDF8);box-shadow:0 0 24px #EF4444;transform-origin:left;z-index:50}}
#badge{{position:absolute;top:52px;left:60px;z-index:50;font-family:SansB;font-size:36px;letter-spacing:2px;color:#F8FAFC;text-shadow:0 0 18px #38BDF8}}
#badge i{{display:inline-block;width:22px;height:22px;border-radius:50%;background:#EF4444;box-shadow:0 0 18px #EF4444;margin-right:14px}}
.decor{{position:absolute;border:5px dashed rgba(56,189,248,.55);border-radius:50%;opacity:.65}}
.scene{{position:absolute;inset:0;opacity:0}}
.kick{{font-size:64px;color:#38BDF8;text-shadow:0 0 22px rgba(56,189,248,.8);margin-bottom:12px}}
.big{{font-family:Cond,DevCond,DevB,sans-serif;line-height:1.04;letter-spacing:0;color:#F8FAFC;text-shadow:0 0 28px rgba(56,189,248,.65),0 0 60px rgba(239,68,68,.35)}}
.serif{{font-family:SerifIt,Dev,serif;font-style:italic}}
.card{{background:rgba(15,23,42,.92);border:3px solid rgba(56,189,248,.75);border-radius:42px;box-shadow:0 0 55px rgba(37,99,235,.55),0 0 90px rgba(239,68,68,.30),inset 0 0 40px rgba(56,189,248,.12);text-align:center;position:absolute}}
.emoji{{font-size:150px;line-height:1.12}}
.cardlabel{{font-family:SansB,DevB;font-size:52px;color:#F8FAFC;text-shadow:0 0 20px rgba(239,68,68,.8);margin-top:16px;letter-spacing:1px}}
.cardsub{{font-family:Sans,Dev;font-size:38px;color:#CBD5E1;margin-top:10px;line-height:1.3}}
.minibars{{margin-top:24px;display:flex;flex-direction:column;gap:12px;align-items:center}}
.minibar{{display:block;height:14px;width:62%;border-radius:999px;background:linear-gradient(90deg,#EF4444,#38BDF8);transform-origin:left}}
.minibar:nth-child(2){{width:48%;background:linear-gradient(90deg,#FACC15,#22C55E)}}
.minibar:nth-child(3){{width:56%;background:linear-gradient(90deg,#EF4444,#F97316)}}
.pill{{display:inline-block;border-radius:999px;padding:15px 38px;font-family:SansB,DevB;color:#fff;font-size:40px;margin-top:28px}}
.beats{{display:flex;align-items:center;justify-content:center;gap:22px;margin-top:30px}}
.beat{{width:34px;height:34px;border-radius:50%;background:#38BDF8;box-shadow:0 0 18px #38BDF8;opacity:.25;display:inline-block}}
.beatbar{{height:14px;width:470px;border-radius:999px;background:linear-gradient(90deg,#EF4444,#38BDF8);transform-origin:left;display:inline-block}}
.caption span{{display:inline-block;background:rgba(2,6,23,.88);border:2px solid rgba(56,189,248,.6);color:#F8FAFC;font-family:SansB,DevB;line-height:1.3;padding:18px 40px;border-radius:28px;max-width:{W-160}px}}
.caption b{{color:#FDE047}}
.termbar{{display:flex;align-items:center;gap:14px;border-bottom:2px solid rgba(56,189,248,.45);padding-bottom:16px;margin-bottom:10px}}
.dot{{width:24px;height:24px;border-radius:50%;display:inline-block}}
.termtitle{{font-family:SansB,DevB;font-size:34px;letter-spacing:2px;color:#7DD3FC;margin-left:14px}}
.visualrow{{display:flex;align-items:center;justify-content:center;gap:44px}}
.diagram{{display:flex;align-items:center;gap:26px}}
.node{{font-family:Cond,DevCond,DevB,sans-serif;font-size:64px;color:#F8FAFC;background:rgba(37,99,235,.28);border:3px solid #38BDF8;border-radius:24px;padding:22px 34px;box-shadow:0 0 34px rgba(56,189,248,.55);max-width:460px}}
.node.hot{{background:rgba(220,38,38,.30);border-color:#F87171;box-shadow:0 0 34px rgba(239,68,68,.6)}}
.arrow{{font-size:64px;color:#FDE047;text-shadow:0 0 22px rgba(253,224,71,.8)}}
.checklist{{text-align:left;padding:10px 30px}}
.checkline{{font-family:Cond,DevCond,DevB,sans-serif;font-size:58px;color:#F8FAFC;background:rgba(37,99,235,.25);border:3px solid #38BDF8;border-radius:20px;padding:16px 28px;margin:14px 0}}
.hotline{{background:rgba(220,38,38,.28);border-color:#F87171;font-size:44px}}
.bigvisual{{display:flex;align-items:center;justify-content:center;gap:40px}}
.bigemoji{{font-size:210px}}
.banner{{font-family:Cond,DevCond,DevB,sans-serif;font-size:72px;color:#0B1120;background:#FDE047;border-radius:22px;padding:20px 36px;box-shadow:0 0 36px rgba(253,224,71,.6)}}
.hotbanner{{background:#EF4444;color:#FFF;font-size:52px}}
.codelines{{text-align:left;background:rgba(2,6,23,.85);border-radius:20px;padding:22px 36px}}
.codeline{{font-family:Consolas,monospace;font-size:52px;color:#4ADE80;margin:12px 0}}
.codeline.out{{color:#7DD3FC;font-size:44px}}
.codeline.warn{{color:#FCA5A5;font-size:44px}}
{layout}
</style></head><body>
<div id="root" data-composition-id="main" data-start="0" data-duration="{total}" data-width="{W}" data-height="{H}">
<div id="progress"></div><div id="badge"><i></i>AIVI DARKNET</div><div id="topic">{cfg['topic']}</div>
<div class="decor" id="decor1" style="width:560px;height:560px;right:-260px;top:150px"></div>
<div class="decor" id="decor2" style="width:420px;height:420px;left:-210px;bottom:90px"></div>
{''.join(html_scenes)}
<div id="footer"></div>
</div>
<script>
window.__timelines=window.__timelines||{{}};
const tl=gsap.timeline({{paused:true}});
tl.fromTo("#progress",{{scaleX:0}},{{scaleX:1,duration:{total},ease:"none"}},0);
tl.to("#decor1",{{rotate:360,duration:60,repeat:12,ease:"none"}},0);
tl.to("#decor2",{{rotate:-360,duration:45,repeat:14,ease:"none"}},0);
function slam(s,t){{tl.fromTo(s,{{y:80,opacity:0,scale:.72}},{{y:0,opacity:1,scale:1,duration:.55,ease:"back.out(1.9)"}},t);}}
function pop(s,t){{tl.fromTo(s,{{scale:.55,opacity:0}},{{scale:1,opacity:1,duration:.5,ease:"back.out(2.0)"}},t);}}
{''.join(anim)}
window.__timelines["main"]=tl;tl.seek(0);
</script></body></html>'''
    open(os.path.join(d, 'index.html'), 'w').write(doc)
    print(name, len(scenes), 'scenes html, total', total)

def stage_render(name, cfg):
    d = proj_dir(name)
    env = dict(os.environ, TMPDIR=os.path.join(STUDIO, '.tmp'), HYPERFRAMES_CACHE_DIR='/hf-cache-aivi')
    os.makedirs(env['TMPDIR'], exist_ok=True)
    r = subprocess.run(['npx', '-y', 'hyperframes@0.10.56', 'render', '--output', 'silent.mp4'],
                       cwd=d, env=env, capture_output=True, text=True, timeout=9000)
    print(r.stdout[-2000:]); print(r.stderr[-2000:])
    if r.returncode != 0 or not os.path.exists(os.path.join(d, 'silent.mp4')):
        raise SystemExit('render failed ' + name)
    print(name, 'render done', os.path.getsize(os.path.join(d, 'silent.mp4')))

def stage_mix(name, cfg):
    d = proj_dir(name)
    t = json.load(open(os.path.join(d, 'timings.json')))
    starts, total = t['starts'], t['total']
    inputs = ['-i', os.path.join(d, 'audio', 'voice.mp3'), '-stream_loop', '-1',
              '-i', os.path.join(STUDIO, 'assets/music/soft-pad-calm.mp3')]
    filters = ['[0:a]volume=1.0[voice]',
               f'[1:a]atrim=0:{total},volume=0.08,afade=t=in:d=2,afade=t=out:st={total-3}:d=3[music]']
    labels = ['[voice]', '[music]']; idx = 2
    for i, st in enumerate(starts):
        if i > 0:
            inputs += ['-i', os.path.join(STUDIO, 'assets/sfx/whoosh.mp3')]
            filters.append(f'[{idx}:a]adelay={int(st*1000)}|{int(st*1000)},volume=0.30[w{i}]')
            labels.append(f'[w{i}]'); idx += 1
        inputs += ['-i', os.path.join(STUDIO, 'assets/sfx/pop.mp3')]
        pt = int((st + 1.7) * 1000)
        filters.append(f'[{idx}:a]adelay={pt}|{pt},volume=0.35[p{i}]')
        labels.append(f'[p{i}]'); idx += 1
    filters.append(''.join(labels) + f'amix=inputs={len(labels)}:duration=first:normalize=0,alimiter=limit=0.95[aout]')
    subprocess.run(['ffmpeg', '-y', '-v', 'error'] + inputs + ['-filter_complex', ';'.join(filters),
                   '-map', '[aout]', '-t', str(total), '-c:a', 'aac', '-b:a', '160k',
                   os.path.join(d, 'audio', 'final.m4a')], check=True)
    out = os.path.join(FILES, cfg['out'] + '.mp4')
    subprocess.run(['ffmpeg', '-y', '-v', 'error', '-i', os.path.join(d, 'silent.mp4'),
                    '-i', os.path.join(d, 'audio', 'final.m4a'), '-map', '0:v', '-map', '1:a',
                    '-c:v', 'copy', '-c:a', 'copy', '-shortest', out], check=True)
    print(name, 'final', out, os.path.getsize(out))

def stage_thumb(name, cfg):
    from PIL import Image, ImageDraw, ImageFont
    import math
    d = proj_dir(name)
    land = cfg['orient'] == 'landscape'
    W, H = (1280, 720) if land else (1080, 1920)
    img = Image.new('RGB', (W, H), (2, 6, 23)); dr = ImageDraw.Draw(img, 'RGBA')
    for (cx, cy, r) in [(W - 60, 80, 250), (40, H - 60, 200)]:
        for a in range(0, 360, 12):
            x1 = cx + r * math.cos(math.radians(a)); y1 = cy + r * math.sin(math.radians(a))
            x2 = cx + r * math.cos(math.radians(a + 6)); y2 = cy + r * math.sin(math.radians(a + 6))
            dr.line([x1, y1, x2, y2], fill=(56, 189, 248), width=6)
    F = os.path.join(d, 'fonts')
    cond = lambda s: ImageFont.truetype(os.path.join(F, 'NotoSansDisplay-CondensedBold.ttf'), s)
    serif = lambda s: ImageFont.truetype(os.path.join(F, 'NotoSerifDisplay-Italic.ttf'), s)
    sansb = lambda s: ImageFont.truetype(os.path.join(F, 'NotoSans-Bold.ttf'), s)
    dr.ellipse([56, 48, 88, 80], fill=(239, 68, 68))
    dr.text((104, 44), 'AIVI DARKNET', font=sansb(36), fill=(248, 250, 252))
    if land:
        dr.text((56, 140), cfg['thumb_kick'], font=serif(56), fill=(56, 189, 248))
        y = 215
        for txt, col in cfg['thumb_lines']:
            fs = 150 if len(txt) <= 10 else 118
            dr.text((52, y), txt, font=cond(fs), fill=tuple(int(col[i:i+2], 16) for i in (1, 3, 5)))
            y += fs + 18
        card = Image.new('RGBA', (460, 520), (0, 0, 0, 0)); cd = ImageDraw.Draw(card)
        cd.rounded_rectangle([10, 10, 450, 510], radius=42, fill=(15, 23, 42, 255), outline=(56,189,248,255), width=4)
        cd.text((230, 55), cfg['thumb_emoji'], font=ImageFont.truetype('/usr/share/fonts/truetype/noto/NotoColorEmoji.ttf', 109), anchor='ma', embedded_color=True)
        cd.text((230, 215), cfg['thumb_label'], font=sansb(40), fill=(248, 250, 252), anchor='ma')
        cd.text((230, 272), cfg['thumb_sub'], font=serif(42), fill=(203, 213, 225), anchor='ma')
        cd.rounded_rectangle([60, 400, 400, 472], radius=36, fill=(239, 68, 68))
        cd.text((230, 416), cfg['thumb_pill'], font=sansb(36), fill=(255, 255, 255), anchor='ma')
        card = card.rotate(4, expand=True, resample=Image.BICUBIC)
        img.paste(card, (760, 105), card)
    else:
        dr.rounded_rectangle([64, 150, 64 + 34 * len(cfg['topic']), 228], radius=39, fill=(127, 29, 29))
        dr.text((102, 168), cfg['topic'], font=sansb(38), fill=(252, 165, 165))
        dr.text((64, 300), cfg['thumb_kick'], font=serif(82), fill=(56, 189, 248))
        y = 415
        for txt, col in cfg['thumb_lines']:
            fs = 210 if len(txt) <= 8 else 168
            dr.text((60, y), txt, font=cond(fs), fill=tuple(int(col[i:i+2], 16) for i in (1, 3, 5)))
            y += fs + 22
        card = Image.new('RGBA', (780, 620), (0, 0, 0, 0)); cd = ImageDraw.Draw(card)
        cd.rounded_rectangle([10, 10, 770, 610], radius=48, fill=(15, 23, 42, 255), outline=(56,189,248,255), width=4)
        cd.text((390, 50), cfg['thumb_emoji'], font=ImageFont.truetype('/usr/share/fonts/truetype/noto/NotoColorEmoji.ttf', 109), anchor='ma', embedded_color=True)
        cd.text((390, 250), cfg['thumb_label'], font=sansb(50), fill=(248, 250, 252), anchor='ma')
        cd.text((390, 325), cfg['thumb_sub'], font=serif(50), fill=(203, 213, 225), anchor='ma')
        cd.rounded_rectangle([140, 440, 640, 535], radius=48, fill=(239, 68, 68))
        cd.text((390, 462), cfg['thumb_pill'], font=sansb(46), fill=(255, 255, 255), anchor='ma')
        card = card.rotate(3, expand=True, resample=Image.BICUBIC)
        img.paste(card, (140, 1010), card)
        pass  # footer band removed (user lock 21 Dec)
    out = os.path.join(FILES, cfg['out'] + '-Thumbnail.jpg')
    img.save(out, quality=92)
    print(name, 'thumb', out)

def stage_frames(name, cfg):
    d = proj_dir(name)
    t = json.load(open(os.path.join(d, 'timings.json')))
    total = t['total']
    vid = os.path.join(FILES, cfg['out'] + '.mp4')
    times = [3] + [int(x) for x in range(30, int(total), 30)] + [int(total) - 3]
    for sec in times:
        subprocess.run(['ffmpeg', '-y', '-v', 'error', '-ss', str(sec), '-i', vid, '-frames:v', '1',
                        '-vf', 'scale=480:-1', os.path.join(d, 'frames', f'f{sec}.jpg')], check=True)
    # contact sheet
    frames = [os.path.join(d, 'frames', f'f{s}.jpg') for s in times]
    cols = 4
    rows = (len(frames) + cols - 1) // cols
    subprocess.run(['ffmpeg', '-y', '-v', 'error', '-i', vid, '-vf',
                    f'fps=1/30,scale=480:-1,tile={cols}x{rows}', '-frames:v', '1',
                    os.path.join(d, 'frames', 'contact.jpg')], check=True)
    print(name, 'frames', times)

STAGES = dict(data=stage_data, voice=stage_voice, build=stage_build, html=stage_html,
              render=stage_render, mix=stage_mix, thumb=stage_thumb, frames=stage_frames)

if __name__ == '__main__':
    name, stage = sys.argv[1], sys.argv[2]
    cfg = PROJECTS[name]
    if stage == 'all':
        for st in ['data', 'voice', 'build', 'html', 'render', 'mix', 'thumb', 'frames']:
            print('===', name, st, flush=True)
            STAGES[st](name, cfg)
    else:
        STAGES[stage](name, cfg)
