# muse-aivi-darknet-automation

The complete AIVI DARKNET project code — backend, frontend, scripts and docs.
AIVI DARKNET is a cyber-security teaching community. This repository contains
the automation system used to research, script, animate, quality-check and
publish its videos and reels.

**Channels:** YouTube long videos @AIVIDARKNET · Shorts @AIVI-DARKNET-ETHICAL ·
Instagram @aivi0aivi

> **Add your own credentials.** This repository contains **no secrets** — no
> passwords, API keys, tokens or OAuth credentials. If you want to run this
> system yourself, you must create and add **your own** credentials (for
> example your own Google Cloud `client_secret.json` for the YouTube
> uploader). See [SETUP.md](SETUP.md) and [SECURITY.md](SECURITY.md).

> **Language note.** Documentation, setup instructions and code-facing text
> in this repository are in English. The example video scripts, subtitles,
> narration/TTS text and channel copy are intentionally kept in Hinglish
> (Roman Hindi mixed with English, with some Devanagari TTS text), because
> that is the content language of the AIVI DARKNET channels.

> **Safety warning in Muse is expected.** This is a code repository,
> so Muse may show an execution-risk / safety warning and ask for your
> confirmation before it runs any setup or code. That is normal Muse
> behaviour, not an error in this repository. Only confirm if you trust
> the source of the code you are about to run; if you do, tell Muse
> clearly to continue the setup. If you do not trust it, stop there —
> nothing in this repository should ever ask you to paste a password,
> API key or token into chat.

## How to use this repository with Muse

1. Connect GitHub in Muse and select this repository, or simply give
   Muse the public repository link:
   `https://github.com/aivi0aivi/muse-aivi-darknet-automation`
2. Give Muse this starter instruction:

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
   If a safety warning appears, stop and ask me; I will confirm
   only if I trust the source.
   ```

3. Add your own credentials (see [SETUP.md](SETUP.md)): create your own
   Google Cloud project, enable YouTube Data API v3, create Desktop OAuth
   credentials and place `client_secret.json` locally at
   `backend/youtube-uploader/client_secret.json` — never commit it.
   Connect Instagram, Google Drive and Gmail through Muse's connectors
   using your own accounts.
4. Ask Muse to check/install the tools: Python, FFmpeg, Node.js,
   HyperFrames and faster-whisper, then run the QA gate test:
   `node backend/faceless-reel-studio/qa/aivi-qa.mjs <scene-dir> --first3`
5. Test first: make a demo video and run an uploader dry-run before
   turning on any live schedule.

> **Important:** the repository link alone does not automatically create
> agents or schedules. You must give Muse the setup instruction above;
> Muse then creates the agent chats, batch schedules and upload
> schedules for you.

## Step-by-step setup commands for Muse

The user only needs to say this one short prompt:

```text
Set up this GitHub repo in my workspace: https://github.com/aivi0aivi/muse-aivi-darknet-automation — follow README.md and SETUP.md.
```

When Muse receives that prompt, Muse must follow the numbered steps
below **in order**, run each command exactly as written, and report
every step as PASS or FAIL before moving to the next one. Muse stops
and asks the user only where a credential or a confirmation is needed
(for example the safety-warning confirmation described above).
Muse never asks the user to paste a password, API key or token into
chat, and never puts any secret into the repository.

### Step 1 — Clone the repository into the workspace

```bash
git clone https://github.com/aivi0aivi/muse-aivi-darknet-automation.git
cd muse-aivi-darknet-automation
```

Success: the clone finishes and the folder contains `README.md`,
`SETUP.md`, `SECURITY.md`, `setup.py`, `backend/`, `frontend/`,
`docs/`, `scripts/` and `skills/`.
If it fails: check the internet connection and that Git is installed
(`git --version`), then retry. If the folder already exists, enter it
and run `git pull` instead of cloning again.

### Step 2 — Read the guides

Read `README.md`, `SETUP.md` and `SECURITY.md` completely before
running anything else.

Success: Muse can state the rules back: documentation in English,
video scripts/subtitles/TTS/channel copy in Hinglish, no secrets in
the repository, pipeline lock for every batch.
If it fails: if a file is missing, the clone is incomplete — go back
to Step 1.

### Step 3 — Run the environment check

```bash
python setup.py
```

Success: exit code 0, and the output reports the Python version and
finds Node.js and FFmpeg, then prints the next steps.
If it fails: install whatever is missing (Python 3, Node.js, FFmpeg),
then run `python setup.py` again. Do not continue until it passes.

### Step 4 — Install dependencies

```bash
pip install google-api-python-client google-auth-oauthlib
node --version
ffmpeg -version
npx hyperframes --version
```

Success: the pip install finishes without errors, and Node.js, FFmpeg
and HyperFrames each print a version.
If it fails: use a virtual environment (`python -m venv .venv`, then
activate it) and retry the pip install. If `npx` is missing, install
Node.js first. faster-whisper is only needed for captions; install it
with `pip install faster-whisper` when making videos.

### Step 5 — Verify structure and that no secrets are present

```bash
ls backend frontend docs scripts skills
ls backend/youtube-uploader
```

Success: `backend/` contains `faceless-reel-studio/` and
`youtube-uploader/`; the uploader folder contains only
`client_secret.example.json` (a placeholder) — there is **no** real
`client_secret.json`, `token.json` or `.env` file in the clone.
If it fails: if a real credential file is found, stop and tell the
user; never commit or share it.

### Step 6 — Uploader dry-run (no real upload)

```bash
python backend/youtube-uploader/upload.py --dry-run --video video.mp4 --title "Title" --description "Desc"
```

Success: the uploader prints the upload plan and exits without
uploading anything and without needing a login.
If it fails: a missing-module error means Step 4 did not finish;
re-run the pip install. A missing video file is fine for a dry-run
plan check only if the script still prints the plan — otherwise point
`--video` at any small local `.mp4` file.

### Step 7 — QA gate test

```bash
node backend/faceless-reel-studio/qa/aivi-qa.mjs backend/faceless-reel-studio/scenes/batch1-keenadu-short --first3
```

Success: the QA gate runs and prints a PASS/FAIL report for the first
three scenes. Exit code 0 = PASS; exit code 1 = the gate found scene
defects (that still proves the gate works — report the defects).
If it fails to start: check Node.js is installed and the scene folder
path exists. Scenes load the GSAP library from a CDN, so an internet
connection is needed for a fair QA result.

### Step 8 — Ask the user for their own credentials (securely)

Stop here and ask the user. The user creates their **own** Google
Cloud project, enables YouTube Data API v3, adds their own account
under OAuth consent screen **Test users**, creates Desktop OAuth
credentials and saves the file locally as
`backend/youtube-uploader/client_secret.json` (full screen-by-screen
steps in SETUP.md section 1). Instagram, Google Drive and Gmail are
connected through Muse's connectors with the user's own accounts.

Success: `client_secret.json` exists locally (never committed), then
the first login works:

```bash
python backend/youtube-uploader/upload.py --auth
```

If it fails: "access blocked" almost always means the user's account
is missing from the OAuth **Test users** list. Never ask the user to
paste the credential file or any password/key into chat.

### Step 9 — Make one demo video first

Make one small demo (a Short is enough) following the pipeline lock:
Script Writer -> Visual Reference -> Animation -> Video QA
(pre-render, `--first3` first) -> Render -> Video QA again ->
Final Check. Show the demo to the user and wait for their approval.

Success: the demo renders, QA passes, Final Check approves, and the
user says it looks right.
If it fails: fix only the rejected scene(s), re-run QA on the whole
video, and show the demo again. Do not start full batches yet.

### Step 10 — Create agent chats and schedules (only after the demo passes)

Only now create the agent chats (Content Research, Script Writer,
Hook Writer, Shorts Scripter, Visual Reference, Animation, Render,
Video QA, Final Check, and the rest of the team) and the batch and
upload schedules. Every batch follows the pipeline lock in Step 9,
with no step skipped. Only Final Check APPROVED videos are uploaded.

Success: agent chats exist, schedules are set, and the first batch
runs through the full pipeline.
If it fails: if the demo has not passed yet, go back to Step 9 —
schedules must never be created before a working demo.

## Screenshots

### AIVI Uploader Workspace — connected accounts

![AIVI Uploader Workspace connected social accounts screen](docs/images/uploader-connected-accounts.png)

*YouTube Shorts, YouTube Long and Instagram accounts connected in one place.
Only public channel handles and status are shown — no credentials.*

### AIVI Uploader Workspace — upload dashboard

![AIVI Uploader Workspace upload dashboard and board](docs/images/uploader-dashboard.png)

*The upload board: ready, scheduled and uploaded items across YouTube
Shorts, YouTube Long and Instagram, with Final Check approval status.*

## Folder structure

```
backend/
  faceless-reel-studio/     Video production backend — pipeline scripts,
                            render queue scripts, the pre-render QA gate
                            (qa/aivi-qa.mjs), and the scene code for every
                            video (scenes/<video>/build.py, index.html,
                            timings.json, ...)
  youtube-uploader/         Our own YouTube Data API v3 uploader
                            (upload.py, auth_manual.py) — no third-party
                            upload service is used
frontend/
  aivi-team/                AIVI Team GUI (index.html) — team status,
                            production board and Editing Studio
  aivi-uploader-workspace/  Uploader Workspace app — client/ (React +
                            TypeScript), server/ (actions + schema),
                            drizzle/ (SQL migrations)
docs/                       Scripts, upload packs, the style guide
                            (AIVI-Motion-Graphics-Style.md), the team brief
                            (AIVI-Growth-Crew/AIVI-Brief.md), the work queue,
                            growth plans and business packs
scripts/                    Batch runner shell/Python scripts
skills/                     agent_content_production skill definition
```

## How to run

### Video studio (`backend/faceless-reel-studio`)
- Requirements: Python 3, FFmpeg, Node.js, HyperFrames
  (`npx hyperframes`), faster-whisper (for captions)
- Internet is needed while rendering/QA-checking scenes: the scene
  pages load the GSAP animation library from a public CDN
  (`cdn.jsdelivr.net`). In a fully offline or locked-down headless
  browser the scenes will not animate and the QA gate may fail them.
- Each video's scene code lives in `scenes/<video-name>/` — `build.py`
  builds the composition, `index.html` holds the animated scenes
- Always run the QA gate before rendering:
  `node qa/aivi-qa.mjs <scene-dir> [--width W --height H] [--first3]`
  Exit code 0 = PASS, 1 = FAIL (do not render, fix first)
- Style and voice rules: see `docs/AIVI-Motion-Graphics-Style.md` and
  `docs/AIVI-Voice-Profile-v3.md`

### YouTube uploader (`backend/youtube-uploader`)
- Requirements: Python 3, `google-api-python-client`,
  `google-auth-oauthlib`
- Create your own Google Cloud desktop credentials and place them at
  `backend/youtube-uploader/client_secret.json`
  (format: `client_secret.example.json`)
- First login: `python upload.py --auth`
- Dry run: `python upload.py --dry-run --video video.mp4 --title "Title" --description "Desc"`
- Scheduled upload: add `--publish-at "2026-12-22T19:30:00+05:30"`
- Full guide: `docs/AIVI-Apna-YouTube-Uploader-Guide.md`

### Frontend
- `frontend/aivi-team/index.html` — open directly in a browser
- `frontend/aivi-uploader-workspace/` — see its `package.json`;
  client in `client/src/`, server in `server/src/`, DB schema in
  `drizzle/`

## Secrets — never commit them

These files are **not** in this repository and must never be pushed
(`.gitignore` blocks them):
- `client_secret.json`, `token.json`, `token_main.json` (YouTube OAuth)
- `.env` files, API keys, passwords, cookies
- Large media files (video/audio/frames) — those live on Drive

On a new machine, create your credentials again from Google Cloud.
They are intentionally not available from this repository.
