# Faceless Animated Fact Reel Studio (1080x1920)

## Folders
- `voice/` — put your voiceover here (mp3/wav)
- `assets/` — fonts/, music/, sfx/
- `scenes/` — scene SVG/HTML files
- `exports/` — final MP4 goes here
- `test-reel/` — HyperFrames test project (3s test render already done)

## Tools (all free)
- FFmpeg 8.1.2 — video/audio processing
- Whisper (faster-whisper, in `.venv/`) — word-by-word captions, tiny model already downloaded (`.whisper-models/`)
- HyperFrames v0.10.56 — HTML + GSAP animation renderer (`npx hyperframes`)
- Fonts: Noto Sans Regular/Bold (`assets/fonts/`)
- Music: 2 soft pad loops (`assets/music/`), SFX: whoosh, click, pop (`assets/sfx/`) — generated in-house, copyright-free

## Render command (env required on this machine)
```bash
cd ~/workspace/faceless-reel-studio/test-reel
TMPDIR=$HOME/workspace/faceless-reel-studio/.tmp HYPERFRAMES_CACHE_DIR=/hf-cache-aivi npx -y hyperframes render --output ../exports/test-render-3s.mp4
```
Note: /tmp is small and home is group-writable, so these two env vars are needed for every render/check.

## Whisper captions
```bash
cd ~/workspace/faceless-reel-studio
.venv/bin/python -c "from faster_whisper import WhisperModel; m=WhisperModel('tiny',device='cpu',compute_type='int8',download_root='.whisper-models'); segs,info=m.transcribe('voice/voiceover.mp3',word_timestamps=True); [print(w.start,w.end,w.word) for s in segs for w in s.words]"
```

## Workflow (every reel)
1. Topic research — 5 verified facts with sources
2. 45-60s Hinglish script, 8-12 scenes, strong hook
3. Every scene is a layered SVG illustration in code (no AI images)
4. GSAP animation: parallax, camera push, character movement — timed to the voiceover
5. Word-by-word captions at the top, key words highlighted
6. Soft music + SFX under the voice, export to `exports/`
