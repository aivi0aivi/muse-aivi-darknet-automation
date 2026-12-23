#!/bin/bash
# W3C Short render — after QA 27/27 PASS, render lock queue (one at a time)
cd ~/workspace/faceless-reel-studio || exit 1
mkdir -p .tmp logs
export TMPDIR=$HOME/workspace/faceless-reel-studio/.tmp HYPERFRAMES_CACHE_DIR=/hf-cache-aivi
if [ -z "$CHROME_BIN" ] || [ ! -x "$CHROME_BIN" ]; then
  for p in /hf-cache-aivi/chrome/chrome-headless-shell/*/chrome-headless-shell-linux64/chrome-headless-shell; do
    if [ -x "$p" ]; then CHROME_BIN="$p"; break; fi
  done
fi
export CHROME_BIN
echo "waiting for the render lock $(date +%H:%M:%S)"
exec 9>logs/render-queue.lock
flock -w 10800 9 || { echo "LOCK TIMEOUT"; exit 1; }
echo "lock acquired $(date +%H:%M:%S)"
cd scenes/w3c-validator-short || exit 1
rm -f silent.mp4
timeout 7200 npx -y hyperframes@0.10.56 render --fps 30 --workers 2 --output silent.mp4
echo "render exit=$? $(date +%H:%M:%S)"
ls -la silent.mp4 || exit 1
OUT=~/workspace/goals/startups-ke-liye-cyber-security-business/files/AIVI-Short-W3C-HTML-Validator-Hack.mp4
ffmpeg -y -v error -i silent.mp4 -i audio/final.m4a -map 0:v -map 1:a -c:v copy -c:a aac -b:a 160k -shortest "$OUT" || exit 1
ffprobe -v error -show_entries format=duration,size -show_entries stream=codec_type,width,height,r_frame_rate -of default=noprint_wrappers=1 "$OUT"
md5sum "$OUT"
mkdir -p frames
for t in 1.5 4 8 12 16 20 24 27 31 35 39 42 46 50 54 57 61 65 69 73 77 80 84 88 91 95 98; do
  ffmpeg -y -v error -ss $t -i "$OUT" -frames:v 1 -vf scale=270:480 frames/f_$t.jpg
done
ffmpeg -y -v error -pattern_type glob -i 'frames/f_*.jpg' -filter_complex tile=7x4:margin=6:padding=4 frames/contact.jpg
ffmpeg -i "$OUT" -af loudnorm=print_format=json -f null - 2>&1 | tail -15
echo "DONE $(date +%H:%M:%S)"
