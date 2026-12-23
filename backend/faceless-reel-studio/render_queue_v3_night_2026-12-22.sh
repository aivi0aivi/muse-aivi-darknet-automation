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
flock 9
echo "v3 lock mil gaya $(date -u +%H:%M:%S) UTC"
# Mailbird v2 render khatam hone ke baad hi patch (lock usi ke paas tha)
cp scenes/mailbird-short/index.html scenes/mailbird-short/index-v2.html
python3 motion_patch3.py mailbird-short
sed -i 's/const o{v:0}/const o={v:0}/g' scenes/mailbird-short/index.html
render_one() {
  local dir="$1" out="$2" w="$3" h="$4"
  echo "=== $(date -u +%H:%M:%S) START $dir -> $out"
  node qa/aivi-qa.mjs "scenes/$dir" --width "$w" --height "$h" --first3 > "logs/qa-$dir-v3render-first3.log" 2>&1 || { echo "QA FIRST3 FAIL $dir"; tail -3 "logs/qa-$dir-v3render-first3.log"; return 1; }
  node qa/aivi-qa.mjs "scenes/$dir" --width "$w" --height "$h" > "logs/qa-$dir-v3render-full.log" 2>&1 || { echo "QA FULL FAIL $dir"; tail -3 "logs/qa-$dir-v3render-full.log"; return 1; }
  echo "QA PASS $dir"
  ( cd "scenes/$dir" && rm -f silent.mp4 && timeout 7200 npx -y hyperframes@0.10.56 render --fps 24 --workers 2 --output silent.mp4 ) > "logs/render-$dir-v3.log" 2>&1
  if [ ! -s "scenes/$dir/silent.mp4" ]; then echo "RENDER FAIL $dir"; tail -5 "logs/render-$dir-v3.log"; return 1; fi
  ffmpeg -y -v error -i "scenes/$dir/silent.mp4" -i "scenes/$dir/final.m4a" -map 0:v -map 1:a -c:v copy -c:a copy -shortest "$FILES/$out" || { echo "MIX FAIL $dir"; return 1; }
  echo "DONE $dir dur=$(ffprobe -v error -show_entries format=duration -of csv=p=0 "$FILES/$out") size=$(stat -c%s "$FILES/$out") md5=$(md5sum "$FILES/$out" | cut -d' ' -f1)"
  ffmpeg -i "$FILES/$out" -af loudnorm=print_format=json -f null - 2>&1 | grep -E 'input_i|input_tp' | head -2
}
render_one telegram-valleyrat-short AIVI-Short-Telegram-Order-File-ValleyRAT.mp4 1080 1920
render_one mailbird-short AIVI-Short-Mailbird-Official-Download-Malware.mp4 1080 1920
render_one ivanti-long AIVI-Long-Ivanti-Storm3429-App-Chabi-Chori.mp4 1920 1080
render_one drupal-long AIVI-Long-Drupal-JSONAPI-Bina-Password-Data.mp4 1920 1080
echo "=== V3 RENDER QUEUE KHATAM $(date -u +%H:%M:%S) UTC"
