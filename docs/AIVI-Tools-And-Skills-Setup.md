# AIVI Tools aur Skills Setup — 21 Dec 2026

User ki list ke 15 items ka sachha hisab. Jo chal raha hai woh test karke confirm hai, jo sirf download hua hai woh abhi chalaya nahi gaya.

## ✅ Install / pehle se hai aur test pass

| # | Tool | Status | Version | Kahan / kese chalega |
|---|---|---|---|---|
| 1 | yt-dlp | Naya install kiya | 2026.12.12 | `~/workspace/video-tools/.venv/bin/yt-dlp` (reference video download, sirf authorized/apne liye) |
| 2 | Whisper (faster-whisper) | Pehle se tha | 1.2.1 | `~/workspace/faceless-reel-studio/.venv` — transcription + word-by-word subtitles |
| 3-4 | FFmpeg | Pehle se tha | 9.1 | `/usr/bin/ffmpeg` — cuts, conversion, effects, loudness |
| 7-8 | Three.js | Naya install kiya | 0.188.0 | `~/workspace/video-tools/node_modules/three` — 3D scenes/animations code mein |
| 14 | HyperFrames | Pehle se tha | 0.10.58 | `~/workspace/faceless-reel-studio` mein npx se; env zaroori: `TMPDIR=$HOME/workspace/faceless-reel-studio/.tmp HYPERFRAMES_CACHE_DIR=/hf-cache-aivi` |

Node v24.22.1, npm 10.9.4, Python 3.12.3 bhi ready hain.

## 📥 Skills download hue (reference ke liye, abhi chalaye NAHI)

Ye community-made agent skills hain, official tools nahi. `~/workspace/video-tools/skills/` mein rakhe hain. Inke scripts chalane se pehle code check karna zaroori hai — bina check kiye koi script nahi chalega.

| # | Skill | Repo | Kya karta hai |
|---|---|---|---|
| 5 | Ghost Editor | github.com/kurbaitaev/ghost-editor | Talking-head video se reel; Mac-focused, paid agent chahiye |
| 6 | Claude Shorts | github.com/AgriciDaniel/claude-shorts | Lambe video se Shorts/Reels hisse; Remotion captions |
| 7-8 | Three.js Skills | github.com/cloudai-x/threejs-skills | Agent ko sahi Three.js 3D code likhna sikhata hai |
| 3-4 | FFmpeg Skill | github.com/kajisho5/ffmpeg-skill | ~41 FFmpeg tools: cut, captions, reframe, export |

## ⚠️ Nahi ho paya / pakka nahi mila

- **9-11 Motion Skills** (iart-ai/motion-skills): asal skill pack hai, lekin repo seedha confirm nahi hua, sirf listing mili — isliye download nahi kiya. Hamare paas HyperFrames + GSAP se motion graphics pehle se banta hai.
- **12-13 MotionClone** (blixvip/MotionClone): reference video ko HyperFrames project mein badalta hai, lekin repo ke gayab/404 hone ki report hai aur apna AI account/credits chahiye — bharosa karke install nahi kiya. Reference ka motion hum khud dekh kar apne code mein bana sakte hain.
- **15 Awesome Skills**: is naam ki ek pakki video collection nahi mili, kai alag lists hain (jaise clonn/awesome-agent-video-skills). Ye sirf list hai, tool nahi.

## Dusri list (21 Dec 2026) — Cinetic, Motion Maxxing, WhisperX, Beat Synced Edit, Reanimate

### ✅ Install + real test pass

| Tool | Repo | Version | Kahan / kese chalega | Test proof |
|---|---|---|---|---|
| WhisperX | m-bain/whisperX | 3.8.6 (torch 2.8.0+cpu) | `~/workspace/video-tools/whisperx-venv/bin/whisperx` — har word ka exact time, captions sync | Hindi 10s clip par 22 word timestamps JSON mein mile (Hindi alignment model `theainerd/Wav2Vec2-large-xlsr-hindi`); cached model ke saath 10s clip ≈48s CPU par |
| Beat Synced Edit | ZiadAbdelkarim/beat-synced-edit | MIT, librosa 1.0.1 + scenedetect 0.7.4 | `~/workspace/video-tools/beat-synced-edit/` (apna `.venv`) — gaana+footage do, beat par cut | Test beat track: tempo 117.5, 32 beats mile; 4 scene clips tag hue; plan+render se mp4 ban gaya |

WhisperX chalane ka sahi command (TMPDIR zaroori hai, `/tmp` chhota hai):
```bash
TMPDIR=$HOME/workspace/video-tools/.tmp OMP_NUM_THREADS=2 MKL_NUM_THREADS=2 \
~/workspace/video-tools/whisperx-venv/bin/whisperx <audio.wav> \
  --model tiny --device cpu --compute_type int8 --language hi \
  --batch_size 1 --threads 2 --output_dir <outdir> --output_format json
```
Note: tiny model ki transcript quality kam hai (galtiyaan aati hain) — caption kaam ke liye small/medium model lagega, CPU par slow hoga. Diarization (kon bola) ke liye Hugging Face token chahiye, woh nahi lagaya. Beat Synced Edit mein koi API key nahi hai.

### 📥 Skills install hue (guidance ready, syntax test pass)

| Skill | Repo | Kahan | Haalat |
|---|---|---|---|
| Cinetic | Leonxlnx/cinetic | `~/workspace/video-tools/skills/cinetic` (skill folder: `skills/cinetic-studio/`) | v3.0.0, MIT. Launch film/motion design ki direction guide + Python tools. Python scripts ka syntax check pass. Optional deps (numpy/scipy/skia-python/opencv) abhi install nahi — kuch tools unke bina adhoore rahenge. Claude Code/Codex plugin wala rasta humare paas nahi, skill folder hi install hai; HyperFrames ke saath use ho sakta hai |
| Motion Maxxing | Tejashmakwana/motionmaxxing | `~/workspace/video-tools/skills/motionmaxxing` | Apache-2.0, early release. Animation ko motion-designer jaisa banane ki guide + runtime/scripts. JS/Python syntax check pass. System Chrome nahi hai, HyperFrames ka headless Chrome hai — render usse chalega ya nahi, abhi untested. ElevenLabs key optional hai, nahi lagayi |

### ⚠️ Nahi ho paya

- **Reanimate** (reanimate/reanimate): Haskell library hai, maths/SVG animations ke liye. Repo reference ke liye `~/workspace/video-tools/reanimate/` mein clone hai, lekin machine par Haskell toolchain (ghc/cabal/stack), LaTeX, Inkscape, potrace — sab missing hain. Scratch se GHC + purane LTS resolver (lts-18.15) ke saath build kai GB download aur ghanton ka kaam hai, tight RAM par fail/OOM ka asal risk hai. Isliye install attempt nahi kiya. Maths animation chahiye toh maujooda motion-graphics pipeline (HyperFrames/GSAP/Three.js) se halka padega.

## Suraksha note
Koi password/API key nahi manga, koi paid service nahi jodi. Download hue skill code ko bina check kiye chalaya nahi jayega.
