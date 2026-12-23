# AIVI Tools and Skills Setup — 21 Dec 2026

The user's list of 15 items of sachha account. Which is running that test by doing confirm is, which only download happened is that right now ran not went.

## ✅ Install / first/before from is and test pass

| # | Tool | Status | Version | Where / kese will work |
|---|---|---|---|---|
| 1 | yt-dlp | New install did | 2026.12.12 | `~/workspace/video-tools/.venv/bin/yt-dlp` (reference video download, only authorized/own took) |
| 2 | Whisper (faster-whisper) | First/before from was | 1.2.1 | `~/workspace/faceless-reel-studio/.venv` — transcription + word-by-word subtitles |
| 3-4 | FFmpeg | First/before from was | 9.1 | `/usr/bin/ffmpeg` — cuts, conversion, effects, loudness |
| 7-8 | Three.js | New install did | 0.188.0 | `~/workspace/video-tools/node_modules/three` — 3D scenes/animations code in |
| 14 | HyperFrames | First/before from was | 0.10.58 | `~/workspace/faceless-reel-studio` in npx from; env necessary: `TMPDIR=$HOME/workspace/faceless-reel-studio/.tmp HYPERFRAMES_CACHE_DIR=/hf-cache-aivi` |

Node v24.22.1, npm 10.9.4, Python 3.12.3 also are ready.

## 📥 Skills download happened (reference for, right now chalaye NOT)

This community-made agent skills are, official tools not. `~/workspace/video-tools/skills/` in kept are. Their scripts running before code check to do is necessary — without check did any script will not work.

| # | Skill | Repo | What does is |
|---|---|---|---|
| 5 | Ghost Editor | github.com/kurbaitaev/ghost-editor | Talking-head video from reel; Mac-focused, paid agent is needed |
| 6 | Claude Shorts | github.com/AgriciDaniel/claude-shorts | Long video from Shorts/Reels parts; Remotion captions |
| 7-8 | Three.js Skills | github.com/cloudai-x/threejs-skills | Agent to correct Three.js 3D code to write teaches is |
| 3-4 | FFmpeg Skill | github.com/kajisho5/ffmpeg-skill | ~41 FFmpeg tools: cut, captions, reframe, export |

## ⚠️ Not be got / certain not got

- **9-11 Motion Skills** (iart-ai/motion-skills): real skill pack is, but repo direct confirm not happened, only listing got — therefore download not did. Our near HyperFrames + GSAP from motion graphics first/before from divides is.
- **12-13 MotionClone** (blixvip/MotionClone): reference video to HyperFrames project in changing is, but repo of gayab/404 being of report is and own AI account/credits is needed — trust by doing install not did. Reference of motion we itself see do own code in made can.
- **15 Awesome Skills**: is name of one certain video collection not got, several separate lists are (like clonn/awesome-agent-video-skills). This only list is, tool not.

## Other list (21 Dec 2026) — Cinetic, Motion Maxxing, WhisperX, Beat Synced Edit, Reanimate

### ✅ Install + real test pass

| Tool | Repo | Version | Where / kese will work | Test proof |
|---|---|---|---|---|
| WhisperX | m-bain/whisperX | 3.8.6 (torch 2.8.0+cpu) | `~/workspace/video-tools/whisperx-venv/bin/whisperx` — every word of exact time, captions sync | Hindi 10s clip on 22 word timestamps JSON in got (Hindi alignment model `theainerd/Wav2Vec2-large-xlsr-hindi`); cached model with 10s clip ≈48s CPU on |
| Beat Synced Edit | ZiadAbdelkarim/beat-synced-edit | MIT, librosa 1.0.1 + scenedetect 0.7.4 | `~/workspace/video-tools/beat-synced-edit/` (own `.venv`) — song+footage do, beat on cut | Test beat track: tempo 117.5, 32 beats got; 4 scene clips tag happened; plan+render from mp4 became |

WhisperX running of correct command (TMPDIR is necessary, `/tmp` small is):
```bash
TMPDIR=$HOME/workspace/video-tools/.tmp OMP_NUM_THREADS=2 MKL_NUM_THREADS=2 \
~/workspace/video-tools/whisperx-venv/bin/whisperx <audio.wav> \
  --model tiny --device cpu --compute_type int8 --language hi \
  --batch_size 1 --threads 2 --output_dir <outdir> --output_format json
```
Note: tiny model of transcript quality less is (galtiyaan comes are) — caption work for small/medium model will be applied, CPU on slow will be. Diarization (kon said) for Hugging Face token is needed, that not lagaya. Beat Synced Edit in any API key is not.

### 📥 Skills install happened (guidance ready, syntax test pass)

| Skill | Repo | Where | Haalat |
|---|---|---|---|
| Cinetic | Leonxlnx/cinetic | `~/workspace/video-tools/skills/cinetic` (skill folder: `skills/cinetic-studio/`) | v3.0.0, MIT. Launch film/motion design of direction guide + Python tools. Python scripts of syntax check pass. Optional deps (numpy/scipy/skia-python/opencv) right now install not — some tools their without adhoore will stay. Claude Code/Codex plugin path humare near not, skill folder install is; HyperFrames with it it is possible |
| Motion Maxxing | Tejashmakwana/motionmaxxing | `~/workspace/video-tools/skills/motionmaxxing` | Apache-2.0, early release. Animation to motion-designer like making of guide + runtime/scripts. JS/Python syntax check pass. System Chrome is not, HyperFrames of headless Chrome is — render from that will work or not, right now untested. ElevenLabs key optional is, not lagayi |

### ⚠️ Not be got

- **Reanimate** (reanimate/reanimate): Haskell library is, maths/SVG animations for. Repo reference for `~/workspace/video-tools/reanimate/` in clone is, but machine on Haskell toolchain (ghc/cabal/stack), LaTeX, Inkscape, potrace — all missing are. Scratch from GHC + old LTS resolver (lts-18.15) with build several GB download and ghanton of work is, tight RAM on fail/OOM of real risk is. Therefore install attempt not did. Maths animation is needed then maujooda motion-graphics pipeline (HyperFrames/GSAP/Three.js) from light will fall.

## Security note
Any password/API key not asked for, any paid service not connected. Download happened skill code to without check did ran not will go.
