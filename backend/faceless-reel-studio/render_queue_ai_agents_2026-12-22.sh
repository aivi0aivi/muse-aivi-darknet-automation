#!/bin/bash
# AI Agents in Hacking series 5 longs render queue — Boss order, night of 22 Dec 2026.
# One render at a time (flock logs/render-queue.lock); no render without QA PASS, no publishing.
cd ~/workspace/faceless-reel-studio || exit 1
FILES=~/workspace/goals/startups-ke-liye-cyber-security-business/files
mkdir -p .tmp logs
export TMPDIR=~/workspace/faceless-reel-studio/.tmp HYPERFRAMES_CACHE_DIR=/hf-cache-aivi HYPERFRAMES_RENDER_DETACHED=1
if [ -z "$CHROME_BIN" ] || [ ! -x "$CHROME_BIN" ]; then
  for p in /hf-cache-aivi/chrome/chrome-headless-shell/*/chrome-headless-shell-linux64/chrome-headless-shell; do
    if [ -x "$p" ]; then CHROME_BIN="$p"; break; fi
  done
fi
export CHROME_BIN
echo "queue start $(date -u +%H:%M:%S) UTC, waiting for the lock..."
exec 9>logs/render-queue.lock
flock 9
echo "lock acquired $(date -u +%H:%M:%S) UTC"
render_one() {
  local dir="$1" out="$2"
  echo "=== $(date -u +%H:%M:%S) START $dir -> $out"
  if [ -s "$FILES/$out" ] && [ "$FILES/$out" -nt "scenes/$dir/index.html" ]; then
    echo "SKIP $dir (output is new)"; return 0
  fi
  if [ ! -s "scenes/$dir/index.html" ] || [ ! -s "scenes/$dir/final.m4a" ]; then
    echo "NOT READY $dir (index/final.m4a missing) — skip"; return 1
  fi
  # QA: if the night full log is newer than index and PASS, accept it; otherwise re-run QA
  local qalog="logs/qa-$dir-night-full.log"
  if [ -s "$qalog" ] && [ "$qalog" -nt "scenes/$dir/index.html" ] && grep -q "QA RESULT: PASS" "$qalog"; then
    echo "QA PASS $dir (night full log)"
  else
    node qa/aivi-qa.mjs "scenes/$dir" --width 1920 --height 1080 --first3 > "logs/qa-$dir-render-first3.log" 2>&1 || { echo "QA FIRST3 FAIL $dir"; tail -3 "logs/qa-$dir-render-first3.log"; return 1; }
    node qa/aivi-qa.mjs "scenes/$dir" --width 1920 --height 1080 > "logs/qa-$dir-render-full.log" 2>&1 || { echo "QA FULL FAIL $dir"; tail -3 "logs/qa-$dir-render-full.log"; return 1; }
    echo "QA PASS $dir"
  fi
  ( cd "scenes/$dir" && rm -f silent.mp4 && timeout 7200 npx -y hyperframes@0.10.56 render --fps 24 --workers 2 --output silent.mp4 ) > "logs/render-$dir.log" 2>&1
  if [ ! -s "scenes/$dir/silent.mp4" ]; then echo "RENDER FAIL $dir"; tail -5 "logs/render-$dir.log"; return 1; fi
  ffmpeg -y -v error -i "scenes/$dir/silent.mp4" -i "scenes/$dir/final.m4a" -map 0:v -map 1:a -c:v copy -c:a copy -shortest "$FILES/$out" || { echo "MIX FAIL $dir"; return 1; }
  echo "DONE $dir dur=$(ffprobe -v error -show_entries format=duration -of csv=p=0 "$FILES/$out") size=$(stat -c%s "$FILES/$out") md5=$(md5sum "$FILES/$out" | cut -d' ' -f1)"
  ffmpeg -i "$FILES/$out" -af loudnorm=print_format=json -f null - 2>&1 | grep -E 'input_i|input_tp' | head -2
}
render_one ai-agent-part1 AIVI-Long-AI-Agent-Hacking-Part1-Dimaag-Haath-Loop.mp4
render_one ai-agent-part2 AIVI-Long-AI-Agent-Bug-Bounty-Part2-Asli-Sach.mp4
render_one ai-agent-part3 AIVI-Long-Skill-File-MCP-Part3-Agent-Ko-Tool-Sikhao.mp4
render_one ai-agent-part4 AIVI-Long-AI-Model-Choice-Part4-Galat-Choice-Paisa-Waste.mp4
render_one ai-agent-part5 AIVI-Long-AI-Agent-Roadmap-Part5-Pehle-Safety.mp4
echo "=== AI AGENTS RENDER QUEUE DONE $(date -u +%H:%M:%S) UTC"
