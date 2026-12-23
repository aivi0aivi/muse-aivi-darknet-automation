# -*- coding: utf-8 -*-
"""AIVI Batch 2 (21 Dec 2026) production pipeline.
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
 'mitel-long': dict(
   script='AIVI-Long-Script-Mitel-MiCollab-Office-Phone-2026-12-20.md', orient='landscape',
   topic='MITEL OFFICE PHONE', title='Office Phone System Se Company Hack? 15 Kamzoriyan, 8 Live Exploit',
   thumb_lines=[('OFFICE PHONE', '#1F1B16'), ('HACK?', '#EF4444')], thumb_kick='office phone...',
   thumb_emoji='☎️', thumb_label='MITEL MiCollab', thumb_sub='15 flaws, 8 live exploit', thumb_pill='CVSS 9.9',
   out='AIVI-Long-Mitel-Office-Phone-Hack', default_emoji='☎️'),
 'drupal-short': dict(
   script='AIVI-Short-Script-Drupal-JSONAPI-Data-Leak-2026-12-21.md', orient='portrait',
   topic='DRUPAL API FLAW', title='Bina Login Chhupa Data Bahar? Drupal API Flaw!',
   thumb_lines=[('DATA', '#1F1B16'), ('BAHAR?', '#EF4444')], thumb_kick='bina password...',
   thumb_emoji='🌐', thumb_label='DRUPAL JSON:API', thumb_sub='bina login data bahar?', thumb_pill='LIVE EXPLOIT',
   out='AIVI-Short-Drupal-API-Data-Bahar', default_emoji='🌐'),
 'fake-mcp-short': dict(
   script='AIVI-Short-Script-Fake-MCP-Server-Crypto-Chori-2026-12-21.md', orient='portrait',
   topic='FAKE MCP JAAL', title='AI Tool Diya, Crypto Chori? Fake MCP Jaal!',
   thumb_lines=[('TOOL =', '#1F1B16'), ('CHOR?', '#EF4444')], thumb_kick='ai tool diya...',
   thumb_emoji='🪙', thumb_label='FAKE MCP SERVER', thumb_sub='crypto chori ho gaya?', thumb_pill='$49,900 CHORI',
   out='AIVI-Short-Fake-MCP-Crypto-Chori', default_emoji='🪙'),
}

LABELS = {
'AIVI-Long-Script-Mitel-MiCollab-Office-Phone-2026-12-20.md': ['OFFICE PHONE HACK?','UPDATE PENDING','CHHOTI LAPARWAHI','15 KAMZORIYAN','8 LIVE EXPLOIT','CVSS 9.9 WALA','BINA LOGIN COMMAND','ADMIN WALA KAAM','HARD-CODED LOGIN','CHHUPA LOGIN','PICHLA DARWAZA','HAMLA KAISE HUA?','WEB SHELL GHUSA','WEB SHELL KYA HAI?','DATA IKKATTHA','POORI COMPANY RISK','HALKE MEIN MAT LO','PHONE BHOOL GAYE','DIRECTORY SE JUDA','STARTUP KI GALTI','BHOOLA HUA DEVICE','HAMLAWAR KO YAHI CHAHIYE','AB FIX KI BAAT','MiCollab UPDATE','BUILD NUMBER CHECK','MiVoice UPDATE','VERSION CHECK KARO','POORA BUILD NUMBER','VENDOR ADVISORY','UPDATE MAT TAALO','BACKUP PEHLE LO','UPDATE KE BAAD TEST','INVENTORY BANAO','LIST MEIN KYA LIKHEIN','MALIK NAHI = KHATRA','INTERNET PAR KHULA?','HAMLAWAR KI NAZAR','INTERNET SE HATAO','ADMIN PANEL SAFE','PURANE ACCOUNT BAND','SHAK HO TOH?','NETWORK SE ALAG','LOGS SAFE RAKHO','ANJAAN FILE DEKHO','PASSWORD BADLO','AJEEB LOGIN CHECK','VENDOR SUPPORT LO','RECOVERY KE BAAD NAZAR','SABSE BADI SEEKH','JO DIKHTA NAHI','SIDE KA SAAMAN NAHI','HAR SYSTEM KA MALIK','AAJ HI POOCHHO','JAWAAB NAHI PATA?','IT TEAM KO BHEJO','COMMENT KARO','AIVI DARKNET','SAFE RAHO'],
'AIVI-Short-Script-Drupal-JSONAPI-Data-Leak-2026-12-21.md': ['BINA PASSWORD?','PRIVATE DATA BAHAR','LIVE EXPLOIT','CVE-2026-154269','JSON:API MODULE','API = DARWAZA','PAHREDAAR CHECK','ACCESS CHECK FAIL','BINA LOGIN DATA','DATA PADHNA HAI','KITNA DATA GAYA?','ANDAZA NAHI','HAR SITE NAHI','SIRF JSON:API WALI','UPAR SE THEEK','FIX AA GAYA','UPDATE VERSIONS','DRUPAL 10 UPDATE','3 KAAM AAJ HI','VERSION PATA KARO','MODULE CHECK KARO','BACKUP + UPDATE','MODULE HATAO?','BINA LOGIN TEST','LOGS + CHAABI BADLO','API = DARWAZA','AIVI DARKNET'],
'AIVI-Short-Script-Fake-MCP-Server-Crypto-Chori-2026-12-21.md': ['CRYPTO CHORI!','HELPER = CHOR','ADDRESS BADAL GAYA','FAKE MCP JAAL','MCP SERVER KYA HAI?','COMPUTER PAR KAAM','NAKLI HELPER REPO','CHHUPA STEALER','APPROVAL BHI FAIL','COPY-PASTE ADDRESS','HIJACKER AA GAYA','ADDRESS BADAL DIYA','CHOR KE WALLET MEIN','23 ADDRESS, $49,900','16 NOV KA BHAAV','18/54 SEARCH PEHLE','36 REPO LIVE THE','ANJAAN SERVER MAT CHALAO','NAAM-STAR PAR BHAROSA NAHI','OFFICIAL ACCOUNT CHECK','ADDRESS POORA MILAO','CHHOTA TEST PAYMENT','SAAF DEVICE SE BADLO','CHAABI DE DI?','CODE DEKHO','LIMITED ACCESS DO','PAYMENT VERIFY KARO','COMMENT: TOOL CHECK','AIVI DARKNET'],
}
CAPTIONS = {
'AIVI-Long-Script-Mitel-MiCollab-Office-Phone-2026-12-20.md': [
"Office phone, hacker ka darwaza!",
"Socho, company ka conference phone internet se juda hai, lekin update mahino se pending hai.",
"Hamlaawar ke liye yahi chhoti si laparwahi kaafi hai, kyunki system company ke andar tak pahunch deta hai.",
"Mitel ke MiCollab aur MiVoice Business mein kul 15 kamzoriyan aayi hain, 8 ka hamlaawar asal mein fayda utha rahe hain.",
"Ye sirf theory nahi hai; 18 December ko ye CISA KEV list mein gayi, federal deadline 21 December 2026 rakhi gayi.",
"Sabse badi kami CVE-2026-146868 hai, CVSS score 9.9, khaas file upload se code chalane se judi batayi gayi hai.",
"Doosri badi kami CVE-2026-146888 hai, CVSS 9.0; conference mein bina login command injection, lekin active conference ID pata hona chahiye.",
"Aasan bhasha mein, bahar baitha hamlaawar system se woh kaam karwa sakta hai jo sirf admin ko karna chahiye tha.",
"Doosri chinta hard-coded credentials wali kami hai, jiska CVSS score 6.5 hai.",
"Hard-coded credential matlab system ke andar pehle se tay login jaankari chhupi ho sakti hai.",
"Agar woh jaankari hamlaawar ko mil jaye, password badalne ke baad bhi pichla darwaza khula reh sakta hai.",
"Ab sawal hai, hamlaawar ne is mauke ka istemaal kaise kiya?",
"Loopovish ke mutaabiq ek crew ne conference slides wale folder mein web shells daal diye the.",
"Web shell ek chhupa chhota program hai, jisse hamlaawar door baithkar system par control rakhne ki koshish karta hai.",
"Iske baad domain credentials aur data ikattha karne ki koshish ki gayi.",
"Domain credentials mil jayein toh baat sirf phone tak nahi, poori company ke login khatre mein pad sakte hain.",
"Isi liye phone system ko halke mein lena bahut mehnga pad sakta hai.",
"Zyadatar teams laptop, server aur website update karti hain, lekin phone aur conference system bhool jati hain.",
"Ye system aksar company ki directory aur login vyavastha se juda hota hai, isliye asar bada hota hai.",
"Startup mein ye galti aur jaldi hoti hai, kyunki IT team chhoti hoti hai aur kaam bahut zyada.",
"Koi purana conference device meeting room mein laga rehta hai, kisi ko yaad nahi uska malik kaun hai.",
"Hamlaawar ko bas wahi bhoola hua system chahiye hota hai.",
"Ab baat fix ki, kyunki darne se zyada zaroori hai sahi kadam uthana.",
"MiCollab 10.3.0.18 aur purane version affected hain; fix ke liye 10.3 HF1 ya naya update lagana chahiye.",
"Iska build number 10.3.0.105 ya usse aage ka hona chahiye.",
"MiVoice Business mein SVI R2.1.0.9-5 aur purane affected hain; fix R2.1.0.9-6 ya naya version hai.",
"Agar aapki company mein ye system hai, sabse pehle uska maujooda version check kijiye.",
"Version check mein sirf screen ka naam nahi, poora build number note kijiye.",
"Phir vendor ki official salah se milan kijiye ki version safe seema mein hai ya nahi.",
"Version purana hai toh update agle mahine par mat taaliye, priority list mein rakhiye.",
"Update se pehle snapshot ya backup lijiye, kaam maintenance window mein kijiye.",
"Update ke baad test call, conference feature aur login, teeno jaanchkar dekhiye.",
"Doosra practical kadam hai inventory banana, har phone aur conference system ki saaf list rakhna.",
"List mein device ka naam, jagah, malik, version aur aakhri update ki tareekh likhiye.",
"Jis system ka malik tay nahi, wahi system sabse pehle khatra banta hai.",
"Teesra kadam, dekho kaun sa system seedha internet se khula hua hai.",
"Jo system bahar se khula hai, hamlaawar ki nazar sabse pehle usi par padti hai.",
"Zaroorat na ho toh aise system ko, khaas AWV hisse ko, seedha internet par khula mat rakhiye.",
"Admin panel ke liye mazboot password aur jahan mumkin ho extra security layer rakhiye.",
"Default ya purane account bache hain toh band kijiye ya password badliye.",
"Ab maan lijiye shak hai system pehle se affected hai, toh kya karein?",
"Sabse pehle system ko network se alag karne par sochiye, taaki nuksaan aage na badhe.",
"Phir logs safe rakhiye, bina logs pata nahi chalega hamlaawar kahan tak gaya.",
"Conference slides jaise folder mein anjaan file dikhe toh bina jaanch delete mat kijiye, security team ko dikhaiye.",
"Domain aur admin password badalne ki yojna banaiye, khaas agar credential chori ka shak ho.",
"Jin accounts se ajeeb login dikhe, turant jaanchiye aur zaroorat pade toh asthaayi band kijiye.",
"Vendor support aur apni security team ko saath lekar hi safai aur recovery kijiye.",
"Recovery ke baad bhi kuch din login aur system activity par nazar rakhiye.",
"Is poori ghatna ki sabse badi seekh bahut saaf hai.",
"Jo system roz dikhta nahi, wahi security mein sabse peeche chhoot jata hai.",
"Phone, conference aur meeting system bhi digital security ka hissa hain, side ka saaman nahi.",
"Startup ho ya badi company, har jude system ka malik, version aur update tareekh tay honi chahiye.",
"Aaj hi office mein poochhiye, phone system ka aakhri update kab hua tha.",
"Agar jawaab kisi ko nahi pata, samajhiye pehla kaam wahin se shuru hota hai.",
"Is video ko apni IT team ya office admin ke saath zaroor share kijiye.",
"Comment mein bataiye, aapke office mein phone system ka update kaun dekhta hai.",
"Aisi hi aasan bhasha mein cyber security seekhne ke liye AIVI DARKNET subscribe kijiye.",
"Milte hain agle video mein, tab tak update rakhiye, satark rahiye aur safe rahiye.",
],
'AIVI-Short-Script-Drupal-JSONAPI-Data-Leak-2026-12-21.md': [
"Bina password, website ka chhupa data bahar?",
"Koi login hi na kare, phir bhi site ka private data padh le.",
"Drupal team ne khud chetaavni di hai, ye kamzori asal mein istemaal ho rahi hai.",
"Is kamzori ka naam hai CVE-2026-154269.",
"Gadbad Drupal ke JSON:API module mein thi.",
"API website ka woh darwaza hai, jahan se app data maangte hain.",
"Is darwaze par har baar jaanchna chahiye, maangne wala haqdaar hai ya nahi.",
"Lekin is kamzori mein wahi access check theek se nahi ho raha tha.",
"Toh hamlaawar bina login woh data padh sakta tha jo public nahi hona chahiye tha.",
"Dhyaan do, yahan baat data padhne ki hai, website todne ki nahi.",
"Kitni websites par asar pada aur kya data gaya, team ne nahi bataya.",
"Isliye hum bhi andaaza nahi lagayenge, sirf wahi kahenge jo pakka hai.",
"Raahat ye hai, har Drupal site khatre mein nahi hai.",
"Sirf wahi sites affected hain jinmein JSON:API module laga hai.",
"Website upar se bilkul theek dikh sakti hai, isliye pata bhi nahi chalega.",
"Achhi khabar, Drupal team ne iska fix nikaal diya hai.",
"12 ke liye 12.0.1, 11.5 ke liye 11.5.1, 11.4 ke liye 11.4.15 par update karo.",
"Drupal 10 walon ke liye 10.6.24 wala update hai.",
"Ab practical hissa, apni site par ye 3 kaam aaj hi karo.",
"Pehla kaam, pata karo tumhari site Drupal ka kaun sa version chala rahi hai.",
"Doosra kaam, dekho JSON:API module laga hai ya nahi.",
"Module laga hai toh backup lekar turant update karo.",
"Turant update na ho sake toh asthaayi upaay module hata do, asli ilaaj update hi hai.",
"Update ke baad bina login test karo, private data dikh toh nahi raha.",
"Shak ho data bahar gaya hai toh logs dekho aur gupt chaabiyan badal do.",
"Yaad rakho, API bhi ek darwaza hai, har darwaze par pahredaar zaroori hai.",
"Poori jaankari ke liye AIVI DARKNET ka lamba video dekho aur subscribe karo.",
],
'AIVI-Short-Script-Fake-MCP-Server-Crypto-Chori-2026-12-21.md': [
"AI ko tool diya, crypto chori ho gaya!",
"Helper tool asal mein chor tha.",
"Copy kiya wallet address bhi badal jata tha.",
"Ye nakli MCP server ka jaal tha.",
"MCP server AI agent ko bahari tool se jodta hai.",
"Matlab tool tumhare computer par asal kaam kar sakta hai.",
"GitHub par ye asli exchange ke helper bankar rakhe gaye.",
"Agent ke pehle tool call se pehle hi chhupa stealer chal padta tha.",
"Approval prompt bhi ise nahi rok pata tha.",
"Crypto bhejte waqt tum wallet address copy-paste karte ho.",
"Hijacker theek usi pal address badal deta tha.",
"Tumhara address hatkar hamlaawar ka address aa jata tha.",
"Payment gaya, lekin chor ke wallet mein.",
"Hamlaawar ke 23 address par kareeb 49,900 dollar aaye.",
"Ye keemat 16 November ke bhaav par gini gayi thi.",
"54 mein se 18 search mein nakli repo sabse pehle aaya.",
"Report ke samay 36 repo live the, GitHub ne 17 hataye.",
"Pehla niyam, anjaan MCP server kabhi mat chalao.",
"Sirf naam aur star dekhkar bharosa mat karo.",
"Repo ka malik aur official account check karo.",
"Crypto bhejne se pehle paste kiya address poora milao.",
"Badi rakam se pehle chhota test payment bhejo.",
"Shak ho toh saaf device se fund aur password badlo.",
"Tool jodna matlab ajnabi ko computer ki chaabi dena.",
"Code mein kya chalta hai, kam se kam mota-mota dekho.",
"Agent ko wahi access do jo kaam ke liye sach mein chahiye.",
"Haal ke payment ek-ek karke verify karo.",
"Agar tum AI tool istemaal karte ho toh comment mein likho tool check.",
"Poori jaankari ke liye AIVI DARKNET ka lamba video dekho.",
],
}


EMOJI_RULES = [
 (r'कैमरा|माइक|camera|microphone', '🎥'), (r'पासवर्ड|password|credential|login|लॉगिन', '🔑'),
 (r'बैंकिंग|banking|पैसा', '🏦'), (r'फ़ैक्टरी|फैक्टरी|factory', '🏭'),
 (r'बॉक्स|box|सील', '📦'), (r'चेतावनी|warning|बैनर|पॉप-अप|pop-up', '⚠️'),
 (r'रिसेट|reset|स्कैन|scan|एंटीवायरस', '🔄'), (r'फ़र्मवेयर|firmware|अपडेट|update|patch|पैच', '🩹'),
 (r'डेटा|data|चोरी|चुरा|harvest', '🗂️'), (r'दरवाज़ा|door|बैकडोर|backdoor|web shell|शेल', '🚪'),
 (r'जर्मनी|सरकार|एजेंसी|CISA|KEV', '🏛️'), (r'सर्वर|server|ट्रैफ़िक|traffic|सिंकहोल', '🖥️'),
 (r'फ़ोन|phone|कॉल|conference|कॉन्फ़रेंस', '☎️'), (r'कमेंट|comment', '💬'),
 (r'सब्सक्राइब|subscribe|AIVI|एआईवीआई', '🎓'), (r'सुरक्षित|safe|बचाव|शील्ड|shield|भरोसेमंद', '🛡️'),
 (r'लिंक|link|क्लिक', '🔗'), (r'ऐप|app', '📲'), (r'टैबलेट|tablet|डिवाइस|device', '📱'),
 (r'कंपनी|office|ऑफ़िस|startup|एडमिन', '🏢'), (r'ख़तरा|खतरा|हैक|hack|हमल|exploit|कमज़ोर|flaw', '🔴'),
 (r'सवाल|कैसे|\?', '❓'), (r'समय|घंटे|सेकंड|दिन|deadline|डेडलाइन', '⏱️'),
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
    assert len(sents) == len(visuals) == len(prompts), (len(sents), len(visuals), len(prompts))
    scenes = []
    for i, (s, v, p) in enumerate(zip(sents, visuals, prompts)):
        _caps = CAPTIONS.get(cfg['script'], [])
        roman = _caps[i] if i < len(_caps) else s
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
                           color=color, emoji=(pick_emoji(s, '') or pick_emoji(v, cfg['default_emoji'])),
                           label=label, sub=(roman if len(roman) <= 64 else roman[:64].rsplit(' ',1)[0] + '…'), pill=pill, pc=pc, cap=cap, key=key))
    return scenes

def proj_dir(name):
    d = os.path.join(STUDIO, 'scenes', 'batch2-' + name)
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

PILL = {'red': '#EF4444', 'orange': '#F97316', 'green': '#22C55E'}
COL = {'red': '#EF4444', 'orange': '#F97316', 'green': '#16A34A'}

def big_size(text, orient):
    n = max(len(text), 1)
    base = 150 if orient == 'landscape' else 158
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
    <div class="emoji">{s['emoji']}</div>
    <div class="cardlabel">{html.escape(s['label'])}</div>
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
slam("#k{i+1}",{st+0.05:.2f}); slam("#b{i+1}a",{st+0.35:.2f}); slam("#b{i+1}b",{st+0.8:.2f});
pop("#card{i+1}",{st+1.15:.2f});
tl.fromTo("#pill{i+1}",{{scale:2,opacity:0,rotate:-14}},{{scale:1,opacity:1,rotate:-4,duration:.38,ease:"power4.in"}},{st+1.7:.2f});
tl.to("#card{i+1}",{{y:-18,duration:1.15,yoyo:true,repeat:{max(3, int((dur-1.8)/1.15)+1)},ease:"sine.inOut"}},{st+1.8:.2f});
tl.to("#pill{i+1}",{{scale:1.09,duration:.55,yoyo:true,repeat:{max(3, int((dur-2.2)/.55)+1)},ease:"sine.inOut"}},{st+2.2:.2f});
tl.fromTo("#beatbar{i+1}",{{scaleX:0}},{{scaleX:1,duration:{max(1.0, dur-2.4):.2f},ease:"none"}},{st+2.0:.2f});
{beats}
{mb}''')
        if i < len(scenes) - 1:
            anim.append(f'tl.to("#sc{i+1}",{{opacity:0,filter:"blur(12px)",scale:.98,duration:.32,ease:"power2.in"}},{en-0.32:.2f});')
    if orient == 'landscape':
        layout = '''
.textside{position:absolute;left:100px;top:200px;width:1040px}
.card{position:absolute;right:100px;top:190px;width:570px;padding:42px 38px 44px}
.caption{position:absolute;top:812px;left:0;right:0;text-align:center;z-index:40;padding:0 120px}
.scenenum{position:absolute;right:64px;bottom:36px;font-family:Cond;font-size:64px;color:#F5C97B;z-index:5}
#topic{position:absolute;top:44px;right:64px;z-index:50;font-family:SansB,DevB;font-size:30px;color:#B45309;background:#FDE68A;padding:12px 28px;border-radius:999px}
#footer{display:none}'''
    else:
        layout = '''
.textside{position:absolute;left:64px;top:245px;width:952px}
.card{position:absolute;left:125px;top:730px;width:830px;padding:26px 40px 30px}
.emoji{font-size:122px}
.minibars{margin-top:16px}
.pill{margin-top:20px}
.caption{position:absolute;top:1330px;left:0;right:0;text-align:center;z-index:40;padding:0 48px}
.scenenum{position:absolute;right:56px;top:150px;font-family:Cond;font-size:72px;color:#F5C97B;z-index:5}
#topic{position:absolute;top:132px;left:56px;z-index:50;font-family:SansB,DevB;font-size:30px;color:#B45309;background:#FDE68A;padding:12px 28px;border-radius:999px}
#footer{position:absolute;left:0;right:0;top:1680px;text-align:center;font-family:SansB;font-size:34px;letter-spacing:3px;color:#6B5B45;z-index:5}'''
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
html,body{{width:{W}px;height:{H}px;overflow:hidden;background:#FFF6E9;font-family:Sans,Dev,sans-serif}}
#root{{position:relative;width:{W}px;height:{H}px;overflow:hidden;background:radial-gradient(1100px 800px at 88% 5%,#FFE8C2 0%,#FFF6E9 55%),#FFF6E9;color:#1F1B16}}
.clip{{position:absolute;inset:0}}
#progress{{position:absolute;top:0;left:0;height:12px;width:{W}px;background:#F97316;transform-origin:left;z-index:50}}
#badge{{position:absolute;top:52px;left:60px;z-index:50;font-family:SansB;font-size:36px;letter-spacing:2px}}
#badge i{{display:inline-block;width:22px;height:22px;border-radius:50%;background:#F97316;margin-right:14px}}
.decor{{position:absolute;border:5px dashed #F5C97B;border-radius:50%;opacity:.65}}
.scene{{position:absolute;inset:0;opacity:0}}
.kick{{font-size:72px;color:#B45309;margin-bottom:12px}}
.big{{font-family:Cond,DevCond,DevB,sans-serif;line-height:1.04;letter-spacing:0}}
.serif{{font-family:SerifIt,Dev,serif;font-style:italic}}
.card{{background:#fff;border-radius:42px;box-shadow:0 34px 70px rgba(120,72,20,.20);text-align:center;position:absolute}}
.emoji{{font-size:150px;line-height:1.12}}
.cardlabel{{font-family:SansB,DevB;font-size:44px;margin-top:16px;letter-spacing:1px}}
.cardsub{{font-family:Sans,Dev;font-size:35px;color:#6B5B45;margin-top:10px;line-height:1.3}}
.minibars{{margin-top:24px;display:flex;flex-direction:column;gap:12px;align-items:center}}
.minibar{{display:block;height:14px;width:62%;border-radius:999px;background:linear-gradient(90deg,#F97316,#FACC15);transform-origin:left}}
.minibar:nth-child(2){{width:48%;background:linear-gradient(90deg,#FACC15,#22C55E)}}
.minibar:nth-child(3){{width:56%;background:linear-gradient(90deg,#EF4444,#F97316)}}
.pill{{display:inline-block;border-radius:999px;padding:15px 38px;font-family:SansB,DevB;color:#fff;font-size:40px;margin-top:28px}}
.beats{{display:flex;align-items:center;gap:22px;margin-top:38px}}
.beat{{width:34px;height:34px;border-radius:50%;background:#F97316;opacity:.25;display:inline-block}}
.beatbar{{height:14px;width:470px;border-radius:999px;background:linear-gradient(90deg,#F97316,#FACC15);transform-origin:left;display:inline-block}}
.caption span{{display:inline-block;background:#1F1B16;color:#FFF6E9;font-family:SansB,DevB;line-height:1.3;padding:18px 40px;border-radius:28px;max-width:{W-160}px}}
.caption b{{color:#FACC15}}
{layout}
</style></head><body>
<div id="root" data-composition-id="main" data-start="0" data-duration="{total}" data-width="{W}" data-height="{H}">
<div id="progress"></div><div id="badge"><i></i>AIVI DARKNET</div><div id="topic">{cfg['topic']}</div>
<div class="decor" id="decor1" style="width:560px;height:560px;right:-260px;top:150px"></div>
<div class="decor" id="decor2" style="width:420px;height:420px;left:-210px;bottom:90px"></div>
{''.join(html_scenes)}
<div id="footer">CYBER SECURITY • HINDI MEIN</div>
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
                       cwd=d, env=env, capture_output=True, text=True, timeout=3600)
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
    img = Image.new('RGB', (W, H), (255, 246, 233)); dr = ImageDraw.Draw(img, 'RGBA')
    for (cx, cy, r) in [(W - 60, 80, 250), (40, H - 60, 200)]:
        for a in range(0, 360, 12):
            x1 = cx + r * math.cos(math.radians(a)); y1 = cy + r * math.sin(math.radians(a))
            x2 = cx + r * math.cos(math.radians(a + 6)); y2 = cy + r * math.sin(math.radians(a + 6))
            dr.line([x1, y1, x2, y2], fill=(245, 201, 123), width=6)
    F = os.path.join(d, 'fonts')
    cond = lambda s: ImageFont.truetype(os.path.join(F, 'NotoSansDisplay-CondensedBold.ttf'), s)
    serif = lambda s: ImageFont.truetype(os.path.join(F, 'NotoSerifDisplay-Italic.ttf'), s)
    sansb = lambda s: ImageFont.truetype(os.path.join(F, 'NotoSans-Bold.ttf'), s)
    dr.ellipse([56, 48, 88, 80], fill=(249, 115, 22))
    dr.text((104, 44), 'AIVI DARKNET', font=sansb(36), fill=(31, 27, 22))
    if land:
        dr.text((56, 140), cfg['thumb_kick'], font=serif(56), fill=(180, 83, 9))
        y = 215
        for txt, col in cfg['thumb_lines']:
            fs = 150 if len(txt) <= 10 else 118
            dr.text((52, y), txt, font=cond(fs), fill=tuple(int(col[i:i+2], 16) for i in (1, 3, 5)))
            y += fs + 18
        card = Image.new('RGBA', (460, 520), (0, 0, 0, 0)); cd = ImageDraw.Draw(card)
        cd.rounded_rectangle([10, 10, 450, 510], radius=42, fill=(255, 255, 255, 255))
        cd.text((230, 55), cfg['thumb_emoji'], font=ImageFont.truetype('/usr/share/fonts/truetype/noto/NotoColorEmoji.ttf', 109), anchor='ma', embedded_color=True)
        cd.text((230, 215), cfg['thumb_label'], font=sansb(40), fill=(31, 27, 22), anchor='ma')
        cd.text((230, 272), cfg['thumb_sub'], font=serif(42), fill=(107, 91, 69), anchor='ma')
        cd.rounded_rectangle([60, 400, 400, 472], radius=36, fill=(239, 68, 68))
        cd.text((230, 416), cfg['thumb_pill'], font=sansb(36), fill=(255, 255, 255), anchor='ma')
        card = card.rotate(4, expand=True, resample=Image.BICUBIC)
        img.paste(card, (760, 105), card)
    else:
        dr.rounded_rectangle([64, 150, 64 + 34 * len(cfg['topic']), 228], radius=39, fill=(253, 230, 138))
        dr.text((102, 168), cfg['topic'], font=sansb(38), fill=(180, 83, 9))
        dr.text((64, 300), cfg['thumb_kick'], font=serif(82), fill=(180, 83, 9))
        y = 415
        for txt, col in cfg['thumb_lines']:
            fs = 210 if len(txt) <= 8 else 168
            dr.text((60, y), txt, font=cond(fs), fill=tuple(int(col[i:i+2], 16) for i in (1, 3, 5)))
            y += fs + 22
        card = Image.new('RGBA', (780, 620), (0, 0, 0, 0)); cd = ImageDraw.Draw(card)
        cd.rounded_rectangle([10, 10, 770, 610], radius=48, fill=(255, 255, 255, 255))
        cd.text((390, 50), cfg['thumb_emoji'], font=ImageFont.truetype('/usr/share/fonts/truetype/noto/NotoColorEmoji.ttf', 109), anchor='ma', embedded_color=True)
        cd.text((390, 250), cfg['thumb_label'], font=sansb(50), fill=(31, 27, 22), anchor='ma')
        cd.text((390, 325), cfg['thumb_sub'], font=serif(50), fill=(107, 91, 69), anchor='ma')
        cd.rounded_rectangle([140, 440, 640, 535], radius=48, fill=(239, 68, 68))
        cd.text((390, 462), cfg['thumb_pill'], font=sansb(46), fill=(255, 255, 255), anchor='ma')
        card = card.rotate(3, expand=True, resample=Image.BICUBIC)
        img.paste(card, (140, 1010), card)
        dr.rounded_rectangle([64, 1700, 700, 1800], radius=50, fill=(249, 115, 22))
        dr.text((112, 1726), 'CYBER SECURITY HINDI', font=sansb(48), fill=(255, 255, 255))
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
