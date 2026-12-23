# Data Plan

## Context provenance
- `create a new workspace to manage this, the one you are using` (verbatim request: workspace to manage the own uploader)
- `do not use a third party, it could get hacked; we can build our own` / `Yes, build our own uploader` (parent conversation: official YouTube API only, no third party)
- `1 Short daily at 7:30 PM` (parent conversation: daily 19:30 IST Short on Aivi Ethical)
- `Muse AIVI will give you APPROVED items` (parent conversation: only Final Check APPROVED Shorts enter upload queue)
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

## Edit 2026-12-21 — all social media
- User: `good design, add all social media here`
- Seeded real accounts only: YouTube @AIVI-DARKNET-ETHICAL (1 Short daily 7:30 IST, uploader setup pending), YouTube @AIVIDARKNET (long, manual), Instagram @aivi0aivi https://www.instagram.com/aivi0aivi/ (2 reels daily ~1:17/~8:00 IST, agent upload). Handles for the remaining platforms (Facebook/Telegram/X etc.) are not known — they were not invented; the user will add them through the UI form.

## Edit 2026-12-21 — show as connected
- User, with a screenshot: `show whatever is connected as connected`
- Actual state (parent conversation): both YouTube channels are connected through our own uploader, private test uploads passed on both, no private lock was applied; Instagram is also connected and the agent uploads reels. So all three are CONNECTED, setup 7/7 (the audit is no longer needed since no lock was applied).

## Edit 2026-12-21 night — Instagram on the board
- Boss: `why is Instagram not in this` — only YouTube Shorts were showing in the queue list.
- The board is now in three sections: Instagram Reels @aivi0aivi (CONNECTED, 2 reels daily ~1:17/~8:00 IST, only Final Check APPROVED), YouTube Shorts @AIVI-DARKNET-ETHICAL (daily 7:30), YouTube Long @AIVIDARKNET (Tuesday+Friday 7:00).
- Real data from the parent conversation: next reels 22 Dec afternoon ServiceNow AI (APPROVED) + 22 Dec evening Password Leak Demo (Final Check pending, slot reserved — no upload without APPROVED); reels live today CCTV https://www.instagram.com/reel/DhMexStOzGA/ (117 views, 1 comment, 21 Dec evening check) and iPhone Private Relay https://www.instagram.com/reel/DhNDXQUpOoZ/ (135 views, 21 Dec evening check) — the check date is written with the views, nothing invented.
- The Keenadu Short was not uploaded on 21 Dec; its status was corrected and it is scheduled for 22 Dec 19:30 IST. 22 Dec 19:00 CCTV Long (9:33, the Boss's decision is that the existing one will go out).
- The `syncScheduleBoard` action fills in/fixes these rows once; running it again creates no duplicates, and a video that has already gone public does not move backwards.
