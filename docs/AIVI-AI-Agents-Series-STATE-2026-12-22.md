# AI Agents in Hacking Series — STATE (Boss order par roka, 22 Dec 2026 17:12 IST)

Boss order: "tum abhi rok do esko raat bannana abhi jo pahle ka kaam chal raha hai vo hone do"
→ Series abhi BAND hai, raat mein banegi. Pehle ka Team A/B + aaj ke upload kaam disturb nahi kiya gaya. Is series ka koi render shuru nahi hua tha.

## Boss rules (final)
- Voice hamari Voice 1 (avocado_v2:vdc_31875_hi_in_0c994afa, hi, speed 95), video/animation hamara Style 2 Dark Neon Terminal.
- Reference video ka FLOW same rahega: topic order + explain sequence + practical steps ka flow reference jaisa, 5 videos mein wahi flow. Script apne shabdon mein original (copy/strike safety, 1 strike active).
- Flow: Part1 agent basics/loop → Part2 bug bounty → Part3 Skill File+MCP → Part4 model/token cost → Part5 setup roadmap+safety.
- Har video ~5 min long @AIVIDARKNET, subtitle 65-72% safe zone key word peela, footer kabhi nahi, screen Indian Hinglish.

## Kahan ruka (exact state)
Scripts 5/5 ready (goal files):
1. AIVI-Long-Script-AI-Agent-Hacking-Part1-2026-12-22.md — 62 scene, 732 words
2. AIVI-Long-Script-AI-Agent-Bug-Bounty-Part2-2026-12-22.md — 60 scene, 689 words
3. AIVI-Long-Script-Skill-File-MCP-Part3-2026-12-22.md — 63 scene, 721 words
4. AIVI-Long-Script-AI-Model-Choice-Part4-2026-12-22.md — 61 scene, 710 words
5. AIVI-Long-Script-AI-Agent-Roadmap-Part5-2026-12-22.md — 63 scene, 740 words
Visual plans: scenes/ai-agent-part1..5/VISUAL-PLAN.md (Part4 ka plan format pipeline se alag hai — raat ko pehle use table format mein badalna hai: | # | Title | Subtitle | Key words | visual | kind | Label |, script se exact match).
Script Writer chat (19ce5e8f) ko report bhej di gayi hai.
Competitor/duplicate check: Fake MCP / Fake AI Agent Skills / Rotsquatting purane videos se angle alag hai (ye educational series hai), title duplicate nahi.

Composition taiyaar (voice+html+thumb+pack, render NAHI):
- Part1: 5:12 (312.12s), scenes/ai-agent-part1/index.html + final.m4a, thumbnail+upload pack goal files mein
- Part2: 4:55 (295.42s), scenes/ai-agent-part2/
- Part3: 5:15 (314.99s), scenes/ai-agent-part3/
- Part4: script+plan ready, voice/html baki (plan format fix pehle)
- Part5: script+plan ready, voice/html baki

Pipeline file: ~/workspace/faceless-reel-studio/ai_agent_series_pipeline.py
Prep log: logs/ai-agent-series-prep-2026-12-22.log

## Raat ko yahan se shuru karna
1. Part4 VISUAL-PLAN format fix → `python3 ai_agent_series_pipeline.py ai-agent-part4 prep` aur `ai-agent-part5 prep`
2. Har part QA first-3 + full: `node qa/aivi-qa.mjs scenes/ai-agent-partN --width 1920 --height 1080 [--first3]` — QA FAIL toh render band, pehle fix
3. Pehle 3 scene frame aankh-check
4. Render queue flock lock (logs/render-queue.lock) se ek-ek render, Team A/B ke baad; silent.mp4 + final.m4a mix
5. Final Check gate (transcript vs script, Voice 1, style, motion, Hinglish, footer) — APPROVED bina final nahi, REJECTED Drive REJECTED folder mein
6. Drive pack AIVI DARKNET/AI Videos dated folder, channel label @AIVIDARKNET
7. Kuch publish/upload nahi bina APPROVED + slot ke
