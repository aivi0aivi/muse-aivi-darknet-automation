#!/bin/bash
# AI Agents Hacking series 5 Long render queue — night of 22 Dec 2026, Boss order
# ONE render at a time (flock logs/render-queue.lock); no render without QA first3+full PASS.
# Render detached: HYPERFRAMES_RENDER_DETACHED=1 + setsid (its own process group).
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
export CHROME_BIN HYPERFRAMES_RENDER_DETACHED=1
echo "CHROME_BIN=$CHROME_BIN $(date -u +%H:%M:%S) UTC"
echo "AI Agent series queue: Part1 -> Part2 -> Part3 -> Part4 -> Part5"
exec 9>logs/render-queue.lock
echo "waiting for the render lock..."
flock 9
echo "queue lock acquired (pid $$) $(date -u +%H:%M:%S) UTC"

render_one() {
  local dir="$1" out="$2"
  echo "=== $(date -u +%H:%M:%S) START $dir -> $out"
  if [ -s "$FILES/$out" ] && [ "$FILES/$out" -nt "scenes/$dir/index.html" ]; then
    echo "SKIP $dir (output is newer than the composition, no duplicate render)"; return 0
  fi
  if [ ! -s "scenes/$dir/index.html" ] || [ ! -s "scenes/$dir/final.m4a" ]; then
    echo "NOT READY $dir (index/final.m4a missing) — skip"; return 1
  fi
  node qa/aivi-qa.mjs "scenes/$dir" --width 1920 --height 1080 --first3 > "logs/qa-$dir-nightrender-first3.log" 2>&1 || { echo "QA FIRST3 FAIL $dir — render stopped"; tail -3 "logs/qa-$dir-nightrender-first3.log"; return 1; }
  node qa/aivi-qa.mjs "scenes/$dir" --width 1920 --height 1080 > "logs/qa-$dir-nightrender-full.log" 2>&1 || { echo "QA FULL FAIL $dir — render stopped"; tail -3 "logs/qa-$dir-nightrender-full.log"; return 1; }
  echo "QA PASS $dir (first3 + full)"
  ( cd "scenes/$dir" && rm -f silent.mp4 && setsid -w env HYPERFRAMES_RENDER_DETACHED=1 timeout 7200 npx -y hyperframes@0.10.56 render --fps 24 --workers 2 --output silent.mp4 ) > "logs/render-$dir-night.log" 2>&1
  if [ ! -s "scenes/$dir/silent.mp4" ]; then echo "RENDER FAIL $dir"; tail -5 "logs/render-$dir-night.log"; return 1; fi
  ffmpeg -y -v error -i "scenes/$dir/silent.mp4" -i "scenes/$dir/final.m4a" -map 0:v -map 1:a -c:v copy -c:a copy -shortest "$FILES/$out" || { echo "MIX FAIL $dir"; return 1; }
  echo "DONE $dir dur=$(ffprobe -v error -show_entries format=duration -of csv=p=0 "$FILES/$out") size=$(stat -c%s "$FILES/$out") md5=$(md5sum "$FILES/$out" | cut -d' ' -f1) — Final Check APPROVED still pending, no upload"
  ffprobe -v error -show_entries stream=codec_type,width,height -show_entries format=duration -of compact "$FILES/$out"
  ffmpeg -i "$FILES/$out" -af loudnorm=print_format=json -f null - 2>&1 | grep -E 'input_i|input_tp' | head -2
}

render_one ai-agent-part1 AIVI-Long-AI-Agent-Hacking-Part1-Dimaag-Haath-Loop.mp4
render_one ai-agent-part2 AIVI-Long-AI-Agent-Bug-Bounty-Part2-Asli-Sach.mp4
render_one ai-agent-part3 AIVI-Long-Skill-File-MCP-Part3-Agent-Ko-Tool-Sikhao.mp4
render_one ai-agent-part4 AIVI-Long-AI-Model-Choice-Part4-Galat-Choice-Paisa-Waste.mp4
render_one ai-agent-part5 AIVI-Long-AI-Agent-Roadmap-Part5-Pehle-Safety.mp4
echo "=== AI AGENT SERIES RENDER QUEUE DONE $(date -u +%H:%M:%S) UTC"
