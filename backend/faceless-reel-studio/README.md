# Faceless Animated Fact Reel Studio (1080x1920)

## Folders
- `voice/` — apna voiceover yahan rakho (mp3/wav)
- `assets/` — fonts/, music/, sfx/
- `scenes/` — scene SVG/HTML files
- `exports/` — final MP4 yahan
- `test-reel/` — HyperFrames test project (3s test render ho chuka hai)

## Tools (sab free)
- FFmpeg 8.1.2 — video/audio processing
- Whisper (faster-whisper, `.venv/` mein) — word-by-word captions, tiny model download ho chuka hai (`.whisper-models/`)
- HyperFrames v0.10.56 — HTML + GSAP animation renderer (`npx hyperframes`)
- Fonts: Noto Sans Regular/Bold (`assets/fonts/`)
- Music: 2 soft pad loops (`assets/music/`), SFX: whoosh, click, pop (`assets/sfx/`) — khud generate kiye, copyright-free

## Render command (is machine ke liye zaroori env)
```bash
cd ~/workspace/faceless-reel-studio/test-reel
TMPDIR=$HOME/workspace/faceless-reel-studio/.tmp HYPERFRAMES_CACHE_DIR=/hf-cache-aivi npx -y hyperframes render --output ../exports/test-render-3s.mp4
```
Note: /tmp chhota hai aur home group-writable hai, isliye ye do env vars har render/check mein chahiye.

## Whisper captions
```bash
cd ~/workspace/faceless-reel-studio
.venv/bin/python -c "from faster_whisper import WhisperModel; m=WhisperModel('tiny',device='cpu',compute_type='int8',download_root='.whisper-models'); segs,info=m.transcribe('voice/voiceover.mp3',word_timestamps=True); [print(w.start,w.end,w.word) for s in segs for w in s.words]"
```

## Workflow (har reel)
1. Topic research — 5 verified facts sources ke saath
2. 45-60s Hinglish script, 8-12 scenes, strong hook
3. Har scene layered SVG illustration code mein (AI image nahi)
4. GSAP animation: parallax, camera push, character movement — voiceover timing par
5. Word-by-word captions upar, key words highlighted
6. Soft music + SFX voice ke neeche, export `exports/`
