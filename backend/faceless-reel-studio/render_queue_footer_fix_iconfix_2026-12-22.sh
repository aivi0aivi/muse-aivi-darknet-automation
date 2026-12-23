#!/bin/bash
# AIVI footer-fix Shorts render queue (22 Dec 2026 ~15:15 IST, Boss order)
# Priority order PAKKA: 23 Dec iPhone -> 24 Dec Fake MCP Short -> 25 Dec Bitcoin -> 27 Dec Drupal
# Composition chaaron ki QA PASS hai (qa-motion-fix-full-2026-12-22.txt har scene dir mein),
# footer grep 0, Style 2 Dark Neon, Voice 1 audio wahi scenes/<dir>/audio/final.m4a.
# Render lock Team A ke paas tha (Fake MCP Long) isliye ye script launch nahi ki gayi thi;
# jab launch hogi toh flock par intezaar karegi — EK samay par EK hi render, parallel kabhi nahi.
# Purani footer wali MP4 backup: goal hidden_files/footer-fix-backup-2026-12-22/
#   *-OLD-FOOTER-DO-NOT-UPLOAD.mp4 (sha256 match verify). Overwrite se pehle backup check lazmi.
# Kuch upload/publish/Drive-update NAHI hoga. Render ke baad Final Check poora recheck,
# APPROVED bina slot/upload nahi. Footer wali purani file kabhi upload nahi hogi.
# SKIP udaharan: SKIP=batch5-iphone bash render_queue_footer_fix_2026-12-22.sh
cd ~/workspace/faceless-reel-studio || exit 1
GOAL=~/workspace/goals/startups-ke-liye-cyber-security-business
FILES=$GOAL/files
BACKUP=$GOAL/hidden_files/footer-fix-backup-2026-12-22
mkdir -p .tmp logs "$BACKUP"
export TMPDIR=~/workspace/faceless-reel-studio/.tmp HYPERFRAMES_CACHE_DIR=/hf-cache-aivi

if [ -z "$CHROME_BIN" ] || [ ! -x "$CHROME_BIN" ]; then
  for p in /hf-cache-aivi/chrome/chrome-headless-shell/*/chrome-headless-shell-linux64/chrome-headless-shell; do
    if [ -x "$p" ]; then CHROME_BIN="$p"; break; fi
  done
fi
if [ -z "$CHROME_BIN" ] || [ ! -x "$CHROME_BIN" ]; then
  echo "Chrome nahi mila — hyperframes khud download karega"
fi
export CHROME_BIN
echo "CHROME_BIN=$CHROME_BIN"

# Render lock ka intezaar (blocking flock) — dusri queue/render ke saath parallel nahi.
exec 9>logs/render-queue.lock
echo "render lock ka intezaar... $(date '+%F %T')"
flock 9
echo "render lock mil gaya (pid $$) $(date '+%F %T')"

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
    if [ "$waited" = "0" ]; then echo "WAIT: dusra render chal raha hai..."; fi
    sleep 20; waited=$((waited + 20))
    if [ $((waited % 300)) = "0" ]; then echo "WAIT: abhi bhi render chal raha hai (${waited}s) $(date '+%T')"; fi
  done
  if [ "$waited" != "0" ]; then echo "WAIT khatam (${waited}s)"; fi
}

render_one() {
  local dir="$1" out="$2"
  case ",$SKIP," in *",$dir,"*) echo "=== SKIP $dir"; return 0;; esac
  echo "=== $(date '+%F %T') START $dir -> $out"
  # Footer grep gate
  if grep -qi "HINDI MEIN" "scenes/$dir/index.html"; then
    echo "FOOTER MILA $dir — render band"; return 1
  fi
  # QA gate: first3 + full, PASS bina render nahi
  if ! node qa/aivi-qa.mjs "scenes/$dir" --first3 > "logs/qa-$dir-footerfix-first3.log" 2>&1; then
    echo "QA FIRST3 FAIL $dir — render band"; tail -3 "logs/qa-$dir-footerfix-first3.log"; return 1
  fi
  if ! node qa/aivi-qa.mjs "scenes/$dir" > "logs/qa-$dir-footerfix-full.log" 2>&1; then
    echo "QA FULL FAIL $dir — render band"; tail -3 "logs/qa-$dir-footerfix-full.log"; return 1
  fi
  echo "QA PASS $dir (first3 + full)"
  [ -s "scenes/$dir/audio/final.m4a" ] || { echo "AUDIO NAHI $dir"; return 1; }
  # Overwrite se pehle purani footer file backup pakka
  local base="${out%.mp4}"
  if [ -f "$FILES/$out" ] && [ ! -f "$BACKUP/$base-OLD-FOOTER-DO-NOT-UPLOAD.mp4" ]; then
    cp "$FILES/$out" "$BACKUP/$base-OLD-FOOTER-DO-NOT-UPLOAD.mp4" || return 1
    echo "backup banaya: $BACKUP/$base-OLD-FOOTER-DO-NOT-UPLOAD.mp4"
  fi
  wait_no_render
  ( cd "scenes/$dir" && rm -f silent.mp4 && timeout 7200 npx -y hyperframes@0.10.56 render --fps 24 --workers 2 --output silent.mp4 ) > "logs/render-$dir-footerfix.log" 2>&1
  if [ ! -s "scenes/$dir/silent.mp4" ]; then echo "RENDER FAIL $dir"; tail -5 "logs/render-$dir-footerfix.log"; return 1; fi
  ffmpeg -y -v error -i "scenes/$dir/silent.mp4" -i "scenes/$dir/audio/final.m4a" \
    -map 0:v -map 1:a -c:v copy -c:a copy -shortest "$FILES/$out" || { echo "MIX FAIL $dir"; return 1; }
  mkdir -p "scenes/$dir/frames-new"
  local dur; dur=$(ffprobe -v error -show_entries format=duration -of csv=p=0 "$FILES/$out")
  local t
  for t in 3 30 60; do
    if [ "$(echo "$t < $dur" | bc)" = "1" ]; then
      ffmpeg -y -v error -ss $t -i "$FILES/$out" -frames:v 1 -vf scale=540:-1 "scenes/$dir/frames-new/f$t.jpg"
    fi
  done
  ffmpeg -y -v error -ss "$(echo "$dur - 3" | bc)" -i "$FILES/$out" -frames:v 1 -vf scale=540:-1 "scenes/$dir/frames-new/fend.jpg"
  ffmpeg -y -v error -i "$FILES/$out" -vf "fps=1/20,scale=360:-1,tile=5x4" -frames:v 1 "scenes/$dir/frames-new/contact.jpg" 2>/dev/null
  echo "DONE $dir dur=$dur size=$(stat -c%s "$FILES/$out")"
  ffprobe -v error -show_entries stream=codec_type,width,height -show_entries format=duration -of compact "$FILES/$out"
  ffmpeg -i "$FILES/$out" -af loudnorm=print_format=json -f null - 2>&1 | grep -E 'input_i|input_tp' | head -2
  md5sum "$FILES/$out"
  echo "RECHECK-READY $dir $out dur=$dur — Final Check poora recheck baki, verdict pending, upload nahi"
}

# Priority order PAKKA 23 -> 24 -> 25 -> 27 (slot tareekh ke hisaab se)
render_one batch5-iphone          AIVI-Short-iPhone-Private-Relay-IP-Leak.mp4
render_one batch2-fake-mcp-short  AIVI-Short-Fake-MCP-Crypto-Chori.mp4
render_one batch1-bitcoin-short   AIVI-Short-Bitcoin-Taproot-Private-Key.mp4
render_one batch2-drupal-short    AIVI-Short-Drupal-API-Data-Bahar.mp4
echo "=== FOOTER-FIX QUEUE KHATAM $(date '+%F %T') — chaaron Final Check recheck baki, kuch upload nahi hua"
