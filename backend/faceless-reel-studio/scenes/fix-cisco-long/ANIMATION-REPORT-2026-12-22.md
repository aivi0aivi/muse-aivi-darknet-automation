# Agent: Animation report — Cisco Long fix (22 Dec 2026)

## What was found
- Fake MCP Long report read (86/86 QA PASS, new landscape full-frame layout). Cisco Long `scenes/fix-cisco-long/index.html` now old small-visual layout on was (212,643 bytes). At the start ps from verified: fix-cisco-long render was not running (dusre Shorts render becomes were), only then file touched.

## What was fixed
- `python3 qa_layout_fix.py fix-cisco-long` ran — the same new landscape layout which Fake MCP on PASS happened was:
 - Visual band 1800x446 complete frame wide neon environment (side columns, floor grid, particles, corner brackets, rotates ellipse ring), middle ONE big word-related object, badge upar-dahine.
 - Above AIVI DARKNET + CISCO FIREWALL topic tag, big bold title every scene (1-line 104px, 2-line max 70px).
 - Subtitle top 720px = 66.7% (65-72 band), key word yellow, label different band, subtitle behind panel no text, text-over-text not.
 - Footer "CYBER SECURITY • HINDI MEIN" 0 times (grep verify).
 - Script/audio/timings/title/caption the same old. 86 scene, 384.65s (6:25), one kind max 2 times (kinds.json), 52 different objects.
- qa_layout_fix.py in any change did not do (portrait/Shorts branch also did not touch), other videos files not touched.

## Check (verified first-hand)
- QA first-3: **PASS** (scene 1-3, t=3.1/7.6/12.5s). Full QA: **86/86 PASS** (qa-full-2026-12-22.txt).
- Before 3 frame checked visually (frames-animation-check/t3.1.png, t7.6.png, t12.5.png):
 1. FIREWALL HACK? — big server + warning badge, subtitle in "Firewall" yellow.
 2. MAIN DARWAZA GAYA — big hacker/hood visual + warning badge, subtitle in "main darwaza" yellow.
 3. FIREWALL = MAIN GATE — big globe/network visual + arrow badge, subtitle in "firewall" yellow.
 All three: title complete, no cut/overlap; visual full-frame and sentence key word from related; subtitle clean in the band; no footer; no duplicate subtitle text.

## Files ready (for Agent: Render)
- scenes/fix-cisco-long/index.html (new composition, 472,083 bytes, render-ready)
- scenes/fix-cisco-long/VISUAL-PLAN.md (86 scene: title/subtitle/visual kind/label)
- scenes/fix-cisco-long/kinds.json, qa-full-2026-12-22.txt, frames-animation-check/

## Attention
- Render queue Cisco Long on current index.html render does — html stage do not run again otherwise old layout wapas coming can is.
- Final Check APPROVED without final not; this only composition is ready, render/QA/Final Check remaining. Some render/upload/publish did not do.
