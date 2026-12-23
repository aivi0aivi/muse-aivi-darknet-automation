#!/bin/bash
cd ~/workspace/faceless-reel-studio || exit 1
FILES=~/workspace/goals/startups-ke-liye-cyber-security-business/files
mkdir -p .tmp logs
export TMPDIR=~/workspace/faceless-reel-studio/.tmp HYPERFRAMES_CACHE_DIR=/hf-cache-aivi HYPERFRAMES_RENDER_DETACHED=1
for p in /hf-cache-aivi/chrome/chrome-headless-shell/*/chrome-headless-shell-linux64/chrome-headless-shell; do
  if [ -x "$p" ]; then CHROME_BIN="$p"; break; fi
done
export CHROME_BIN
exec 9>logs/render-queue.lock
echo "waiting for the lock $(date -u +%H:%M:%S) UTC"
flock 9
echo "v4 lock acquired $(date -u +%H:%M:%S) UTC"
cd scenes/drupal-long || exit 1
[ -f silent.mp4 ] && mv -f silent.mp4 silent-v3.mp4
timeout 7200 npx -y hyperframes@0.10.56 render --fps 24 --workers 2 --output silent.mp4
echo "render exit=$? $(date -u +%H:%M:%S) UTC"
if [ ! -s silent.mp4 ]; then echo "RENDER FAIL"; exit 1; fi
ffmpeg -y -v error -i silent.mp4 -i final.m4a -map 0:v -map 1:a -c:v copy -c:a copy -shortest "$FILES/AIVI-Long-Drupal-JSONAPI-Bina-Password-Data.mp4" || { echo "MIX FAIL"; exit 1; }
echo "DONE dur=$(ffprobe -v error -show_entries format=duration -of csv=p=0 "$FILES/AIVI-Long-Drupal-JSONAPI-Bina-Password-Data.mp4") size=$(stat -c%s "$FILES/AIVI-Long-Drupal-JSONAPI-Bina-Password-Data.mp4") md5=$(md5sum "$FILES/AIVI-Long-Drupal-JSONAPI-Bina-Password-Data.mp4" | cut -d' ' -f1)"
ffmpeg -i "$FILES/AIVI-Long-Drupal-JSONAPI-Bina-Password-Data.mp4" -af loudnorm=print_format=json -f null - 2>&1 | grep -E 'input_i|input_tp'
