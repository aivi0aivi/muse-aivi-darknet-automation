# -*- coding: utf-8 -*-
"""Apple iPhone Zero-Day Fix Short (Style 1 Cream, 1080x1920, 28 scene).
Script: goals files/AIVI-Short-Script-Apple-iPhone-Zero-Day-Fix-2026-12-22.md
Cream engine pattern from v4_build.py (helpers imported), graphics are this file's own.
Voice 1 FINAL, never a footer, subtitle in the 65-72% band with the key word yellow."""
import concurrent.futures, html as H, json, os, subprocess, sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from v4_build import (E, card, pill, emoji, phone, bubble, meter, checklist,
                      backdrop, dots, anim_js, CSS, INK, OR, AM, RD, GN, BL, SK, PU, PK, TE)

STUDIO = os.path.expanduser('~/workspace/faceless-reel-studio')
DIR = os.path.join(STUDIO, 'scenes', 'apple-iphone-zeroday-short')
GOAL_FILES = os.path.expanduser('~/workspace/goals/startups-ke-liye-cyber-security-business/files')
VOICE = 'avocado_v2:vdc_31875_hi_in_0c994afa'
TOPIC = 'ZERO-DAY FIX'

# (sentence Devanagari TTS, subtitle Hinglish **key**, title, visual note)
SCENES = [
 ("आईफोन है? अपडेट आज ही कर लो, ऐपल ने ज़ीरो-डे वाला फिक्स निकाला है!",
  "iPhone hai? **Update** aaj hi kar lo, Apple ne zero-day wala fix nikala hai!",
  "UPDATE AAJ HI!", "Bada iPhone, UPDATE button dabta-chamakta, ZERO-DAY FIX badge pop, tick stamp."),
 ("ये खबर हर आईफोन वाले के काम की है, इसलिए दो मिनट ध्यान से सुनो।",
  "Ye khabar har **iPhone** wale ke kaam ki hai, isliye do minute dhyaan se suno.",
  "HAR iPHONE WALA", "Teen iPhone line mein, beech wala bada spotlight ring ke saath, side wale dim."),
 ("ऐपल ने आईओएस का नया अपडेट निकाला है, वर्शन सत्ताईस पॉइंट तीन पॉइंट एक।",
  "Apple ne iOS ka naya update nikala hai, version **27.3.1**.",
  "NAYA UPDATE", "27.3.1 bada kinetic number slam, peeche iPhone outline dim."),
 ("आईपैड वालों के लिए भी यही फिक्स आईपैडओएस सत्ताईस पॉइंट तीन पॉइंट एक में आया है।",
  "iPad walon ke liye bhi yahi fix **iPadOS 27.3.1** mein aaya hai.",
  "iPAD BHI", "Bada iPad frame, screen par 27.3.1 badge chamakta stamp."),
 ("खामी का नाम है सीवीई दो हज़ार छब्बीस एक चार पाँच चार पाँच नौ।",
  "Khami ka naam hai **CVE-2026-145459**.",
  "KHAMI KA NAAM", "Bada CVE card kinetic pop, laal warning dot pulse."),
 ("इसका स्कोर दस में से सात है, मतलब खामी हल्की नहीं है।",
  "Iska score **7.0** hai, matlab khami halki nahi hai.",
  "SCORE 7.0", "Counter 0 se 7.0, score meter 70% bharta orange-laal zone tak."),
 ("ये खामी मोबाइल बैकअप वाले हिस्से में थी।",
  "Ye khami **MobileBackup** wale hisse mein thi.",
  "MOBILE BACKUP", "iPhone ke paas bada backup folder card slide-in, laal nishan pill."),
 ("ख़ास तरीक़े से बनाई गई डेटाबेस फ़ाइल प्रोसेस होने पर ग़लत कोड चल सकता था।",
  "Khaas banayi gayi **database file** process hone par galat code chal sakta tha.",
  "GALAT CODE", "Database file card phone ki taraf travel, laal code lakeerein draw."),
 ("आसान भाषा में, फ़ाइल के बहाने फ़ोन के अंदर हुक्म चलने का रास्ता बन सकता था।",
  "Aasan bhasha mein, file ke bahane phone ke andar **hukm** chalne ka raasta ban sakta tha.",
  "ANDAR KA RAASTA", "File darwaza khulta, neeche dashed raasta draw, dot travel."),
 ("अब सबसे ज़रूरी बात, हर आईफोन हैक नहीं हुआ है।",
  "Ab sabse zaroori baat, **har iPhone hack nahi** hua hai.",
  "HAR iPHONE NAHI", "Bade iPhone par bada green tick stamp, side phone dim."),
 ("ऐपल के मुताबिक़ ये खामी कुछ ख़ास चुने हुए लोगों के ख़िलाफ़ इस्तेमाल हुई हो सकती है।",
  "Apple ke mutabik ye khami kuch **khaas chune hue logo** ke khilaf istemal hui ho sakti hai.",
  "KHAAS LOG", "Phone bheed mein ek par spotlight ring shrink, baaki dim."),
 ("वो भी बहुत ही पेचीदा हमले में, और पुराने वर्शन पर।",
  "Wo bhi bahut hi **pechida hamle** mein, aur purane version par.",
  "PECHIDA HAMLA", "Uljhi taaron ke ghumte ghare, purana version pill dim."),
 ("हमले की पूरी जानकारी ऐपल ने नहीं दी है, इसलिए अंदाज़ा नहीं लगाएँगे।",
  "Hamle ki poori jaankari Apple ne **nahi di** hai, isliye andaza nahi lagayenge.",
  "JAANKARI NAHI", "Band lifafa card, sawal nishan bounce."),
 ("डरने की बात नहीं है, काम की बात सिर्फ़ अपडेट है।",
  "Darne ki baat nahi hai, kaam ki baat sirf **update** hai.",
  "SIRF UPDATE", "Laal rang ghata, bada update teer uthta, tick stamp."),
 ("साथ में दो और खामियाँ भी ठीक हुई हैं, एक प्राइवेट रिले से जुड़ी, एक सर्टिफिकेट से।",
  "Saath mein do aur khamiyan bhi theek hui hain, ek **Private Relay**, ek certificate se judi.",
  "DO AUR FIX", "Private Relay + Certificate card dono taraf, beech bada tick."),
 ("पुराना आईफोन है तो भी चिंता मत करो, पुराने वर्शन के अपडेट भी आए हैं।",
  "Purana iPhone hai toh bhi chinta mat karo, **purane version** ke update bhi aaye hain.",
  "PURANA BHI", "Purana iPhone card bada, UPDATE badge stamp lagta."),
 ("जैसे आईओएस अठारह पॉइंट सात पॉइंट तेरह वाला अपडेट भी आया है।",
  "Jaise **iOS 18.7.13** wala update bhi aaya hai.",
  "YE BHI AAYA", "18.7.13 bada number slam, neeche meter bharta."),
 ("अब प्रैक्टिकल बात, अपडेट चेक कैसे करें।",
  "Ab practical baat, **update check** kaise karein.",
  "UPDATE CHECK", "Bada settings gear ghumta, ring expand."),
 ("सेटिंग्स खोलो, फिर जनरल में जाओ।",
  "**Settings** kholo, phir General mein jao.",
  "SETTINGS KHOLO", "Settings screen, General row par highlight ghaira shrink."),
 ("वहाँ सॉफ़्टवेयर अपडेट पर टैप करो।",
  "Wahan **Software Update** par tap karo.",
  "TAP KARO", "Software Update button bada pulse, tap ripple, cursor travel."),
 ("नया अपडेट दिखे तो डाउनलोड करके इंस्टॉल कर लो।",
  "Naya update dikhe toh **download** karke install kar lo.",
  "INSTALL KARO", "Download meter 100% bharta, counter %, tick stamp."),
 ("अपडेट से पहले बैकअप ले लो, ताकि फ़ोटो और डेटा सुरक्षित रहे।",
  "Update se pehle **backup** le lo, taaki photo aur data surakshit rahe.",
  "PEHLE BACKUP", "Photo/file icon cloud backup dabbe mein travel."),
 ("फ़ोन चार्ज पर लगाकर और वाई-फ़ाई से जोड़कर अपडेट करो।",
  "Phone **charge** par lagakar aur Wi-Fi se jodkar update karo.",
  "CHARGE + WI-FI", "Battery meter bharta, Wi-Fi chamakta, plug bounce."),
 ("ऑटो अपडेट ऑन कर दो, ताकि अगला फिक्स खुद आ जाए।",
  "**Auto-update on** kar do, taaki agla fix khud aa jaye.",
  "AUTO ON", "Bada toggle knob travel karke ON, calendar tick card."),
 ("घर में माँ-पापा का आईफोन है तो उनका भी अपडेट चेक कर दो।",
  "Ghar mein maa-papa ka iPhone hai toh unka bhi **update check** kar do.",
  "UNKA BHI", "Maa-Papa ke do phone, dono par tick stamp."),
 ("सीख यही है, अपडेट टालना ही सबसे बड़ी खामी बन जाता है।",
  "Seekh yahi hai, **update taalna** hi sabse badi khami ban jata hai.",
  "SEEKH", "Taala hua calendar flip, peeche update teer uthta."),
 ("ऐसे ही आसान साइबर सुरक्षा के लिए चैनल को फ़ॉलो करो, लंबे वीडियो मुख्य चैनल पर मिलेंगे।",
  "Aise hi aasan cyber security ke liye channel ko **follow** karo, lambe video main channel par milenge.",
  "FOLLOW KARO", "Follow button dabta pulse, bell ring, lambe video frame rise."),
 ("आज ही अपडेट करो, सुरक्षित रहो, फिर मिलते हैं।",
  "Aaj hi **update** karo, surakshit raho, phir milte hain.",
  "SURAKSHIT RAHO", "Bada iPhone tick chamakta, shield pulse, haath wave."),
]

KINDS = ['ap-update-button-phone','ap-teen-phone-spotlight','ap-version-slam-2731',
 'ap-ipad-badge','ap-cve-card','ap-score-meter-counter','ap-backup-folder',
 'ap-database-file-travel','ap-file-darwaza-raasta','ap-har-iphone-tick',
 'ap-khaas-spotlight-bheed','ap-pechida-guthhi','ap-band-lifafa','ap-sirf-update-teer',
 'ap-do-badge-tick','ap-purana-badge','ap-purana-version-meter','ap-gear-check',
 'ap-settings-general','ap-software-update-tap','ap-download-bar-counter',
 'ap-backup-cloud-travel','ap-charge-wifi-meter','ap-auto-toggle','ap-maa-papa-phone',
 'ap-calendar-taalna','ap-follow-button','ap-surakshit-phone']

def cap_html(sub):
    out, parts = '', sub.split('**')
    for i, p in enumerate(parts):
        out += f'<b>{H.escape(p)}</b>' if i % 2 else H.escape(p)
    return out

def stage_prep():
    os.makedirs(os.path.join(DIR, 'audio'), exist_ok=True)
    scenes = [{'sentence': s, 'subtitle': sub.replace('**', ''), 'cap': cap_html(sub),
               'title': t, 'visual': v, 'obj': 'auto', 'kind': k}
              for (s, sub, t, v), k in zip(SCENES, KINDS)]
    json.dump(scenes, open(os.path.join(DIR, 'scenes.json'), 'w'), ensure_ascii=False, indent=1)
    json.dump(KINDS, open(os.path.join(DIR, 'kinds.json'), 'w'), indent=1)
    json.dump({'style': 'cream',
               'wajah': 'update-awareness for everyday iPhone users — Style 1 Cream Premium Motion Graphics per the 3-style rule'},
              open(os.path.join(DIR, 'style.json'), 'w'), ensure_ascii=False)
    print('prep ok', len(scenes), 'scenes')

def stage_voice():
    scenes = json.load(open(os.path.join(DIR, 'scenes.json')))
    def one(i):
        out = os.path.join(DIR, 'audio', f's{i+1:02d}.mp3')
        if os.path.exists(out) and os.path.getsize(out) > 5000:
            return i, 'cached'
        for _ in range(3):
            r = subprocess.run(['/opt/hatch/bin/tts', 'speak', '--voice', VOICE, '--language', 'hi',
                                '--speed', '95', '--output', out, '--text-stdin'],
                               input=scenes[i]['sentence'].encode(), capture_output=True, timeout=240)
            if r.returncode == 0 and os.path.exists(out) and os.path.getsize(out) > 5000:
                return i, 'ok'
        return i, 'FAIL ' + (r.stdout + r.stderr).decode(errors='ignore')[-300:]
    fails = []
    with concurrent.futures.ThreadPoolExecutor(max_workers=7) as ex:
        for i, st in ex.map(one, range(len(scenes))):
            print('voice', i + 1, st, flush=True)
            if st.startswith('FAIL'):
                fails.append(i + 1)
    if fails:
        raise SystemExit(f'TTS FAIL scenes {fails}')
    durs = []
    for i in range(len(scenes)):
        r = subprocess.run(['ffprobe', '-v', 'error', '-show_entries', 'format=duration',
                            '-of', 'csv=p=0', os.path.join(DIR, 'audio', f's{i+1:02d}.mp3')],
                           capture_output=True, text=True)
        durs.append(float(r.stdout.strip()))
    json.dump(durs, open(os.path.join(DIR, 'audio', 'durs.json'), 'w'))
    print('voice total', round(sum(durs), 1), 's')

def stage_audio():
    durs = json.load(open(os.path.join(DIR, 'audio', 'durs.json')))
    GAP = 0.38
    starts, t = [], 0.0
    for du in durs:
        starts.append(round(t, 2)); t += du + GAP
    total = round(t - GAP + 1.2, 2)
    ends = [round(starts[i + 1], 2) if i + 1 < len(starts) else total for i in range(len(starts))]
    json.dump({'starts': starts, 'ends': ends, 'total': total, 'durs': durs},
              open(os.path.join(DIR, 'timings.json'), 'w'))
    n = len(durs)
    inputs, filters, labels = [], [], []
    for i in range(n):
        inputs += ['-i', os.path.join(DIR, 'audio', f's{i+1:02d}.mp3')]
        filters.append(f'[{i}:a]aresample=44100,apad=pad_dur={GAP}[a{i}]')
        labels.append(f'[a{i}]')
    # soft music + pop SFX on key scenes
    music_i = n
    inputs += ['-stream_loop', '-1', '-i', os.path.join(STUDIO, 'assets/music/soft-pad-calm.mp3')]
    filters.append(f'[{music_i}:a]aresample=44100,volume=0.055,afade=t=in:d=1.5,'
                   f'afade=t=out:st={total-2.5:.2f}:d=2.5[music]')
    pop_scenes = [0, 2, 4, 5, 9, 17, 20, 23, 27]
    sfx_labels = []
    for j, si in enumerate(pop_scenes):
        idx = n + 1 + j
        inputs += ['-i', os.path.join(STUDIO, 'assets/sfx/pop.mp3')]
        delay = int(starts[si] * 1000) + 120
        filters.append(f'[{idx}:a]aresample=44100,volume=0.20,adelay={delay}|{delay}[sfx{j}]')
        sfx_labels.append(f'[sfx{j}]')
    filters.append(''.join(labels) + f'concat=n={n}:v=0:a=1,apad=pad_dur=1.2[voice]')
    mix_in = '[voice][music]' + ''.join(sfx_labels)
    filters.append(f'{mix_in}amix=inputs={2+len(sfx_labels)}:duration=first:normalize=0,'
                   f'loudnorm=I=-16:TP=-1.5:LRA=11[out]')
    subprocess.run(['ffmpeg', '-y', '-v', 'error'] + inputs +
                   ['-filter_complex', ';'.join(filters), '-map', '[out]', '-t', str(total),
                    '-c:a', 'aac', '-b:a', '160k', os.path.join(DIR, 'final.m4a')], check=True)
    print('audio total', total, 's =', round(total / 60, 2), 'min')

# ---------------- 28 scene graphics ----------------
def apple_scenes():
    S = []
    # 1 big iPhone + UPDATE button pressing + badge
    S.append([phone(300, 10, 400, 640, [('slideL', 0.08, {})], 3, 'iOS Update'),
        emoji(445, 155, 120, 110, '⬆️', [('pop', 0.5, {}), ('bounce', 1.2, {'d': 0.6, 'y': 20})], 8),
        pill(355, 330, 290, 'UPDATE', GN, 52, [('pop', 0.8, {}), ('pulse', 1.5, {})]),
        pill(640, 185, 335, 'ZERO-DAY FIX', RD, 38, [('stamp', 1.1, {'r': 6}), ('pulse', 1.8, {})]),
        emoji(725, 470, 130, 125, '✅', [('stamp', 1.7, {}), ('bounce', 2.4, {'d': 0.7, 'y': 24})], 8),
        pill(60, 430, 220, 'aaj hi!', OR, 42, [('stamp', 2.0, {}), ('pulse', 2.7, {})])])
    # 2 three phones, big spotlight in the middle
    S.append([phone(40, 150, 240, 460, [('slideL', 0.15, {}), ('dim', 1.2, {})], 3),
        phone(720, 150, 240, 460, [('slideR', 0.3, {}), ('dim', 1.2, {})], 3),
        phone(330, 30, 340, 620, [('pop', 0.45, {})], 5, 'iPhone'),
        E(295, 0, 410, 410, '', 'ringc', f'border:11px dashed {OR}', [('shrink', 0.9, {'to': 0.86, 'd': 2.2})], 7),
        pill(320, 685, 360, 'sab ke kaam ki', OR, 40, [('stamp', 1.8, {}), ('pulse', 2.5, {})])])
    # 3 version 27.3.1 slam
    S.append([phone(320, 60, 360, 600, [('pop', 0.1, {}), ('dim', 0.7, {})], 3),
        E(90, 210, 820, 260, '27.3.1', 'big', f'font-size:245px;color:{RD}', [('stamp', 0.35, {}), ('grow', 1.1, {'to': 1.07, 'd': 2.2})], 7),
        pill(300, 560, 400, 'iOS naya version', BL, 40, [('pop', 1.2, {}), ('pulse', 1.9, {})])])
    # 4 iPad badge
    S.append([E(110, 90, 780, 520, '<div class="screen"></div>', 'phone', '', [('rise', 0.12, {})], 3),
        emoji(440, 150, 130, 120, '🍎', [('pop', 0.6, {}), ('floaty', 1.3, {'d': 1.3, 'y': 12})], 7),
        pill(335, 330, 330, '27.3.1', GN, 60, [('stamp', 1.0, {}), ('pulse', 1.8, {})]),
        pill(320, 660, 360, 'iPadOS fix bhi', TE, 40, [('stamp', 1.9, {}), ('pulse', 2.6, {})])])
    # 5 CVE card
    S.append([card(140, 110, 720, 420, '⚠️', 'CVE-2026-145459', 'khami ka naam', RD, 170, 58,
                   [('pop', 0.15, {}), ('shake', 1.6, {})]),
        E(805, 60, 46, 46, '', 'dot', f'background:{RD}', [('pulse', 0.8, {})], 9),
        pill(320, 600, 360, 'zero-day khami', RD, 42, [('stamp', 1.8, {}), ('pulse', 2.5, {})])])
    # 6 score meter + counter
    S.append([E(350, 40, 300, 240, '0', 'big', f'font-size:225px;color:{OR}',
                [('pop', 0.2, {}), ('counter', 0.5, {'from': 0, 'to': 7, 'suffix': '.0'})], 7),
        pill(680, 110, 270, '10 mein se', AM, 38, [('stamp', 0.9, {}), ('pulse', 1.6, {})])] +
        meter(110, 360, 780, 0.7, RD, 'score — khami ka level') +
        [pill(270, 600, 460, 'halki khami nahi', RD, 40, [('stamp', 2.0, {}), ('pulse', 2.7, {})])])
    # 7 MobileBackup folder
    S.append([phone(60, 60, 340, 600, [('slideL', 0.12, {})], 3, 'iPhone'),
        E(405, 340, 70, 9, '', 'line dashr', '', [('draw', 0.9, {})], 4),
        card(475, 120, 450, 400, '📁', 'MobileBackup', 'backup wala hissa', AM, 190, 46,
             [('slideR', 0.45, {}), ('floaty', 1.2, {'d': 1.4, 'y': 13})]),
        pill(530, 585, 340, 'yahi hissa tha', RD, 40, [('stamp', 1.8, {}), ('pulse', 2.5, {})])])
    # 8 database file travel + code lines
    S.append([phone(650, 60, 320, 600, [('slideR', 0.15, {})], 3),
        card(50, 150, 360, 400, '🗄️', 'database file', 'khaas banayi gayi', PU, 170, 42,
             [('pop', 0.3, {}), ('travelXY', 1.0, {'x': 215, 'y': 30, 'd': 2.2})], 7),
        E(440, 240, 190, 9, '', 'line dashr', '', [('draw', 1.3, {})], 4),
        E(440, 320, 190, 9, '', 'line dashr', '', [('draw', 1.55, {})], 4),
        E(440, 400, 190, 9, '', 'line dashr', '', [('draw', 1.8, {})], 4),
        pill(230, 685, 540, 'galat code chal sakta tha', RD, 38, [('stamp', 2.2, {}), ('pulse', 2.9, {})])])
    # 9 file door + path
    S.append([E(330, 50, 340, 540, '<div class="ic" style="font-size:170px;margin-top:80px">📄</div>'
                 '<div class="lb" style="font-size:44px">file</div><div class="knob"></div>',
                 'door', '', [('rise', 0.12, {}), ('doorOpen', 1.0, {'r': -52})], 5),
        emoji(720, 140, 200, 180, '📱', [('pop', 0.7, {}), ('pulse', 1.5, {})], 6),
        E(120, 645, 760, 9, '', 'line dash', '', [('draw', 1.2, {})], 4),
        E(125, 633, 36, 36, '', 'dot', f'background:{RD}', [('travelX', 1.5, {'dist': 700, 'd': 2.0})], 9),
        pill(320, 695, 360, 'andar ka raasta', RD, 40, [('stamp', 2.2, {}), ('pulse', 2.9, {})])])
    # 10 not every iPhone hacked — tick
    S.append([phone(30, 180, 220, 420, [('slideL', 0.15, {}), ('dim', 1.0, {})], 3),
        phone(750, 180, 220, 420, [('slideR', 0.3, {}), ('dim', 1.0, {})], 3),
        phone(320, 30, 360, 620, [('pop', 0.45, {})], 5, 'iPhone'),
        emoji(415, 250, 175, 165, '✅', [('stamp', 1.1, {}), ('bounce', 1.9, {'d': 0.7, 'y': 26})], 8),
        pill(220, 690, 560, 'har iPhone hack NAHI', GN, 38, [('stamp', 1.9, {}), ('pulse', 2.6, {})])])
    # 11 specific people spotlight crowd
    crowd = []
    for j in range(5):
        x = 15 + j * 198
        anims = [('pop', 0.15 + j * 0.15, {})]
        if j != 2:
            anims.append(('dim', 1.2, {}))
        crowd.append(phone(x, 220, 175, 380, anims, 5 if j == 2 else 3))
    S.append(crowd + [
        E(380, 180, 245, 245, '', 'ringc', f'border:11px solid {RD}', [('shrink', 1.0, {'to': 0.85, 'd': 2.0})], 8),
        pill(220, 665, 560, 'khaas chune hue log', RD, 38, [('stamp', 1.9, {}), ('pulse', 2.6, {})])])
    # 12 complex knot
    S.append([E(180, 90, 440, 440, '', 'ringc', f'border:12px dashed {RD}', [('pop', 0.15, {}), ('spin', 0.8, {'d': 5.0})], 4),
        E(390, 190, 440, 440, '', 'ringc', f'border:12px dashed {PU}', [('pop', 0.4, {}), ('spinRev', 1.0, {'d': 5.5})], 4),
        E(290, 30, 320, 320, '', 'ringc', f'border:12px dashed {AM}', [('pop', 0.65, {}), ('spin', 1.2, {'d': 4.5})], 5),
        emoji(435, 300, 150, 140, '🪢', [('pop', 0.9, {}), ('sway', 1.7, {'d': 0.9, 'r': 12})], 7),
        pill(50, 665, 360, 'purana version', AM, 40, [('pop', 1.5, {}), ('dim', 2.1, {})]),
        pill(590, 665, 360, 'pechida hamla', RD, 40, [('stamp', 1.9, {}), ('pulse', 2.6, {})])])
    # 13 sealed envelope
    S.append([card(240, 110, 520, 440, '✉️', 'band lifafa', 'jaankari nahi di', BL, 220, 48,
                   [('pop', 0.15, {}), ('floaty', 0.9, {'d': 1.4, 'y': 13})]),
        emoji(780, 55, 155, 145, '❓', [('stamp', 0.9, {}), ('bounce', 1.7, {'d': 0.7, 'y': 28})], 8),
        pill(220, 625, 560, 'andaza nahi lagayenge', BL, 38, [('stamp', 1.9, {}), ('pulse', 2.6, {})])])
    # 14 update arrow only
    S.append([E(190, 50, 620, 620, '', 'blob', 'background:rgba(220,38,38,.20)',
                [('pop', 0.1, {}), ('shrink', 0.9, {'to': 0.55, 'd': 2.6}), ('dim', 1.4, {})], 2),
        emoji(395, 70, 220, 205, '⬆️', [('rise', 0.7, {}), ('bounce', 1.5, {'d': 0.65, 'y': 30})], 7),
        pill(300, 360, 400, 'SIRF UPDATE', GN, 50, [('stamp', 1.3, {}), ('pulse', 2.0, {})]),
        emoji(440, 530, 135, 125, '✅', [('stamp', 2.0, {}), ('bounce', 2.7, {'d': 0.7, 'y': 24})], 8)])
    # 15 two more fixes
    S.append([card(50, 170, 380, 380, '🛡️', 'Private Relay', '', BL, 175, 44,
                   [('slideL', 0.15, {}), ('floaty', 0.9, {'d': 1.3, 'y': 12})]),
        card(570, 170, 380, 380, '📜', 'Certificate', '', PU, 175, 44,
             [('slideR', 0.4, {}), ('floaty', 1.1, {'d': 1.45, 'y': 12})]),
        emoji(432, 285, 140, 130, '✅', [('stamp', 1.2, {}), ('bounce', 2.0, {'d': 0.7, 'y': 24})], 9),
        pill(320, 630, 360, 'do aur fix bhi', GN, 42, [('stamp', 2.0, {}), ('pulse', 2.7, {})])])
    # 16 old iPhone badge
    S.append([card(240, 80, 520, 480, '📱', 'purana iPhone', '', AM, 235, 50,
                   [('pop', 0.15, {}), ('floaty', 0.9, {'d': 1.4, 'y': 13})]),
        pill(655, 60, 335, 'UPDATE AA GAYA', GN, 40, [('stamp', 1.1, {'r': 7}), ('pulse', 1.9, {})]),
        pill(320, 635, 360, 'chinta mat karo', GN, 42, [('stamp', 1.9, {}), ('pulse', 2.6, {})])])
    # 17 18.7.13 meter
    S.append([E(90, 90, 820, 260, '18.7.13', 'big', f'font-size:235px;color:{BL}',
                [('stamp', 0.3, {}), ('grow', 1.1, {'to': 1.06, 'd': 2.2})], 7)] +
        meter(150, 430, 700, 0.85, BL, 'purane version ke liye') +
        [pill(260, 640, 480, 'ye update bhi aaya', BL, 38, [('stamp', 1.9, {}), ('pulse', 2.6, {})])])
    # 18 gear check
    S.append([emoji(340, 50, 320, 295, '⚙️', [('pop', 0.15, {}), ('spin', 0.8, {'d': 3.2})], 6),
        E(290, 45, 420, 420, '', 'ringc', f'border:11px dashed {TE}', [('expandRing', 1.0, {})], 4),
        pill(260, 585, 480, 'update check karo', TE, 40, [('stamp', 1.6, {}), ('pulse', 2.3, {})])])
    # 19 settings general
    S.append([phone(300, 10, 400, 680, [('pop', 0.12, {})], 3, 'Settings'),
        pill(350, 140, 300, 'Wi-Fi', SK, 40, [('pop', 0.6, {}), ('dim', 1.3, {})]),
        pill(350, 290, 300, 'General', BL, 44, [('pop', 0.95, {}), ('pulse', 1.7, {})]),
        E(325, 268, 350, 132, '', 'ringc', f'border:10px solid {OR}', [('shrink', 1.3, {'to': 0.93, 'd': 1.8})], 8),
        pill(30, 300, 225, 'General mein', OR, 34, [('stamp', 1.3, {}), ('pulse', 2.0, {})]),
        pill(700, 300, 225, 'jao →', GN, 40, [('stamp', 1.55, {}), ('pulse', 2.2, {})])])
    # 20 software update tap
    S.append([phone(320, 40, 360, 600, [('pop', 0.1, {}), ('dim', 0.6, {})], 3),
        pill(170, 250, 660, 'Software Update', GN, 62, [('pop', 0.6, {}), ('pulse', 1.4, {})]),
        E(400, 195, 200, 200, '', 'ringc', f'border:10px solid {GN}', [('expandRing', 1.5, {})], 8),
        E(730, 460, 64, 84, '', 'cursor', f'background:{INK}', [('travelXY', 1.0, {'x': -210, 'y': -110, 'd': 1.7})], 9),
        pill(370, 570, 260, 'tap karo', OR, 46, [('stamp', 2.0, {}), ('pulse', 2.7, {})])])
    # 21 download bar counter
    S.append([emoji(420, 40, 175, 165, '⬇️', [('pop', 0.3, {}), ('bounce', 1.0, {'d': 0.62, 'y': 30})], 7)] +
        meter(110, 300, 780, 1.0, GN, 'download ho raha hai') +
        [E(370, 480, 260, 130, '0%', 'big', f'font-size:105px;color:{GN}',
           [('pop', 0.8, {}), ('counter', 0.9, {'from': 0, 'to': 100, 'suffix': '%'})], 7),
         emoji(680, 470, 155, 145, '✅', [('stamp', 2.4, {}), ('bounce', 3.1, {'d': 0.7, 'y': 24})], 8),
         pill(110, 500, 240, 'install', OR, 42, [('stamp', 1.8, {}), ('pulse', 2.5, {})])])
    # 22 backup cloud travel
    S.append([card(300, 310, 400, 340, '☁️', 'backup dabba', 'surakshit', SK, 175, 46,
                   [('pop', 0.5, {}), ('pulse', 1.3, {})], 6),
        emoji(85, 70, 155, 140, '🖼️', [('pop', 0.7, {}), ('travelXY', 1.4, {'x': 115, 'y': 115, 'd': 2.0})], 8),
        emoji(760, 70, 155, 140, '📄', [('pop', 1.0, {}), ('travelXY', 1.7, {'x': -115, 'y': 115, 'd': 2.0})], 8),
        pill(290, 695, 420, 'photo + data safe', GN, 40, [('stamp', 2.4, {}), ('pulse', 3.1, {})])])
    # 23 charge + wifi
    S.append(meter(110, 90, 780, 0.9, GN, 'battery charge') +
        [emoji(140, 350, 180, 160, '🔌', [('pop', 0.9, {}), ('bounce', 1.7, {'d': 0.65, 'y': 26})], 7),
         emoji(405, 340, 200, 180, '🛜', [('pop', 1.2, {}), ('pulse', 2.0, {})], 7),
         pill(680, 380, 280, 'Wi-Fi on', BL, 42, [('stamp', 1.8, {}), ('pulse', 2.5, {})]),
         pill(290, 620, 420, 'charge + Wi-Fi', GN, 40, [('stamp', 2.3, {}), ('pulse', 3.0, {})])])
    # 24 auto toggle
    S.append([pill(300, 80, 400, 'AUTO-UPDATE', TE, 46, [('stamp', 0.5, {}), ('pulse', 1.3, {})]),
        E(220, 240, 560, 180, '', 'card', f'border-color:{TE};border-radius:999px', [('pop', 0.7, {})], 4),
        E(252, 265, 130, 130, '✓', 'ringc',
          f'background:{GN};color:#FFF;font-size:72px;text-align:center;line-height:130px;font-family:SansB',
          [('pop', 1.0, {}), ('travelX', 1.4, {'dist': 365, 'd': 1.6, 'once': 1})], 8),
        card(360, 500, 280, 240, '📅', 'fix khud aayega', '', GN, 105, 34,
             [('pop', 2.2, {}), ('floaty', 2.9, {'d': 1.2, 'y': 10})])])
    # 25 parents' phone
    S.append([phone(90, 60, 360, 600, [('slideL', 0.15, {})], 3, 'Maa ka iPhone'),
        phone(550, 60, 360, 600, [('slideR', 0.4, {})], 3, 'Papa ka iPhone'),
        emoji(200, 290, 145, 135, '✅', [('stamp', 1.1, {}), ('bounce', 1.9, {'d': 0.7, 'y': 24})], 8),
        emoji(660, 290, 145, 135, '✅', [('stamp', 1.5, {}), ('bounce', 2.3, {'d': 0.7, 'y': 24})], 8),
        pill(240, 690, 520, 'unka bhi check karo', GN, 38, [('stamp', 2.2, {}), ('pulse', 2.9, {})])])
    # 26 postponing on the calendar
    S.append([emoji(770, 110, 185, 175, '⬆️', [('rise', 1.2, {}), ('bounce', 2.0, {'d': 0.65, 'y': 28})], 6),
        E(200, 60, 540, 500, '<div class="calhead" style="background:#DC2626;font-size:56px;padding:16px 0">TAALA HUA</div>'
          + ''.join(f'<div class="gridcell" style="position:absolute;left:{50+(j % 5) * 94}px;top:{140+(j // 5) * 108}px;width:74px;height:84px;{"background:#FECACA" if j == 7 else ""}"></div>' for j in range(15)),
          'card', 'overflow:hidden;padding:0;border-color:#DC2626', [('pop', 0.15, {}), ('flipX', 0.9, {'d': 2.4})], 5),
        pill(220, 645, 560, 'update taalna = khami', RD, 38, [('stamp', 2.2, {}), ('pulse', 2.9, {})])])
    # 27 follow button
    S.append([card(290, 25, 420, 245, '🛡️', 'AIVI DARKNET', '', OR, 100, 40,
                   [('pop', 0.12, {}), ('floaty', 0.9, {'d': 1.3, 'y': 11})]),
        emoji(790, 55, 155, 145, '🔔', [('pop', 0.9, {}), ('ring', 1.7, {})], 8),
        pill(290, 330, 420, 'FOLLOW +', RD, 58, [('pop', 0.8, {}), ('pulse', 1.7, {})]),
        E(760, 440, 64, 84, '', 'cursor', f'background:{INK}', [('travelXY', 1.1, {'x': -180, 'y': -60, 'd': 1.6})], 9),
        E(230, 520, 540, 200, '<div class="ic" style="font-size:88px;width:110px;margin:14px auto 0">🎬</div>'
          '<div class="lb" style="font-size:32px">lambe video main channel par</div>',
          'card', 'border-color:#0284C7', [('rise', 1.8, {}), ('floaty', 2.5, {'d': 1.3, 'y': 10})], 6)])
    # 28 safe phone
    S.append([emoji(55, 170, 225, 205, '🛡️', [('pop', 0.4, {}), ('pulse', 1.2, {}), ('floaty', 1.2, {'d': 1.4, 'y': 15})], 6),
        phone(320, 30, 360, 620, [('pop', 0.12, {})], 4, 'iPhone'),
        emoji(415, 240, 175, 165, '✅', [('stamp', 1.0, {}), ('bounce', 1.8, {'d': 0.7, 'y': 26})], 8),
        emoji(735, 120, 185, 165, '👋', [('pop', 1.3, {}), ('sway', 2.0, {'d': 0.6, 'r': 22})], 8),
        pill(300, 690, 400, 'surakshit raho ✓', GN, 44, [('stamp', 2.0, {}), ('pulse', 2.7, {})])])
    assert len(S) == 28
    return S

def stage_build():
    scenes = json.load(open(os.path.join(DIR, 'scenes.json')))
    timings = json.load(open(os.path.join(DIR, 'timings.json')))
    starts, ends, durs, total = timings['starts'], timings['ends'], timings['durs'], timings['total']
    specs = apple_scenes()
    assert len(scenes) == len(specs) == len(KINDS) == 28
    sections = []
    js = [f'window.__timelines=window.__timelines||{{}};const tl=gsap.timeline({{paused:true}});'
          f'tl.fromTo("#progress",{{scaleX:0}},{{scaleX:1,duration:{total:.2f},ease:"none"}},0);']
    for i, (sc, spec) in enumerate(zip(scenes, specs)):
        st, en, dur = starts[i], ends[i], durs[i]
        title = sc['title']
        tfs = 122 if len(title) <= 13 else (102 if len(title) <= 19 else (86 if len(title) <= 25 else 74))
        caplen = len(sc['subtitle'])
        cfs = 46 if caplen <= 52 else (42 if caplen <= 72 else 38)
        els = [backdrop(i)] + dots(i) + spec
        html_els = []
        for j, e in enumerate(els):
            eid = f's{i+1}e{j}'
            html_els.append(f'<div class="abs {e["cls"]}" id="{eid}" style="left:{e["x"]}px;top:{e["y"]}px;'
                            f'width:{e["w"]}px;height:{e["h"]}px;z-index:{e["z"]};{e["style"]}">{e["inner"]}</div>')
            js += anim_js(eid, e['anims'], st, dur)
            if 'data-fill' in e['inner']:
                frac = float(e['inner'].split('data-fill="')[1].split('"')[0])
                js.append(f'tl.fromTo("#{eid} .mfill",{{scaleX:0}},{{scaleX:{frac},duration:{max(dur-1.0,1.2):.2f},ease:"power2.out"}},{st+0.85:.2f});')
                js.append(f'tl.to("#{eid} .mfill",{{scaleX:{frac*0.92:.3f},duration:.7,yoyo:true,repeat:6,ease:"sine.inOut"}},{st+dur-0.6:.2f});')
        sections.append(
            f'<section class="scene clip" id="sc{i+1}" data-start="{st:.2f}" data-duration="{en-st:.2f}" data-track-index="0">'
            f'<div class="title" id="title{i+1}" style="font-size:{tfs}px">{H.escape(title)}</div>'
            f'<div class="visual">{"".join(html_els)}</div>'
            f'<div class="caption" id="cap{i+1}"><span style="font-size:{cfs}px">{sc["cap"]}</span></div></section>')
        js.append(f'tl.fromTo("#title{i+1}",{{scale:1.55,opacity:0}},{{scale:1,opacity:1,duration:.45,ease:"power4.out"}},{st+0.05:.2f});')
        js.append(f'tl.fromTo("#cap{i+1}",{{y:60,opacity:0}},{{y:0,opacity:1,duration:.45,ease:"back.out(1.8)"}},{st+0.1:.2f});')
        js.append(f'tl.to("#cap{i+1}",{{opacity:0,duration:.25}},{st+dur+0.08:.2f});')
    js.append('window.__timelines["main"]=tl;')
    deco = ''.join(f'<div class="dbar" style="height:{70+(j*53)%190}px;background:{[OR,AM,SK,GN,PK,PU][j%6]}"></div>' for j in range(18))
    html = f"""<!doctype html><html lang="hi" data-resolution="portrait"><head><meta charset="UTF-8"/>
<meta name="viewport" content="width=1080, height=1920"/>
<script src="https://cdn.jsdelivr.net/npm/gsap@3.15.0/dist/gsap.min.js"></script>
<style>{CSS}</style></head><body>
<div id="root" data-style="cream" data-composition-id="main" data-start="0" data-duration="{total:.2f}" data-width="1080" data-height="1920">
<div id="deco">{deco}</div><div id="progress"></div><div id="badge"><i></i>AIVI DARKNET</div><div id="topic">{TOPIC}</div>
{''.join(sections)}</div>
<script>{''.join(js)}</script></body></html>"""
    assert 'HINDI MEIN' not in html and 'vlabel' not in html
    open(os.path.join(DIR, 'index.html'), 'w').write(html)
    print('built total', round(total, 2), 'html KB', len(html) // 1024)

def stage_cover():
    from PIL import Image, ImageDraw, ImageFont
    W, Hh = 1080, 1920
    img = Image.new('RGB', (W, Hh), (255, 246, 233))
    d = ImageDraw.Draw(img, 'RGBA')
    for (x, y, r, c) in [(980, 60, 520, (249, 115, 22, 70)), (60, 1820, 560, (245, 158, 11, 80)),
                         (120, 500, 300, (56, 189, 248, 45))]:
        d.ellipse([x - r, y - r, x + r, y + r], fill=c)
    cond = lambda s: ImageFont.truetype(os.path.join(DIR, 'fonts/NotoSansDisplay-CondensedBold.ttf'), s)
    sansb = lambda s: ImageFont.truetype(os.path.join(DIR, 'fonts/NotoSans-Bold.ttf'), s)
    # badge + topic
    d.ellipse([56, 52, 84, 80], fill=(234, 88, 12))
    d.text((100, 42), 'AIVI DARKNET', font=sansb(42), fill=(32, 23, 19))
    tw = d.textlength('ZERO-DAY FIX', font=sansb(36))
    d.rounded_rectangle([W - 56 - tw - 56, 36, W - 56, 112], 38, fill=(255, 255, 255), outline=(234, 88, 12), width=4)
    d.text((W - 56 - tw - 28, 52), 'ZERO-DAY FIX', font=sansb(36), fill=(154, 52, 18))
    # title
    for i, (line, col) in enumerate([('UPDATE', (32, 23, 19)), ('AAJ HI!', (220, 38, 38))]):
        f = cond(235)
        d.text(((W - d.textlength(line, font=f)) / 2, 190 + i * 245), line, font=f, fill=col)
    # phone
    px, py, pw, ph = 330, 730, 420, 820
    d.rounded_rectangle([px, py, px + pw, py + ph], 64, fill=(17, 24, 39))
    d.rounded_rectangle([px + 18, py + 18, px + pw - 18, py + ph - 18], 50, fill=(224, 242, 254))
    d.rounded_rectangle([px + 18, py + 18, px + pw - 18, py + 110], 50, fill=(2, 132, 199))
    d.rectangle([px + 18, py + 70, px + pw - 18, py + 110], fill=(2, 132, 199))
    t = 'iOS Update'
    d.text((px + (pw - d.textlength(t, font=sansb(44))) / 2, py + 38), t, font=sansb(44), fill=(255, 255, 255))
    # up arrow
    cx = px + pw // 2
    d.polygon([(cx, py + 210), (cx - 85, py + 330), (cx - 32, py + 330), (cx - 32, py + 450),
               (cx + 32, py + 450), (cx + 32, py + 330), (cx + 85, py + 330)], fill=(22, 163, 74))
    # UPDATE button
    d.rounded_rectangle([px + 60, py + 520, px + pw - 60, py + 640], 60, fill=(22, 163, 74))
    t = 'UPDATE'
    d.text((px + (pw - d.textlength(t, font=sansb(58))) / 2, py + 548), t, font=sansb(58), fill=(255, 255, 255))
    # tick badge
    d.ellipse([px + pw - 90, py + 600, px + pw + 70, py + 760], fill=(22, 163, 74), outline=(255, 255, 255), width=8)
    d.line([(px + pw - 55, py + 682), (px + pw - 18, py + 718), (px + pw + 38, py + 645)], fill=(255, 255, 255), width=20)
    # pill at the bottom
    t = 'iPhone hai? Check kar lo!'
    f = sansb(52)
    tw = d.textlength(t, font=f)
    d.rounded_rectangle([(W - tw) / 2 - 44, 1660, (W + tw) / 2 + 44, 1770], 55, fill=(32, 23, 19))
    d.text(((W - tw) / 2, 1686), t, font=f, fill=(253, 224, 71))
    out = os.path.join(DIR, 'cover.png')
    img.save(out)
    print('cover', out, img.size)

def stage_pack():
    timings = json.load(open(os.path.join(DIR, 'timings.json')))
    txt = f"""AIVI DARKNET — Apple iPhone Zero-Day Fix (Short)
Channel: @AIVI-DARKNET-ETHICAL (Short, 1080x1920)
Date: 23 Dec 2026 (Batch 1)
Style: Style 1 Cream Premium Motion Graphics (reason: update-awareness for everyday iPhone users, no exploit steps)
Voice: Voice 1 FINAL (avocado_v2:vdc_31875_hi_in_0c994afa, hi, speed 95)
Duration: {timings['total']:.2f}s, Scenes: 28
Status: FINAL CHECK PENDING — no final/upload without APPROVED
Source: https://thehackernews.com/2026/12/apple-patches-iphone-zero-day.html
Truth limit: not every iPhone was hacked and Apple gave no attack details — no overclaiming in the copy.

TITLE:
iPhone Hai? Update Aaj Hi Kar Lo, Zero-Day Fix Aa Gaya!

DESCRIPTION:
iPhone hai toh update aaj hi check kar lo. Apple ne iOS 27.3.1 mein zero-day wala fix nikala hai. Har iPhone hack nahi hua, lekin update taalna sahi nahi. Settings > General > Software Update mein jaakar check karo, auto-update on rakho. Lambe cyber security video main channel @AIVIDARKNET par milenge.

#iPhone #iOSUpdate #CyberSecurity #AIVIDARKNET #ZeroDay #iPhoneUpdate #OnlineSafety #Hindi

TAGS:
iphone update, ios 27.3.1, zero day fix, iphone security, apple update, ios update kaise kare, cyber security hindi, aivi darknet, iphone hack news, auto update on, ipados update, mobile security hindi

PINNED COMMENT:
Tumne update check kiya? Settings > General > Software Update. Apna iOS version comment mein batao.

COVER: cover.png (UPDATE AAJ HI!)
VIDEO: AIVI-Short-Apple-iPhone-Zero-Day-Fix.mp4
Upload settings: made-for-kids No, AI/altered-content disclosure Yes, Hindi, Education, comments on.
"""
    open(os.path.join(DIR, 'upload-pack.txt'), 'w').write(txt)
    print('pack written')

if __name__ == '__main__':
    stage = sys.argv[1] if len(sys.argv) > 1 else 'all'
    if stage in ('prep', 'all'):
        stage_prep()
    if stage in ('voice', 'all'):
        stage_voice()
    if stage in ('audio', 'all'):
        stage_audio()
    if stage in ('build', 'all'):
        stage_build()
    if stage in ('cover', 'all'):
        stage_cover()
    if stage in ('pack', 'all'):
        stage_pack()
