# Build a Safe Home Cybersecurity Lab on Windows + VMware (Step-by-Step 2027 Guide)

**Channel:** @aivi-darknet-ethical — first long-form video
**Target length:** 14–16 minute (approx 15:15)
**Voice:** AIVI Voice Profile v3 — relaxed mid-range Hindi (India) male voice, conversational Hinglish, friend of samjhane like lehja, speed 93–97, sections between 0.28–0.55 second of varied natural pauses, loudness-normalised. Announcer style not at all.
**Thumbnail:** Dark navy/black background, Windows + VMware + Kali icons in isolated box, green shield/lock, bold text: SAFE LAB SETUP, badge: 100% ISOLATED
**Status:** Full ready-to-record script. Publish user manual will do.

> **Recording note:** Every chapter separate section in record do. Commands on screen big font in show, and speak time command to slowly and clear speak so that beginner note do sake.

---

## Full Spoken Script

### Opening Hook (0:00–0:45)

> **Screen:** VMware in Kali Linux and target VM side by side, terminal in local IP 192.168.x.x highlight. Corner in "100% ISOLATED LAB" badge.

Agar aap cybersecurity seekh rahe ho aur bina proper isolation ke tools test kar rahe ho, toh aap apni main Windows machine aur home Wi-Fi network dono ko risk mein daal rahe ho. Aaj ki is video mein hum step-by-step ek completely isolated home cybersecurity lab banayenge Windows aur VMware Workstation par—jahan aap Kali Linux aur vulnerable practice machines ko safely run kar sakte ho, bina kisi real-world network ko touch kiye. Yeh setup beginners aur B.Tech/cybersecurity exams ki practical preparation ke liye best hai. Chaliye seedha architecture se shuru karte hain.

### Chapter 1: Lab Architecture & Network Isolation Basics (0:45–3:00)

> **Screen:** Simple diagram — one big box "Tumhara Windows PC", its inside small private box "Isolated Lab" in which Kali VM + Target VM. Outside router, phone, TV separate show, lab from any line connect not.

Pehle samajh lo ki home lab hota kya hai. Socho, tumhare ek hi Windows computer ke andar hum ek chhota sa private network bana rahe hain. Usmein do virtual machines hongi — ek taraf Kali Linux, jisse hum practice karenge, aur dusri taraf ek practice target machine. Aur sabse important baat — yeh dono sirf aapas mein baat karengi. Na ghar ke Wi-Fi se, na family ke phone se, na internet se. Bilkul band dabba. Samajh aa raha hai na?

Ab VMware mein network ke teen common mode hote hain, aur yahin beginners sabse badi galti karte hain. Pehla hai Bridged Mode. Isme virtual machine seedha ghar ke router se connect ho jaati hai, bilkul asli computer ki tarah — usi network par jahan phone, laptop aur smart TV hain. Lab ke liye yeh mode bilkul use nahi karna.

Dusra hai NAT Mode. Isme machine ko internet mil jaata hai. Yeh updates ke liye theek hai, lekin practice ke liye nahi, kyunki galti se traffic internet tak ja sakta hai. Isliye NAT sirf update ke time, thodi der ke liye. Uske baad band.

Aur teesra, jo humara hero hai — Host-Only Mode. Isme ek private virtual switch banta hai jo sirf tumhare computer ke andar rehta hai. Virtual machines aapas mein baat kar sakti hain, lekin internet bilkul nahi milta, aur router tak bhi koi raasta nahi hota. Practice ke liye yahi sabse safe option hai.

Ek baat main abhi se crystal clear kar deta hoon, aur yeh poori video mein yaad rakhna. Jo bhi testing hum seekhenge, woh sirf aur sirf apne isolated local lab ke andar hogi. Kisi public internet website par, kisi live server par, ya kisi aur ke network par bina written permission ke testing karna illegal bhi hai aur unsafe bhi. Hum yahan defensive learning ke liye lab bana rahe hain, taaki tum surakshit tareeke se seekh sako. Theek hai? Toh rule yaad rakho — practice hamesha Host-Only par, NAT sirf update ke liye, aur Bridged bilkul nahi.

### Chapter 2: System Requirements & Downloads Checklist (3:00–4:45)

> **Screen:** Checklist graphic one by one tick happens happened — RAM, CPU, SSD, Virtualization ON. Then official download pages of name big text in.

Ab setup shuru karne se pehle, system requirements check kar lete hain, taaki beech mein atakna na pade. RAM kam se kam 8 GB honi chahiye, aur agar 16 GB hai toh experience bahut smooth rahega. Processor 4-core ya usse upar ka ho toh best hai. Storage mein SSD par 60 se 80 GB free space rakho, kyunki Kali aur target machine dono jagah lete hain, aur snapshots ke liye bhi space chahiye hota hai.

Ek aur cheez check karni hai — virtualization. Matlab Intel VT-x ya AMD-V. Windows mein Task Manager kholo, Performance tab mein CPU par click karo, wahan "Virtualization: Enabled" likha aana chahiye. Agar Disabled dikhe, toh computer restart karke BIOS ya UEFI settings mein jaakar virtualization ON karna padega. Yeh step skip mat karna, warna virtual machine chalegi hi nahi, ya bahut slow chalegi.

Ab downloads ki baat karte hain, aur yahan bhi ek safety rule hai. Sab kuch sirf official source se download karna. Pehle VMware Workstation Pro, uski official website se. Dusra, Kali Linux ki official website se pre-built VMware image — isse installation ka jhanjhat khatam ho jaata hai, seedha import karke chala sakte ho. Aur teesra, practice target machine — jaise Metasploitable 2, ya phir Ubuntu Server. Yeh bhi unke official ya trusted source se hi lena.

Random websites se ISO ya ready-made machine kabhi mat uthana — wahi unknown file tumhari main Windows machine ke liye risk ban sakti hai. Jahan checksum diya ho, download verify kar lena. Downloads ready hain? Toh ab asal kaam shuru karte hain — network banana.

### Chapter 3: VMware Virtual Network Editor Configuration (4:45–7:30)

> **Screen:** VMware Workstation open happened. Edit menu → Virtual Network Editor. Every click on zoom-in highlight. Subnet 192.168.56.0/24 big text in overlay.

Ab hum apne lab ke liye ek dedicated private network banayenge. VMware Workstation kholo, upar Edit menu mein jao, aur wahan se Virtual Network Editor kholo. Agar settings grey dikhein, toh neeche "Change Settings" par click karke administrator permission de do. Ghabrana mat, yeh normal hai.

Ab yahan tumhe VMnet naam ke kuch network dikhenge. Hum ek naya network add karenge, taaki humara lab baaki sabse alag rahe. "Add Network" par click karo aur ek free VMnet choose karo, jaise VMnet2. Phir us network ka type select karo — Host-only. Yahi woh private mode hai jiski hum baat kar rahe the. Dhyaan se, galti se Bridged ya NAT select mat kar dena.

Ab subnet set karte hain. Subnet IP mein likho: 192.168.56.0, aur subnet mask 255.255.255.0. Isko short mein hum bolte hain — 192.168.56.0/24. Iska matlab hai ki humari lab machines ko isi range mein IP milega, jaise 192.168.56.128 ya 192.168.56.129. Yeh range sirf humare lab ke andar ki hai, ghar ke Wi-Fi wali range se alag. Ek chhoti si tip — agar tumhare ghar ke router ki range bhi galti se yahi 192.168.56 wali hai, toh confusion se bachne ke liye 10.10.10.0/24 use kar sakte ho. Baaki steps bilkul same rahenge.

Ab "Use local DHCP service" wala option ON rakho. DHCP ka kaam simple hai — jab bhi lab ki koi machine start hogi, use apne aap ek IP address mil jayega, tumhe manually kuch set nahi karna padega. Aur ek extra safety step — agar "Connect a host virtual adapter to this network" wala option dikhe, toh use OFF hi rehne do. Isse tumhari main Windows machine bhi lab network se alag rahegi, aur sirf lab ki virtual machines aapas mein baat karengi. Matlab dabba poori tarah band.

Phir Apply karo, OK karo, aur bas — humara isolated network tayyar hai. Ab samjho ki yeh kaam kaise karta hai. Yeh virtual switch sirf tumhare computer ke andar hai. Iska koi connection router se nahi hai, internet se nahi hai. Lab ki machines ka traffic is chhote se private network ke andar hi ghoomta rahega. Ghar ke phone ya TV ko yeh machines dikhengi hi nahi, aur in machines ko bahar ki duniya dikhegi hi nahi. Yahi isolation hum chahte the. Ab is network mein apni dono machines ko laate hain.

### Chapter 4: Kali Linux & Target VM Setup (7:30–11:30)

> **Screen:** Kali VM import, Settings in RAM/cores/network adapter show. Terminal in `sudo apt update` runs happened. Then adapter NAT from Host-Only (VMnet2) switch. Snapshot menu "Clean Base State".

Pehle Kali Linux ko import karte hain. VMware mein "Open a Virtual Machine" par click karo aur download ki hui Kali ki VMware image select karo. Import ho jaane ke baad, machine start karne se pehle uski Settings kholo. Memory mein RAM set karo — agar tumhare system mein 8 GB RAM hai, toh Kali ko 2 GB do, aur agar 16 GB hai, toh aaram se 4 GB de sakte ho. Processors mein 2 cores de do. Isse zyada dene ki zaroorat nahi hai, warna tumhari main Windows machine slow ho jayegi.

Ab network adapter par dhyaan do, kyunki yahan ek chhota sa sequence hai jo galat nahi hona chahiye. Pehli baar Kali ko hum temporarily NAT mode par rakhenge. Kyun? Sirf isliye taaki hum Kali ko update kar sakein. Bas itna hi kaam hai NAT ka. Machine start karo, login karo, terminal kholo, aur yeh command chalao: sudo apt update. Screen par command saaf dikh raha hai — s-u-d-o, space, a-p-t, space, update. Yeh command Kali ko batata hai ki kaun se naye updates available hain. Thoda time lagega, internet speed par depend karta hai. Chai bana lo tab tak, koi jaldi nahi hai.

Jab update complete ho jaye, toh Kali ko properly shut down karo. Aur ab sabse important step — wapas Settings mein jaao, network adapter ko NAT se hataakar Host-Only kar do, aur wahi dedicated network select karo jo humne banaya tha, matlab VMnet2. Yeh step bhoolna hi sabse common galti hai. Update ho gaya, matlab NAT ka kaam khatam. Ab Kali hamesha isolated network par rahegi.

Ab dusri machine, humari practice target machine, import karte hain — Metasploitable 2 ya Ubuntu Server, jo bhi tumne download kiya hai. Ise RAM kam chahiye, 1 se 2 GB kaafi hai, aur 1 ya 2 cores de do. Aur suno, is machine ka network adapter pehle din se hi Host-Only, VMnet2 par rakho. Target machine ko internet dene ki kabhi zaroorat hi nahi hai. Yeh sirf humare band lab ke andar practice ke liye hai.

Ab dono machines ko ek-ek karke start karo aur check karo ki dono theek se boot ho rahi hain. Sab sahi hai? Toh ab woh step jo tumhe baar-baar bachaayega — snapshot. Dono machines ki saaf-suthri, fresh haalat mein snapshot le lo, aur naam do: Clean Base State. Saath mein date bhi likh do, taaki baad mein yaad rahe. Snapshot ka matlab hai machine ki is haalat ki ek photo. Kal ko practice karte hue kuch bigad gaya, koi galat command chal gayi, toh ek click mein tum wapas is saaf haalat par aa sakte ho. Poora setup dobara install karne ki tension khatam.

Bas ek baat yaad rakho — snapshot backup nahi hota. Yeh sirf lab ke andar wapas jaane ka shortcut hai, isliye apni important files hamesha alag se surakshit rakho. Aur haan, ek baar phir wahi rule — yeh dono machines ab isolated lab mein hain, aur in par jo bhi practice hogi, sirf isi lab ke andar hogi. Kisi live website ya bahar ke network par kabhi nahi. Ab aakhri aur sabse satisfying step — verify karte hain ki humara lab sach mein isolated hai ya nahi.

### Chapter 5: Connectivity Verification & Safety Test (11:30–14:30)

> **Screen:** Both terminals side by side. `ip a` output in 192.168.56.x highlight. `ping -c 4` of replies green. `ping 8.8.8.8` on "Destination Host Unreachable" / 100% packet loss red highlight.

Ab hum do test karenge. Pehla test — kya lab ki dono machines aapas mein baat kar rahi hain? Aur dusra test — kya lab sach mein internet se kata hua hai? Dono test pass, matlab lab bilkul safe hai.

Pehle Kali ke terminal mein yeh command chalao: ip a. Yeh command machine ke saare network interfaces aur unke IP address dikhata hai. Output mein dhundho "inet" wali line, jahan 192.168.56 se shuru hone wala address hoga, jaise 192.168.56.128. Mil gaya? Bahut badhiya. Ab wahi command, ip a, target machine par bhi chalao. Wahan bhi 192.168.56 wali range ka hi address aana chahiye, jaise 192.168.56.129. Tumhare number mere number se thode alag ho sakte hain, koi baat nahi. Important yeh hai ki dono ek hi Host-Only range, matlab 192.168.56.0/24 mein hon. Agar kisi machine par bilkul alag range ka IP dikhe, toh ruk jao aur uska network adapter check karo — woh galat network par hai.

Ab Kali se target machine ko ping karte hain. Command hai: ping -c 4, aur uske baad target machine ka IP address. Jaise — ping -c 4 192.168.56.129. Yahan -c 4 ka matlab hai, sirf chaar packet bhejo aur ruk jao. Agar chaaron ke reply aa gaye aur neeche 0% packet loss dikha, toh matlab dono machines aapas mein perfect baat kar rahi hain. Humara private lab network kaam kar raha hai.

Ab dusra test, jo asal safety test hai. Kali ke terminal mein chalao: ping 8.8.8.8. Yeh Google ke ek public DNS server ka address hai, jo internet par hai. Aur is baar hum chahte hain ki yeh ping fail ho. Agar screen par "Destination Host Unreachable" aaye, ya 100% packet loss dikhe, toh ghabrana mat — yahi toh hum chahte the. Iska matlab hai ki humari lab machine internet tak pahunch hi nahi sakti. Lab 100% isolated hai. Tum chaaho toh browser kholkar bhi dekh sakte ho, koi website nahi khulegi. Aur yahi is setup ki khoobsurati hai.

Lekin agar ping 8.8.8.8 ka reply aa jaye, toh turant ruk jao. Practice bilkul mat shuru karna. Iska matlab hai ki machine abhi bhi NAT ya Bridged mode par hai. Settings mein jaakar adapter ko Host-Only, VMnet2 par karo, machine restart karo, aur dono test dobara chalao. Jab tak internet wala ping fail na ho, tab tak lab safe nahi mana jayega. Yeh do minute ki checking tumhe har badi galti se bachaayegi, isliye har baar lab start karte time yeh aadat bana lo — pehle ip a, phir andar wala ping, phir bahar wala ping. Teen command, poori tasalli.

### Chapter 6: Summary & Next Video Bridge (14:30–15:15)

> **Screen:** Recap checklist tick happens happened — Host-Only network, Kali + Target, Clean Base State snapshot, isolation test pass. Then next video of teaser card: OSI/TCP-IP + Wireshark.

Toh doston, aaj humne banaya ek completely isolated home lab — Windows aur VMware par, Host-Only network 192.168.56.0/24, Kali aur target machine, Clean Base State snapshot, aur safety test se confirm ki lab internet se bilkul kata hua hai. Bas rule yaad rakhna — testing sirf apne isolated local lab mein, public internet ya live website par kabhi nahi.

Agli video mein hum isi lab mein OSI aur TCP/IP model practical tareeke se samjhenge, aur Wireshark se packets dekhenge. Playlist save kar lo, aur comment mein batao — Windows 10 par ho ya 11 par, aur level kya hai: Beginner, Intermediate ya Advanced? Milte hain agli video mein, tab tak apna lab safe rakho.

---

## Companion Short — Final Spoken Script (approx 40 seconds)

**Title:** 3 VMware Network Mistakes That Expose Your Cybersecurity Lab

> **Screen:** Vertical 1080x1920, big readable captions. Every mistake on red cross, correct ways on green tick.

Agar aap VMware par cybersecurity lab bana rahe ho, toh yeh 3 network galtiyan kabhi mat karna. Pehli galti — machine ko Bridged Mode par chhod dena. Isse tumhari practice machine ghar ke Wi-Fi aur family ke devices ke saath ek hi network par aa jaati hai. Dusri galti — updates ke baad NAT se Host-Only par switch na karna. Update khatam, toh internet band, simple. Aur teesri galti — snapshot na lena. Ek galat command, aur poora setup dobara install. Isliye hamesha Clean Base State snapshot lo. Poora step-by-step safe lab setup related video mein dekho, aur comment mein apna level likho — Beginner, Intermediate ya Advanced?

---

## Upload Pack

### Final Title

Build a Safe Home Cybersecurity Lab on Windows + VMware (Step-by-Step 2027 Guide)

### Chapters (Timestamps)

```
00:00 Opening — Why Isolation Matters
00:45 Lab Architecture & Network Isolation Basics
03:00 System Requirements & Downloads Checklist
04:45 VMware Virtual Network Editor Configuration
07:30 Kali Linux & Target VM Setup
11:30 Connectivity Verification & Safety Test
14:30 Summary & Next Video
```

### Description

```
All demonstrations in this video are performed strictly inside an isolated, local virtual lab environment for educational and defensive learning purposes only.

Build a completely isolated home cybersecurity lab on Windows + VMware Workstation — step by step. In this video, we set up Kali Linux and a practice target machine on a dedicated Host-Only network (192.168.56.0/24), take a Clean Base State snapshot, and run a safety test to prove the lab cannot reach the internet. Perfect for beginners and B.Tech / cybersecurity exam practical preparation.

⚠️ Safety rule: Practice and testing must stay inside your own isolated local lab only. Never test on public internet websites, live servers, or anyone else's network without written permission.

What you'll learn:
• Bridged vs NAT vs Host-Only — which mode is safe for a lab and why
• System requirements: 8GB RAM minimum (16GB ideal), 4-core CPU, 60–80GB SSD, Intel VT-x / AMD-V check
• Official downloads only: VMware Workstation Pro, Kali Linux pre-built VMware image, Metasploitable 2 / Ubuntu Server
• Virtual Network Editor setup with a dedicated Host-Only subnet and local DHCP
• Kali setup (2–4GB RAM, 2 cores), one-time update with sudo apt update, then switch to Host-Only
• Target VM setup (1–2GB RAM) and Clean Base State snapshot
• Safety verification: ip a, ping -c 4 inside the lab, and ping 8.8.8.8 must FAIL

Chapters:
00:00 Opening — Why Isolation Matters
00:45 Lab Architecture & Network Isolation Basics
03:00 System Requirements & Downloads Checklist
04:45 VMware Virtual Network Editor Configuration
07:30 Kali Linux & Target VM Setup
11:30 Connectivity Verification & Safety Test
14:30 Summary & Next Video

Next video: OSI / TCP-IP model + Wireshark packet analysis inside this same lab. Save the playlist so you don't miss it.

Comment below: Are you on Windows 10 or Windows 11, and what's your level — Beginner, Intermediate, or Advanced?

#CyberSecurity #KaliLinux #VMware #HomeLab #EthicalHacking #NetworkSecurity #AIVIDarknet
```

### Tags (comma separated)

```
cybersecurity lab, home cybersecurity lab, safe lab setup, vmware lab setup, kali linux vmware, host only network, vmware network modes, bridged vs nat vs host only, virtual network editor, 192.168.56.0/24, isolated lab, ethical hacking for beginners, cybersecurity for beginners, kali linux setup windows, metasploitable 2, vm snapshot, network isolation, btech cybersecurity practical, aivi darknet
```

### Pinned Comment

```
Lab setup ho gaya? 👇 Comment mein batao — tum Windows 10 par ho ya Windows 11 par, aur tumhara level kya hai: Beginner / Intermediate / Advanced? Saath mein apni RAM bhi likh do (8GB ya 16GB), taaki main agli videos tumhare system ke hisaab se bana sakoon. Aur yaad rakho — practice sirf apne isolated lab mein, live website par kabhi nahi. 🔒
```

### Companion Short — Title & Description

**Title:** 3 VMware Network Mistakes That Expose Your Cybersecurity Lab

**Description:**

```
All demonstrations are performed strictly inside an isolated, local virtual lab environment for educational and defensive learning purposes only.

3 VMware network mistakes that expose your cybersecurity lab: 1) Leaving your VM on Bridged Mode, 2) Forgetting to switch from NAT to Host-Only after updates, 3) Not taking a Clean Base State snapshot. Watch the full step-by-step safe lab setup in the related video. Comment your level — Beginner, Intermediate, or Advanced?

#CyberSecurity #VMware #KaliLinux #HomeLab #Shorts
```

---

## Word Count

- **Main video spoken script (Hook + 6 chapters):** 2,136 words
- **Companion Short spoken script:** 108 words
- **Estimated duration:** approx 15.3 minute at conversational Hinglish pace (~140 words/minute; target 14–16 minute)
