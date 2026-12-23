# Safe Home Cybersecurity Lab — v5 Remake Animation Notes

**Status:** Remake-ready notes (19 Dec 2026). Pehli video v5 animation style final hone se pehle bani thi — usme static diagram panels hain, hoodie-wala character nahi hai. Script aur v3 voice wahi rahegi, sirf visuals v5 style mein dobara banege.
**Source script:** `AIVI-Script-2026-12-19-Safe-Home-Cybersecurity-Lab-Full.md`
**Style lock:** Ek consistent friendly hoodie-wala character (teal hoodie, pink headphones, yellow shield — Cloud Server Module 1 jaisa), har point act karke dikhaye, bade saaf scenes, dark background par bright colors, text kam aur bada, sirf dekh kar samajh aaye. Koi fake VMware/Windows/Kali screenshot nahi, koi real person/logo nahi, background music nahi.

## Scene-by-scene (long video, 1920x1080)

1. **Hook (0:00–0:45):** Character apne laptop ke saamne baitha hai; peeche ghar ka Wi-Fi router aur phone chamak rahe hain. Red warning shield aata hai, character haath se "ruko" ishara karta hai. Phir ek bada green band dabba (isolated box) screen par band hota hai, andar Kali + Target VM. Bada text: **SAFE LAB**.
2. **Chapter 1 — Architecture (0:45–3:00):** Teen darwaze ek-ek karke: **Bridged** (darwaza seedha ghar ke router tak khula, character ghabra kar band karta hai, red cross), **NAT** (chhoti khidki sirf update ke liye, phir band), **Host-Only** (band dabba, sirf do VM andar baat kar rahe hain, green tick). Character har darwaze ke paas khada hokar point kare.
3. **Chapter 2 — Requirements (3:00–4:45):** Character ek-ek cheez utha kar dikhaye: RAM sticks (8GB minimum, 16GB ideal bada), CPU chip (4-core), SSD (60–80GB), aur ek switch jo ON hota hai — **VT-x / AMD-V**. Phir teen download boxes official source ki taraf ishara ke saath, character sirf official wala chune, baaki par cross.
4. **Chapter 3 — Network Editor (4:45–7:30):** Character ek bada control panel ghumata hai; ek naya band network banta hai, bada text **192.168.56.0/24**. Dabbe ke bahar router/phone par red cross, andar DHCP se dono VM ko number (IP) milte hue dikhen. Bada text: **INTERNET OFF**.
5. **Chapter 4 — Kali + Target setup (7:30–11:30):** Character Kali VM ko RAM/CPU ke blocks deta hai (2–4GB, 2 cores), Target ko chhote blocks (1–2GB). Pehle NAT khidki khulti hai, update arrow andar aata hai, phir character khidki band karke Host-Only dabbe mein lock karta hai. Aakhir mein camera flash ke saath **Clean Base State** snapshot ki photo frame ban jati hai.
6. **Chapter 5 — Safety test (11:30–14:30):** Do terminal screens, commands bade type hote hue: `ip a` (dono par 192.168.56.x chamke), `ping -c 4` (green ticks ek VM se dusre tak), `ping 8.8.8.8` (red cross, **UNREACHABLE**). Character thumbs-up, shield green.
7. **Chapter 6 — Summary (14:30–15:15):** Teen bade tick cards ek-ek karke character ke peeche: **Host-Only**, **Snapshot**, **Internet OFF**. Phir character agle video ki taraf ishara kare — Wireshark packet ki lehar aur OSI/TCP-IP ki seedhi (layers) banti hui. Comment wala sawaal bada text mein: **Windows 10 ya 11?**

## Companion Short (1080x1920, ~40 second)
Wahi character, teen galtiyan act karke: (1) Bridged darwaza khula chhodna — ghar ke devices dikhne lagen, red cross; (2) NAT khidki band karna bhoolna — character bhaag kar band kare; (3) Snapshot photo na lena — setup girta hai, character sir pakadta hai. Aakhir mein bada text: **SAFE LAB SETUP** aur related video ki taraf arrow.

## Remake ke baad
- Naya video/short Drive ke usi folder (`2026-12-19 - Build a Safe Home Cybersecurity Lab on Windows + VMware`) mein purani files ki jagah rakho, upload-pack wahi rahega.
- Thumbnail wahi chalega (SAFE LAB SETUP / 100% ISOLATED).
- Kuch auto-publish nahi hoga; YouTube manual upload user karega.
