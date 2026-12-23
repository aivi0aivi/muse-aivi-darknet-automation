# Data Plan

## Context provenance
- `new work space creates kro esko manage krne ke liye jo tum use kr rahe ho` (verbatim request: workspace to manage the own uploader)
- `tum third party ka use mat kro hack hoo skta hai , ham khud bana sakte hai` / `Haan, apna uploader banao` (parent conversation: official YouTube API only, no third party)
- `Roz 1 Short shaam 7:30` (parent conversation: daily 19:30 IST Short on Aivi Ethical)
- `tumhe muse aivi APPROVED dega` (parent conversation: only Final Check APPROVED Shorts enter upload queue)
- Setup steps 1-5 + private-lock warning from verbatim request and workspace guide `AIVI-Apna-YouTube-Uploader-Guide.md` (read 2026-12-21); audit form URL copied verbatim from that guide: https://support.google.com/youtube/contact/yt_api_form
- Uploader reality check: `~/workspace/youtube-uploader/` contains upload.py + README only — no client_secret.json/token.json yet, dry-run passed 21 Dec 2026, no real upload yet. So the workspace manages queue/setup/status; it does NOT claim to upload itself and never asks for secrets in the UI.
- Seed queue rows are exact real packs read from goal files: Keenadu Short (title/description/tags/pinned from AIVI-Short-Keenadu-Tablet-Factory-Hack-Upload-Pack.txt, Drive folder https://drive.google.com/drive/folders/1HzntwNbmhHdCzhJydqTkvPH4_Vpi01Sl from parent conversation, 1:42, APPROVED, 21 Dec 19:30 IST) plus APPROVED ready Shorts Bitcoin Taproot (2:20), Drupal API (2:24), Fake MCP Crypto (1:59), iPhone Private Relay, ServiceNow AI — titles from their upload-pack files / AIVI-YouTube-Upload-Choice-2026-12-21.md. Unscheduled ones get no invented date.

## Tested sources
### Workspace files (uploader + upload packs)
**Used by**: seedInitialData action (once, only when queue empty), setup checklist copy
**Test command**: `ls ~/workspace/youtube-uploader/ && cat guide + Keenadu pack + grep TITLE from 5 Short packs`
**Sample output**: upload.py/README present, no credentials; Keenadu title 'Sasta Tablet Factory Se Hi Hack? Reset Bhi Kaam Nahi Karega!'; Bitcoin/Drupal/Fake MCP titles extracted verbatim
**Processing**: seed rows stored in DB once via post-submit action; after that user/agent edits in UI are source of truth, seed never overwrites

## Long-term data behavior
- **Refresh policy**: No external fetch, no schedule. All state is user-managed in DB (queue, setup steps, upload log).
- **Growth**: Queue rows added via UI form or agent actions; uploaded rows move to history with YouTube link.
- **Ordering**: Scheduled first by publish time, then ready APPROVED, then pending check; history newest first.
- **Time semantics**: Publish times stored as ISO with +05:30 (Asia/Calcutta); UI labels IST explicitly.

## Rejected approaches
- **Tried**: Actual YouTube upload from inside the artifact
  **Why rejected**: No Google credentials exist yet and secrets must never be pasted into the workspace UI; upload runs via workspace/youtube-uploader/upload.py after user setup. Workspace tracks readiness so nothing is faked.
- **Tried**: Third-party upload service
  **Why rejected**: User explicitly refused third parties (hack risk); WoopSocial disconnected.

## Edit 2026-12-21 — sab social media
- User: `good design yaha sab social media add kro`
- Seeded real accounts only: YouTube @AIVI-DARKNET-ETHICAL (roz 1 Short 7:30 IST, uploader setup baki), YouTube @AIVIDARKNET (long, manual), Instagram @aivi0aivi https://www.instagram.com/aivi0aivi/ (roz 2 reel ~1:17/~8:00 IST, agent upload). Baaki platforms (Facebook/Telegram/X aadi) ke handle maloom nahi — invent nahi kiye, user UI form se jodega.

## Edit 2026-12-21 — connected show kro
- User screenshot ke saath: `jo connect hua hai connected show kro`
- Asal haalat (parent conversation): dono YouTube channel apne uploader se connect, dono par private test upload pass, private lock nahi laga; Instagram bhi connected, agent reel upload karta hai. Isliye teeno CONNECTED, setup 7/7 (audit lock na lagne se zaroori nahi raha).

## Edit 2026-12-21 raat — Instagram board mein
- Boss: `esme instagram ka kiu nhi hai` — queue list mein sirf YouTube Shorts dikh rahe the.
- Board ab teeno hisso mein hai: Instagram Reels @aivi0aivi (CONNECTED, roz 2 reel ~1:17/~8:00 IST, sirf Final Check APPROVED), YouTube Shorts @AIVI-DARKNET-ETHICAL (roz 7:30), YouTube Long @AIVIDARKNET (Mangalvaar+Shukravaar 7:00).
- Asal data parent conversation se: agli reels 22 Dec dopahar ServiceNow AI (APPROVED) + 22 Dec shaam Password Leak Demo (Final Check baki, slot reserved — APPROVED ke bina upload nahi); aaj live reels CCTV https://www.instagram.com/reel/DhMexStOzGA/ (117 views, 1 comment, 21 Dec shaam check) aur iPhone Private Relay https://www.instagram.com/reel/DhNDXQUpOoZ/ (135 views, 21 Dec shaam check) — views ke saath check ki date likhi hai, invent nahi.
- Keenadu Short 21 Dec upload nahi hua tha; status theek karke 22 Dec 19:30 IST scheduled. 22 Dec 19:00 CCTV Long (9:33, Boss ka faisla purani wali jayegi).
- `syncScheduleBoard` action ek baar ye rows bharta/theek karta hai; dobara chalane par duplicate nahi banta, public ho chuki video peeche nahi jaati.
