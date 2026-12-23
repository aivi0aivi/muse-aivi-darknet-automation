#!/bin/bash
# AIVI REJECTED backlog render queue (22 Dec 2026, ready after the QA Chrome bug fix)
# Render only after QA PASS, only ONE render at a time (flock + wait for any running render).
# Audio is the same old final.m4a (Voice 1), same script/timings. Output goes to the goal files, old version backed up as old-rejected.mp4.
# Order (22 Dec fix): GitLab Short -> Cisco Short -> Fake AI Skills Short -> AuroraEx Short
#                    -> Fake MCP Long -> Cisco Long -> AuroraEx Long
# Skip items already rendered/mixed outside the queue via SKIP, for example:
#   SKIP=fix-gitlab-short,batch7-aurora-long bash render_queue_fix.sh
cd ~/workspace/faceless-reel-studio || exit 1
FILES=~/workspace/goals/startups-ke-liye-cyber-security-business/files
mkdir -p .tmp logs
export TMPDIR=~/workspace/faceless-reel-studio/.tmp HYPERFRAMES_CACHE_DIR=/hf-cache-aivi

# Export CHROME_BIN for sure (for both the QA tool + HyperFrames) — direct glob, no find.
# The 22 Dec 12:49 IST queue stopped for exactly this reason: QA never found Chrome.
if [ -z "$CHROME_BIN" ] || [ ! -x "$CHROME_BIN" ]; then
  for p in /hf-cache-aivi/chrome/chrome-headless-shell/*/chrome-headless-shell-linux64/chrome-headless-shell; do
    if [ -x "$p" ]; then CHROME_BIN="$p"; break; fi
  done
fi
if [ -z "$CHROME_BIN" ] || [ ! -x "$CHROME_BIN" ]; then
  echo "QUEUE STOPPED: Chrome headless not found (check /hf-cache-aivi/chrome/...)"; exit 2
fi
export CHROME_BIN
echo "CHROME_BIN=$CHROME_BIN"

# Only ONE queue at a time: a second queue copy will not run at all (flock, non-blocking).
exec 9>logs/render-queue.lock
if ! flock -n 9; then
  echo "QUEUE STOPPED: a render queue is already running (logs/render-queue.lock) — a second copy will not run"; exit 3
fi
echo "queue lock acquired (pid $$) $(date +%H:%M:%S)"

# Only ONE render at a time: any HyperFrames render running outside the queue
# must finish before the next render starts (no silent.mp4 clashes / CPU fights).
other_render_running() {
  # Anchored pattern + excluding our own/parent pid, so that if these words appear
  # in the command line of the shell launching the queue, the queue does not block on itself.
  local pid
  for pid in $(pgrep -f '(^|/)hyperframes render --fps' 2>/dev/null); do
    if [ "$pid" != "$$" ] && [ "$pid" != "$PPID" ]; then return 0; fi
  done
  return 1
}
wait_no_render() {
  local waited=0
  while other_render_running; do
    if [ "$waited" = "0" ]; then echo "WAIT: another render is running, waiting for it to finish (one render at a time)..."; fi
    sleep 20; waited=$((waited + 20))
    if [ $((waited % 300)) = "0" ]; then echo "WAIT: a render is still running (${waited}s so far) $(date +%H:%M:%S)"; fi
  done
  if [ "$waited" != "0" ]; then echo "WAIT done (${waited}s) — the render can start now"; fi
}

render_one() {
  local dir="$1" audio="$2" out="$3" w="$4" h="$5" drive_video="$6" drive_pack="$7" pack_local="$8"
  case ",$SKIP," in *",$dir,"*) echo "=== SKIP $dir (it is in the SKIP list)"; return 0;; esac
  echo "=== $(date +%H:%M:%S) START $dir -> $out"
  if [ "$w" = "1920" ]; then QAARGS="--width 1920 --height 1080"; else QAARGS=""; fi
  if ! node qa/aivi-qa.mjs "scenes/$dir" $QAARGS > "logs/qa-$dir.log" 2>&1; then
    echo "QA FAIL $dir — render stopped"; tail -3 "logs/qa-$dir.log"; return 1
  fi
  echo "QA PASS $dir"
  wait_no_render
  ( cd "scenes/$dir" && rm -f silent.mp4 && npx -y hyperframes@0.10.56 render --fps 24 --workers 2 --output silent.mp4 ) > "logs/render-$dir.log" 2>&1
  if [ ! -s "scenes/$dir/silent.mp4" ]; then echo "RENDER FAIL $dir"; tail -5 "logs/render-$dir.log"; return 1; fi
  if [ -f "$FILES/$out" ] && [ ! -f "scenes/$dir/old-rejected.mp4" ]; then cp "$FILES/$out" "scenes/$dir/old-rejected.mp4"; fi
  ffmpeg -y -v error -i "scenes/$dir/silent.mp4" -i "$audio" -map 0:v -map 1:a -c:v copy -c:a copy -shortest "$FILES/$out" || { echo "MIX FAIL $dir"; return 1; }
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
  # Drive REJECTED pack exact-match update: replace the same video file id, status stays REJECTED
  # (no AI Videos/final without Final Check APPROVED). The pack txt also updates on the same id.
  if [ -n "$drive_video" ]; then
    if /opt/hatch/bin/hatch_gws_cli drive files update --params "{\"fileId\":\"$drive_video\"}" --upload "$FILES/$out" > "logs/drive-$dir.log" 2>&1; then
      echo "DRIVE-UPDATE OK $dir video"
    else echo "DRIVE-UPDATE FAIL $dir video"; tail -3 "logs/drive-$dir.log"; fi
  fi
  if [ -n "$drive_pack" ] && [ -f "$FILES/$pack_local" ]; then
    if /opt/hatch/bin/hatch_gws_cli drive files update --params "{\"fileId\":\"$drive_pack\"}" --upload "$FILES/$pack_local" >> "logs/drive-$dir.log" 2>&1; then
      echo "DRIVE-UPDATE OK $dir pack-txt"
    else echo "DRIVE-UPDATE FAIL $dir pack-txt"; tail -3 "logs/drive-$dir.log"; fi
  fi
  echo "RECHECK-READY $dir $out dur=$dur — full Final Check recheck still pending, verdict pending, no upload"
}

# Queue order fixed (22 Dec 2026 PART 3 resume): GitLab Short -> Cisco Short ->
# Fake AI Skills Short -> AuroraEx Short (cream fix QA PASS) -> Fake MCP Long -> Cisco Long.
# The AuroraEx Long is NOT in the queue: Boss decision (22 Dec) it stays APPROVED, no remake/recheck;
# its pack is in Drive AI Videos, not in REJECTED.

render_one fix-gitlab-short        scenes/fix-gitlab-short/final.m4a            AIVI-Short-GitLab-ExifTool-Photo-Upload.mp4 1080 1920 1_7Y_f8YtuB-out_ulpZjSB8Uhs7mCFyj 1oC8Xi2JCM0lXSa9gwtjPghIiXsDGAGm0 AIVI-Short-GitLab-ExifTool-Photo-Upload-Upload-Pack.txt
render_one fix-cisco-short         scenes/fix-cisco-short/final.m4a             AIVI-Short-Cisco-Firewall-VPN-Khatra.mp4 1080 1920 1hUDbWF7nXSzonk7FFfkP55tah1azSPSA 1gWcQusnHKCUa8aPLwf9oyZWbSOFDX5fE AIVI-Short-Cisco-Firewall-VPN-Khatra-Upload-Pack.txt
render_one batch7-fake-skills-short scenes/batch7-fake-skills-short/audio/final.m4a AIVI-Short-Fake-AI-Agent-Skills.mp4 1080 1920 1IoEIwWX4ublioCA8Zyu1ORR1vHoUrHPW 1eaGR_tIftBSJxnAfVo3EdcZKdAwxlfgE AIVI-Short-Fake-AI-Agent-Skills-Upload-Pack.txt
render_one batch7-aurora-short     scenes/batch7-aurora-short/audio/final.m4a   AIVI-Short-AuroraEx-Investment-Scam.mp4 1080 1920 1SZ7wFEaJJUwuEkxOH9GIop2cTVEPGF5O 10cec7YQBN0cASe4yiudC-T4jDObwK3Nm AIVI-Short-AuroraEx-Investment-Scam-Upload-Pack.txt
render_one fix-fake-mcp-long       scenes/fix-fake-mcp-long/final.m4a           AIVI-Long-Fake-MCP-Server-Crypto-Chori.mp4 1920 1080 1O2LWOGBOUHaFpjhf7SseGCXEX98gtdkI 1PbkwBYKtJ64Pu1pyCQGthZhht0x01kS6 AIVI-Long-Fake-MCP-Server-Crypto-Chori-Upload-Pack.txt
render_one fix-cisco-long          scenes/batch4-cisco-long/audio/final.m4a     AIVI-Long-Cisco-Firewall-VPN-Khatra.mp4 1920 1080 1qzXuL4Ks9FJwDV1GTx2Z8wG4n87mIcso 1z6i_qeapPK_7Jc1Xh1wNQg792N4vBJKg AIVI-Long-Cisco-Firewall-VPN-Khatra-Upload-Pack.txt
echo "=== QUEUE DONE $(date +%H:%M:%S)"
