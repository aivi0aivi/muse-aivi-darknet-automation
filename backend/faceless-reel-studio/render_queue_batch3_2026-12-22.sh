#!/bin/bash
# AIVI Batch 3 (22 Dec 2026) render queue: Google RCS Short -> WeChat Short.
# The Cisco Long is already in render_queue_fix.sh — no duplicate; if that
# queue finishes and the Cisco Long still has no new render (old output),
# then this queue will render it. ONE render at a time: flock + wait loop.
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
echo "CHROME_BIN=$CHROME_BIN $(date -u +%H:%M:%S) UTC"
# Note the Cisco Long old output mtime (skip if the queue made it newer)
CISCO_BEFORE=$(stat -c %Y "$FILES/AIVI-Long-Cisco-Firewall-VPN-Khatra.mp4" 2>/dev/null || echo 0)
echo "cisco long output mtime before=$CISCO_BEFORE"
exec 9>logs/render-queue.lock
echo "waiting for the render lock (will wait if another queue is running)..."
flock 9
echo "queue lock acquired (pid $$) $(date -u +%H:%M:%S) UTC"

other_render_running() {
  local pid
  for pid in $(pgrep -f '(^|/)hyperframes render --fps' 2>/dev/null); do
    if [ "$pid" != "$$" ] && [ "$pid" != "$PPID" ]; then return 0; fi
  done
  return 1
}
wait_no_render() {
  local waited=0
  while other_render_running; do
    if [ "$waited" = "0" ]; then echo "WAIT: another render is running..."; fi
    sleep 20; waited=$((waited + 20))
    if [ $((waited % 300)) = "0" ]; then echo "WAIT: a render is still running (${waited}s) $(date -u +%H:%M:%S)"; fi
  done
  if [ "$waited" != "0" ]; then echo "WAIT done (${waited}s)"; fi
}

render_one() {
  local dir="$1" audio="$2" out="$3" w="$4"
  echo "=== $(date -u +%H:%M:%S) START $dir -> $out"
  if [ "$w" = "1920" ]; then QAARGS="--width 1920 --height 1080"; else QAARGS=""; fi
  if ! node qa/aivi-qa.mjs "scenes/$dir" $QAARGS > "logs/qa-$dir-batch3render.log" 2>&1; then
    echo "QA FAIL $dir — render stopped"; tail -3 "logs/qa-$dir-batch3render.log"; return 1
  fi
  echo "QA PASS $dir"
  wait_no_render
  ( cd "scenes/$dir" && rm -f silent.mp4 && npx -y hyperframes@0.10.56 render --fps 24 --workers 2 --output silent.mp4 ) > "logs/render-$dir.log" 2>&1
  if [ ! -s "scenes/$dir/silent.mp4" ]; then echo "RENDER FAIL $dir"; tail -5 "logs/render-$dir.log"; return 1; fi
  ffmpeg -y -v error -i "scenes/$dir/silent.mp4" -i "$audio" -map 0:v -map 1:a -c:v copy -c:a copy -shortest "$FILES/$out" || { echo "MIX FAIL $dir"; return 1; }
  local dur; dur=$(ffprobe -v error -show_entries format=duration -of csv=p=0 "$FILES/$out")
  echo "DONE $dir dur=$dur size=$(stat -c%s "$FILES/$out")"
  ffprobe -v error -show_entries stream=codec_type,width,height -show_entries format=duration -of compact "$FILES/$out"
  ffmpeg -i "$FILES/$out" -af loudnorm=print_format=json -f null - 2>&1 | grep -E 'input_i|input_tp' | head -2
}

# Cisco Long: skip if another queue rendered it new, otherwise render it here
CISCO_AFTER=$(stat -c %Y "$FILES/AIVI-Long-Cisco-Firewall-VPN-Khatra.mp4" 2>/dev/null || echo 0)
if [ "$CISCO_AFTER" -gt "$CISCO_BEFORE" ] || [ "$CISCO_AFTER" -gt 1797930000 ]; then
  echo "=== SKIP fix-cisco-long (new render done by another queue, mtime $CISCO_BEFORE -> $CISCO_AFTER)"
else
  echo "=== Cisco Long has no new render — the Batch 3 queue will render it"
  render_one fix-cisco-long scenes/batch4-cisco-long/audio/final.m4a AIVI-Long-Cisco-Firewall-VPN-Khatra.mp4 1920
fi
render_one google-rcs-short scenes/google-rcs-short/final.m4a AIVI-Short-Google-Messages-RCS-Zero-Click.mp4 1080
render_one wechat-short scenes/wechat-short/final.m4a AIVI-Short-WeChat-Friend-Request-Zero-Click.mp4 1080
echo "=== BATCH3 QUEUE DONE $(date -u +%H:%M:%S) UTC"
