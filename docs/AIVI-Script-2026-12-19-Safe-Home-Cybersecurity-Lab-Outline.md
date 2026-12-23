# @aivi-darknet-ethical — First Long-Form Video Script Outline

**Title:** Build a Safe Home Cybersecurity Lab on Windows + VMware (Step-by-Step 2027 Guide)
**Target length:** ~14–16 minutes
**Thumbnail:** Dark navy/black background, Windows + VMware + Kali icons in isolated box, green shield/lock, bold text: SAFE LAB SETUP, badge: 100% ISOLATED
**Added by user:** 19 Dec 2026, AIVI Daily Scripts chat
**Status:** Outline received — full spoken script, video, thumbnail and Drive upload pack must be made. Publish user manual will do.

## Opening Hook (0:00–0:45)
Screen: VMware mein Kali Linux aur target VM, terminal mein local IP 192.168.x.x highlight.
Script: "Agar aap cybersecurity seekh rahe ho aur bina proper isolation ke tools test kar rahe ho, toh aap apni main Windows machine aur home Wi-Fi network dono ko risk mein daal rahe ho. Aaj ki is video mein hum step-by-step ek completely isolated home cybersecurity lab banayenge Windows aur VMware Workstation par—jahan aap Kali Linux aur vulnerable practice machines ko safely run kar sakte ho, bina kisi real-world network ko touch kiye. Yeh setup beginners aur B.Tech/cybersecurity exams ki practical preparation ke liye best hai. Chaliye seedha architecture se shuru karte hain."

## Chapters
1. **Lab Architecture & Network Isolation Basics (0:45–3:00)** — Bridged vs NAT vs Host-Only diagram; public internet/live website testing illegal/unsafe; Bridged avoid; Host-Only safest, NAT sirf updates ke liye temporary.
2. **System Requirements & Downloads Checklist (3:00–4:45)** — 8GB RAM min (16GB ideal), 4-core CPU, 60–80GB SSD; BIOS/UEFI Intel VT-x / AMD-V check; official sources: VMware Workstation Pro, Kali pre-built VMware image, practice target VM (Metasploitable 2 / Ubuntu Server).
3. **VMware Virtual Network Editor Configuration (4:45–7:30)** — Dedicated Host-Only subnet (192.168.56.0/24 ya 10.10.10.0/24), local DHCP; traffic host/router se isolated kaise rehta hai.
4. **Kali Linux & Target VM Setup (7:30–11:30)** — Kali 2–4GB RAM/2 cores, target 1–2GB; pehle NAT par sudo apt update, phir Host-Only switch; fresh install ke baad "Clean Base State" snapshot.
5. **Connectivity Verification & Safety Test (11:30–14:30)** — Dono par ip a, same Host-Only range verify; Kali se target ping -c 4; ping 8.8.8.8 unreachable = lab 100% isolated.
6. **Summary & Next Video Bridge (14:30–15:15)** — Recap; agli video OSI/TCP-IP + Wireshark; playlist save; comment: Windows 10 ya 11?

## Companion Short (Day 3, 40 sec)
Title: 3 VMware Network Mistakes That Expose Your Cybersecurity Lab
Hook: "Agar aap VMware par cybersecurity lab bana rahe ho, toh yeh 3 network galtiyan kabhi mat karna."
Mistake 1: Bridged Mode par chhodna — practice machine home Wi-Fi/family devices ke saath expose.
Mistake 2: Updates ke baad NAT se Host-Only switch na karna.
Mistake 3: Snapshot na lena — galat command se poora setup dobara install.
CTA: Poora step-by-step safe lab setup related video mein dekho.

## Checklist
- Description top on disclaimer: "All demonstrations in this video are performed strictly inside an isolated, local virtual lab environment for educational and defensive learning purposes only."
- Chapters timestamps in the description.
