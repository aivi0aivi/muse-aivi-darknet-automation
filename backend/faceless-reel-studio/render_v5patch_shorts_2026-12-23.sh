#!/bin/bash
cd ~/workspace/faceless-reel-studio || exit 1
FILES=~/workspace/goals/startups-ke-liye-cyber-security-business/files
mkdir -p .tmp logs
export TMPDIR=$HOME/workspace/faceless-reel-studio/.tmp HYPERFRAMES_CACHE_DIR=/hf-cache-aivi HYPERFRAMES_RENDER_DETACHED=1
for p in /hf-cache-aivi/chrome/chrome-headless-shell/*/chrome-headless-shell-linux64/chrome-headless-shell; do
  if [ -x "$p" ]; then CHROME_BIN="$p"; break; fi
done
export CHROME_BIN
exec 9>logs/render-queue.lock
echo "lock ka intezaar $(date +%H:%M:%S) IST"
flock 9
echo "v5patch lock mil gaya $(date +%H:%M:%S) IST"
render_one() {
  local dir="$1" out="$2"
  echo "=== $(date +%H:%M:%S) START $dir -> $out"
  ( cd "scenes/$dir" && rm -f silent.mp4 && timeout 7200 npx -y hyperframes@0.10.56 render --fps 24 --workers 2 --output silent.mp4 ) > "logs/render-$dir-v5patch.log" 2>&1
  if [ ! -s "scenes/$dir/silent.mp4" ]; then echo "RENDER FAIL $dir"; tail -5 "logs/render-$dir-v5patch.log"; return 1; fi
  ffmpeg -y -v error -i "scenes/$dir/silent.mp4" -i "scenes/$dir/final.m4a" -map 0:v -map 1:a -c:v copy -c:a copy -shortest "$FILES/$out" || { echo "MIX FAIL $dir"; return 1; }
  echo "DONE $dir dur=$(ffprobe -v error -show_entries format=duration -of csv=p=0 "$FILES/$out") size=$(stat -c%s "$FILES/$out") md5=$(md5sum "$FILES/$out" | cut -d' ' -f1)"
  ffprobe -v error -select_streams v:0 -show_entries stream=width,height,r_frame_rate -of csv=p=0 "$FILES/$out"
  ffmpeg -i "$FILES/$out" -af loudnorm=print_format=json -f null - 2>&1 | grep -E 'input_i|input_tp'
  echo "freeze check $dir:"
  ffmpeg -i "$FILES/$out" -vf "freezedetect=n=-60dB:d=2" -map 0:v -f null - 2>&1 | grep -E "freeze_(start|duration)" | head -10
  echo "freeze check khatam $dir"
}
render_one telegram-valleyrat-short AIVI-Short-Telegram-Order-File-ValleyRAT.mp4
render_one mailbird-short AIVI-Short-Mailbird-Official-Download-Malware.mp4
echo "=== V4 RENDER QUEUE KHATAM $(date +%H:%M:%S) IST"
