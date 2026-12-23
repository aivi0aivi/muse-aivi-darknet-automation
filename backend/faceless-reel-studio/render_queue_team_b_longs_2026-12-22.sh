#!/bin/bash
# AIVI Team B (clone) Long render queue — 22 Dec 2026, Boss order
# 'Put everyone who is pending to work'.
# Render order fixed (ONE render at a time, flock lock):
#   1. Team A: Fake MCP Long (running) -> Cisco Long (render_queue_fix.sh)
#   2. Team B Shorts: Google RCS Short -> WeChat Short
#      (render_queue_batch3_2026-12-22.sh, already waiting for the lock)
#   3. Team B Longs (THIS script): Ivanti Storm-3429 Long -> Drupal JSON:API Long
# QA first-3 + full PASS is required before every render; on QA FAIL the render stops.
# No final/upload without Final Check APPROVED. This script publishes nothing.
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
echo "Team B Long queue: Ivanti Long -> Drupal Long (after Team A + RCS/WeChat)"
exec 9>logs/render-queue.lock
echo "waiting for the render lock (Team A / RCS / WeChat first)..."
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
  local dir="$1" out="$2"
  echo "=== $(date -u +%H:%M:%S) START $dir -> $out"
  if [ -s "$FILES/$out" ] && [ "$FILES/$out" -nt "scenes/$dir/index.html" ]; then
    echo "SKIP $dir (output is newer than the composition, no duplicate render)"; return 0
  fi
  if ! node qa/aivi-qa.mjs "scenes/$dir" --width 1920 --height 1080 --first3 > "logs/qa-$dir-team-b-render-first3.log" 2>&1; then
    echo "QA FIRST3 FAIL $dir — render stopped"; tail -3 "logs/qa-$dir-team-b-render-first3.log"; return 1
  fi
  if ! node qa/aivi-qa.mjs "scenes/$dir" --width 1920 --height 1080 > "logs/qa-$dir-team-b-render-full.log" 2>&1; then
    echo "QA FULL FAIL $dir — render stopped"; tail -3 "logs/qa-$dir-team-b-render-full.log"; return 1
  fi
  echo "QA PASS $dir (first3 + full)"
  wait_no_render
  ( cd "scenes/$dir" && rm -f silent.mp4 && timeout 7200 npx -y hyperframes@0.10.56 render --fps 24 --workers 2 --output silent.mp4 ) > "logs/render-$dir.log" 2>&1
  if [ ! -s "scenes/$dir/silent.mp4" ]; then echo "RENDER FAIL $dir"; tail -5 "logs/render-$dir.log"; return 1; fi
  ffmpeg -y -v error -i "scenes/$dir/silent.mp4" -i "scenes/$dir/final.m4a" -map 0:v -map 1:a -c:v copy -c:a copy -shortest "$FILES/$out" || { echo "MIX FAIL $dir"; return 1; }
  local dur; dur=$(ffprobe -v error -show_entries format=duration -of csv=p=0 "$FILES/$out")
  echo "DONE $dir dur=$dur size=$(stat -c%s "$FILES/$out") — Final Check APPROVED still pending, no upload"
  ffprobe -v error -show_entries stream=codec_type,width,height -show_entries format=duration -of compact "$FILES/$out"
  ffmpeg -i "$FILES/$out" -af loudnorm=print_format=json -f null - 2>&1 | grep -E 'input_i|input_tp' | head -2
}

render_one ivanti-long AIVI-Long-Ivanti-Storm3429-App-Chabi-Chori.mp4
render_one drupal-long AIVI-Long-Drupal-JSONAPI-Bina-Password-Data.mp4
echo "=== TEAM B LONG QUEUE DONE $(date -u +%H:%M:%S) UTC"
