# AIVI Short Script — ClickFix Paste Wala Jaal (SUOMIRAT)

- **Date:** 19 Dec 2026 (Batch 4)
- **Source:** The Hacker News — https://thehackernews.com/2026/12/new-rust-based-suomirat-backdoor-with.html (Elastic Security Labs research)
- **Channel:** AIVI-DARKNET-ETHICAL (@AIVI-DARKNET-ETHICAL) — Shorts sirf is channel par
- **Voice:** v3 final | **Animation:** Diagram style final (dark background, glowing boxes, animated connecting lines, upar bada title, neeche Hinglish caption box, progress bar)
- **Upar bada title:** PASTE KARO = HACK? | **Cover text:** PASTE KARO = HACK?

## Verified facts (source se)
- ClickFix lures compromised WordPress sites par, KongTuke traffic distribution system se deliver hote hain; naya Rust-based backdoor SUOMIRAT deploy hota hai.
- Paste-and-run command 3-step mein attacker infrastructure se malware fetch/run karta hai (bootstrap script → legitimate-looking executable + SUOMIRAT payload).
- SUOMIRAT: persistent backdoor — cmd/shell, PowerShell, file operations, screenshot, worm module (network reconnaissance, SMB hosts, lateral movement), persistence (Startup folder, scheduled task, Group Policy).
- Elastic ne 1 Dec 2026 ko 3 sinkhole domains register kiye; 170 unique IP addresses, 10 countries se beacon traffic mila.
- Worm functionality ke use ka indication telemetry mein nahi mila (operator-driven task hai) — video mein "fail sakta hai" kaha gaya hai, "fail gaya" nahi.

## Scene-by-scene (diagram notes ke saath)
1. **Hook:** "Website bole 'ye command paste karo' — toh samjho hack shuru ho gaya!" [Diagram: VERIFY KARO box → YE COMMAND PASTE KARO laal box → COMPUTER HACKER KA]
2. **Jaal kahan se:** Compromised WordPress site + KongTuke visitor fingerprint karke ClickFix popup dikhata hai. [Diagram: COMPROMISED WORDPRESS SITE → KONGTUKE SYSTEM → CLICKFIX POPUP]
3. **3 step malware:** Paste → script download → SUOMIRAT backdoor andar; user khud darwaza kholta hai. [Diagram: PASTE KIYA COMMAND → SCRIPT DOWNLOAD HUA → SUOMIRAT BACKDOOR ANDAR]
4. **Backdoor kya karta hai:** Screenshot, commands, files tak pahunch, chhupkar bana rehta hai. [Diagram: SCREENSHOT / COMMANDS / FILES laal boxes]
5. **Worm:** Network mein doosre computers tak fail sakta hai; 170 IP, 10 desh. [Diagram: EK COMPUTER → NETWORK MEIN FAILA → DOOSRE COMPUTERS BHI]
6. **Bachav:** Website ka command kabhi paste mat karo; asli verification kabhi paste nahi karwata; popup band karo, team ko batao. [Diagram: laal X + hare bachav boxes]
7. **CTA:** Poori checklist main channel long video mein; comment mein PASTE likho.

## Description draft
Website bole "ye command paste karo" toh ruk jao — ye ClickFix jaal hai. Compromised WordPress sites se aane wala ye popup SUOMIRAT backdoor install karwata hai, jo screenshot, commands aur network mein failne tak ki taakat rakhta hai. Asli verification kabhi command paste nahi karwata.
Poori checklist long video mein: AIVI DARKNET (@AIVIDARKNET) par dekho.
Source: The Hacker News (Elastic Security Labs). Ye video sirf educational purpose ke liye hai.

## Tags
clickfix, suomirat, malware, paste command scam, cyber security hindi, website safety, aivi darknet

## Pinned comment draft
Rule yaad rakho: website bole command paste karo = kabhi mat karo. Aisa popup kabhi dekha hai toh comment mein PASTE likho.
