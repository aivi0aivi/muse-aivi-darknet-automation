# Setup Guide

This repository contains code and documentation only. It contains **no
secrets**: no passwords, no API keys, no tokens, no OAuth credentials.

**Every user must add their own credentials.** Nothing in this repository
will log in to your accounts for you.

## Using this repository with Muse

This is the recommended way to set the system up.

1. **Give Muse the repository.** Connect GitHub in Muse and select
   this repository, or paste the public link into your Muse chat:
   `https://github.com/aivi0aivi/muse-aivi-darknet-automation`
2. **Give Muse the setup instruction.** Copy and paste this starter
   prompt:

   ```text
   Read this GitHub repository:
   https://github.com/aivi0aivi/muse-aivi-darknet-automation
   First run python setup.py to check the environment
   (Python, Node.js, FFmpeg).
   Then follow README.md, SETUP.md and SECURITY.md, and set up the complete
   system in my workspace: backend, frontend, scripts and skills.
   Keep the video scripts, subtitles, narration/TTS text and channel copy
   in Hinglish, and keep all documentation in English.
   Follow the pipeline lock for every batch:
   Script Writer -> Visual Reference -> Animation -> Video QA ->
   Render -> Video QA again -> Final Check.
   Never put any secret, password or API key in the repository.
   Wherever a credential is needed, ask me for it securely.
   First make a small demo and show it to me, then run a full batch.
   ```

3. **Add your own credentials.** Follow section 1 below for the YouTube
   uploader: your own Google Cloud project, YouTube Data API v3 enabled,
   Desktop OAuth credentials saved locally as
   `backend/youtube-uploader/client_secret.json` — never commit that
   file. Connect Instagram, Google Drive and Gmail through Muse's
   connectors using your own accounts; do not paste passwords or API
   keys into chat or into the repository.
4. **Check the tools.** Ask Muse to check/install Python, FFmpeg,
   Node.js, HyperFrames and faster-whisper, then run the QA gate test:
   `node backend/faceless-reel-studio/qa/aivi-qa.mjs <scene-dir> --first3`
   Exit code 0 means PASS; 1 means fix the scenes before rendering.
5. **Test before going live.** Make one small demo video and run an
   uploader dry-run
   (`python backend/youtube-uploader/upload.py --dry-run --video video.mp4 --title "Title" --description "Desc"`)
   before enabling any batch or upload schedule.

> **Important:** the repository link alone does not automatically create
> agents or schedules. You must give Muse the setup instruction above;
> Muse then reads the repository and creates the agent chats, batch
> schedules and upload schedules in your workspace.

## 1. YouTube uploader credentials (add your own)

1. Go to Google Cloud Console and create your own project.
2. Enable **YouTube Data API v3** for that project.
3. Create **OAuth client ID** credentials of type **Desktop app**.
4. Download the JSON file and save it as:
   `backend/youtube-uploader/client_secret.json`
   (see `backend/youtube-uploader/client_secret.example.json` for the
   expected format — replace every `YOUR_...` value with your own).
5. Install dependencies:
   `pip install google-api-python-client google-auth-oauthlib`
6. Log in once with your own Google account:
   `python backend/youtube-uploader/upload.py --auth`
   This creates your personal `token.json` next to the script.
7. Never commit `client_secret.json` or `token*.json` — `.gitignore`
   already blocks them.

## 2. Video studio

Requirements: Python 3, FFmpeg, Node.js, HyperFrames
(`npx hyperframes`), faster-whisper for captions.

- Scene code for each video: `backend/faceless-reel-studio/scenes/<video>/`
- QA gate before every render:
  `node backend/faceless-reel-studio/qa/aivi-qa.mjs <scene-dir> [--width W --height H] [--first3]`
- Voice/TTS and any other external service keys must be your own and must
  be kept outside this repository (environment variables or local files
  covered by `.gitignore`).

## 3. Frontend

- `frontend/aivi-team/index.html` — open in a browser.
- `frontend/aivi-uploader-workspace/` — install with your package
  manager (`package.json`), client in `client/src/`, server in
  `server/src/`, database migrations in `drizzle/`. Any database file or
  account credential must be your own local copy; none is included here.

## 4. Media files

Videos, audio, frames and thumbnails are not stored in this repository.
Keep your own media in your own storage (for example Google Drive) and
point the scripts at your local paths.
