#!/bin/bash
# Batch 4 render queue 22 Dec 2026: Ivanti Long -> Ivanti Short -> Linux Dirty Wrap Short
# Ek samay ek render (flock), QA first3+full PASS bina render nahi, publish nahi.
cd ~/workspace/faceless-reel-studio || exit 1
FILES=~/workspace/goals/startups-ke-liye-cyber-security-business/files
mkdir -p .tmp logs
export TMPDIR=~/workspace/faceless-reel-studio/.tmp HYPERFRAMES_CACHE_DIR=/hf-cache-aivi
if [ -z "$CHROME_BIN" ] || [ ! -x "$CHROME_BIN" ]; then
  for p in /hf-cache-aivi/chrome/chrome-headless-shell/*/chrome-headless-shell-linux64/chrome-headless-shell; do
    if [ -x "$p" ]; then CHROME_BIN="$p"; break; fi
  done
fi
export CHROME_BIN
exec 9>logs/render-queue.lock
flock 9
echo "lock mil gaya $(date -u +%H:%M:%S) UTC"
render_one() {
  local dir="$1" out="$2" w="$3" h="$4"
  echo "=== $(date -u +%H:%M:%S) START $dir -> $out"
  if [ -s "$FILES/$out" ] && [ "$FILES/$out" -nt "scenes/$dir/index.html" ]; then
    echo "SKIP $dir (output naya hai)"; return 0
  fi
  if [ ! -s "scenes/$dir/index.html" ] || [ ! -s "scenes/$dir/final.m4a" ]; then
    echo "TAIYAAR NAHI $dir (index/final.m4a missing) — skip"; return 1
  fi
  node qa/aivi-qa.mjs "scenes/$dir" --width "$w" --height "$h" --first3 > "logs/qa-$dir-batch4render-first3.log" 2>&1 || { echo "QA FIRST3 FAIL $dir"; tail -3 "logs/qa-$dir-batch4render-first3.log"; return 1; }
  node qa/aivi-qa.mjs "scenes/$dir" --width "$w" --height "$h" > "logs/qa-$dir-batch4render-full.log" 2>&1 || { echo "QA FULL FAIL $dir"; tail -3 "logs/qa-$dir-batch4render-full.log"; return 1; }
  echo "QA PASS $dir"
  ( cd "scenes/$dir" && rm -f silent.mp4 && timeout 7200 npx -y hyperframes@0.10.56 render --fps 24 --workers 2 --output silent.mp4 ) > "logs/render-$dir.log" 2>&1
  if [ ! -s "scenes/$dir/silent.mp4" ]; then echo "RENDER FAIL $dir"; tail -5 "logs/render-$dir.log"; return 1; fi
  ffmpeg -y -v error -i "scenes/$dir/silent.mp4" -i "scenes/$dir/final.m4a" -map 0:v -map 1:a -c:v copy -c:a copy -shortest "$FILES/$out" || { echo "MIX FAIL $dir"; return 1; }
  echo "DONE $dir dur=$(ffprobe -v error -show_entries format=duration -of csv=p=0 "$FILES/$out") size=$(stat -c%s "$FILES/$out") md5=$(md5sum "$FILES/$out" | cut -d' ' -f1)"
  ffmpeg -i "$FILES/$out" -af loudnorm=print_format=json -f null - 2>&1 | grep -E 'input_i|input_tp' | head -2
}
render_one ivanti-long AIVI-Long-Ivanti-Storm3429-App-Chabi-Chori.mp4 1920 1080
# Shorts taiyaari subagent kar raha hai; jab tak ready na hon, intezaar max 45 min
for i in $(seq 1 90); do
  if [ -s scenes/ivanti-short/index.html ] && [ -s scenes/ivanti-short/final.m4a ] && [ -s scenes/linux-dirty-wrap-short/index.html ] && [ -s scenes/linux-dirty-wrap-short/final.m4a ]; then break; fi
  echo "Shorts taiyaari ka intezaar... $i"; sleep 30
done
render_one ivanti-short AIVI-Short-Ivanti-Storm3429-App-Chabi-Chori.mp4 1080 1920
render_one linux-dirty-wrap-short AIVI-Short-Linux-Dirty-Wrap-Kernel-Khatra.mp4 1080 1920
echo "=== BATCH4 RENDER QUEUE KHATAM $(date -u +%H:%M:%S) UTC"
