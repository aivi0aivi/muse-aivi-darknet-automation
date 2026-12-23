# AIVI QA — render se pehle automatic gate

Boss order (2026-12-22): "tum editing ko sahi kro yese rejected hoga to video time pe nhi ban payega".
**QA FAIL = render NAHI hoga.** Pehle fix, fir QA dobara, PASS ke baad hi render.
Ye hamara apna QA code hai — koi third-party/repo code, sponsor, paid tool, MCP ya edge-tts nahi.

## Usage

```bash
# Poori video check (render se pehle, final gate)
node ~/workspace/faceless-reel-studio/qa/aivi-qa.mjs <scene-dir>

# Pehle 3 scene self-check (render shuru karne se pehle jaldi wala check)
node ~/workspace/faceless-reel-studio/qa/aivi-qa.mjs <scene-dir> --first3

# Long video (16:9)
node ~/workspace/faceless-reel-studio/qa/aivi-qa.mjs <scene-dir> --width 1920 --height 1080
```

Exit code: `0` = sab PASS (render ho sakta hai), `1` = QA FAIL, `2` = setup error.
**Non-zero aaya toh render band** — pipeline script mein `node aivi-qa.mjs <dir> || exit 1` jaisa gate lagao.

## Kaise chalta hai

- Scene dir mein `index.html` chahiye. Timings is order mein dhoondhta hai:
  `timings.json` (starts/durs ya starts/ends) → DOM ke `data-start`/`data-duration` clips →
  kinds/scenes count × timeline total (approx, report mein likha aata hai).
- Time API is order mein try karta hai: `window.renderAt(t)` → `window.__renderAt(t)` →
  `window.seek(t)` → GSAP `window.__timelines.main.seek(t)`.
  Kuch na mile toh saaf FAIL error — **jhootha PASS kabhi nahi**.
- Har scene teen sample par check hota hai: shuru+0.2s (boundary khaali frame), beech 45%, aakhir 85%.
  Motion beech→aakhir naapi jati hai (entrance ke baad ki asal motion).
- HyperFrames clip-gating emulate karta hai: `data-start/data-duration` wala clip sirf apne
  time window mein visible mana jata hai, jaise asal render mein hota hai.
- Scene ka GSAP CDN request local copy (`vendor/gsap.min.js`, wahi 3.15.0 version jo scenes
  mangte hain) se pura hota hai, taaki QA offline bhi chale. Scene file badli nahi jati.

## Checks (har scene frame par)

Layout lock: upar badge/topic + bada title, beech EK bada full-frame visual,
subtitle 65–72% height par alag saaf band, text ke upar text bilkul band.

1. **Subtitle safe-zone** — caption/subtitle ka top 65–72% band mein (tolerance ±2%, yani 63–74%).
   Subtitle mila hi nahi toh bhi FAIL.
2. **Text frame se kata** — koi bhi visible text element frame ke bahar gaya toh FAIL, naam ke saath.
3. **TEXT-TEXT OVERLAP** — koi bhi do visible text elements ke box overlap karein toh FAIL
   (parent-child nesting chhod kar). Subtitle se overlap karne wala text alag se
   "SUBTITLE KE PEECHE/UPAR TEXT" naam ke saath report hota hai — ye sabse badi galti hai.
4. **Template repeat** — `kinds.json` ya `scenes.json` ke kind/template field se: ek kind
   max 2 baar, zyada ho toh FAIL. Data na ho toh bhi FAIL (verify hue bina render band).
5. **Khaali visual** — teenon sample par beech ka visual present, bada (frame ka ≥6%),
   opacity ≥0.35 aur andar painted elements/coverage kaafi hona chahiye. Visual scene
   shuru ke 0.15s se zyada baad aaye (entrance delay) toh bhi FAIL — boundary frame
   khaali dikhta hai (GitLab ~30s / Fake MCP ~300s defect, 22 Dec 2026).
6. **Animation level (asal motion)** — visual ke andar ke elements ki position/size/
   text/stroke-dash/clip beech→aakhir badalni chahiye. Poora icon slide/float kare toh
   relative signature nahi badlegi = static icon FAIL. Sirf opacity badle toh fade-only FAIL.
   Terminal scroll, connection line draw, checklist tick, badge pop jaisi motion chahiye.
7. **3-style declaration** — root/body par `data-style="cream|dark-neon|diagram"` ya
   scene dir mein `style.json` lazmi. Cream = halka background, dark-neon = dark
   background palette match bhi check hota hai. Content se match Final Check dekhega.
8. **Footer** — "CYBER SECURITY" + "HINDI MEIN" visible text mein mila toh FAIL
   (split-span/lowercase variant samet, teeno style mein band).
9. **Code-text leak** — visible text mein `{{`, `undefined`, `NaN`, `[object`, `data-d`, `<div`
   jaisi cheez mili toh FAIL.

## Self-test

`self-test/` mein jaan-bujh kar text-on-text overlap wala page hai. QA use pakde toh sahi:

```bash
node aivi-qa.mjs self-test   # FAIL aana chahiye, exit 1
```

## Test results (2026-12-22)

Poora asli output: `test-results-2026-12-22.txt`. Saar:

- Demo (`video-tools/explainer-video-test/demo`): **FAIL 3/6 scene** — subtitle ke peeche
  ✖/✔ button, bada OTP number aur ₹0 amount ghus raha tha. Boss ki "txt ke upar txt" wali
  shikayat bilkul sahi nikli.
- Backlog `fix-gitlab-short`: **FAIL 24/27 scene + template repeat**
  (photo x4, server x3, exif x7, update x8) — panel ki row text subtitle ke peeche hai.
- `batch7-aurora-short --first3`: **FAIL 3/3** — scene number kicker text se overlap,
  SVG label (CHAABI/KHATRA) subtitle ke peeche.
- Self-test: overlap pakda, exit 1. ✅

Matlab: QA kaam kar raha hai, aur purane backlog scenes asal mein lock tod rahe hain —
unhe render/upload se pehle fix karna padega, QA unhe rok dega.

## ALL UPDATE test (22 Dec 2026, Final Check order)

- `fix-gitlab-short` full QA: **FAIL 27/27** — har scene static icon (andar 0 element
  badle) + visual entrance delay 0.22s + style declaration nahi. Pehle yehi scene
  27/27 PASS tha; ab render band hoga jab tak asal motion na aaye.
- `fix-fake-mcp-long --first3`: **FAIL 3/3** — wahi static + entrance delay + style.
- Synthetic asal-motion scene (terminal lines + moving badge, data-style dark-neon):
  **PASS 3/3**, exit 0 — PASS rasta bhi verify hai.

## TIMESTAMP / SCENE-LEVEL FIX RULE — POORI VIDEO DOBARA NAHI (Boss, 22 Dec 2026)
Boss order: "jo time durations pe reject ho raha usko sahi krne ko bolo utna time duration ko sahi kre usse dobara nhi banana padega aur time waste nhi hoga".
- Final Check jis timestamp/scene par reject kare, editing team (Animation/Render/Video QA, Team A + Team B dono) sirf utne hi time-duration wala hissa — woh scene/segment — sahi karegi. Poori video dobara render NAHI hogi.
- Fix ka tareeka: sirf reject scene/segment ka composition fix + usi segment ka re-render/patch (audio/subtitle timing waisa hi), baaki video bilkul waisa hi rahega. Patch ke baad seam/join frame check karo (khaali frame, subtitle jump, audio cut na ho).
- QA scene-level chalega: `node ~/workspace/faceless-reel-studio/qa/aivi-qa.mjs <scene-dir> --scene <scene-number>` ya `--time <seconds>` se sirf reject scene check karo; patch se pehle woh scene QA PASS, phir poori video par QA (template/style samet) ek baar.
- Final Check fix ke baad poora recheck karega (sirf fix wala hissa nahi) — lekin production sirf reject wala hissa banayegi, taaki time waste na ho.
- Exception: agar defect poori video mein faila hai (galat style, galat voice, footer har jagah, subtitle zone har scene mein galat) toh Final Check wajah likhkar poora rebuild bol sakta hai; warna default scene-level fix hi hai.
