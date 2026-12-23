#!/bin/bash
# AIVI REJECTED backlog render queue (22 Dec 2026, QA Chrome bug fix ke baad taiyaar)
# QA PASS ke baad hi render, EK samay par EK hi render (flock + chal rahe render ka wait).
# Audio wahi purana final.m4a (Voice 1), script/timings wahi. Output goal files mein, purana old-rejected.mp4 backup.
# Order (22 Dec fix): GitLab Short -> Cisco Short -> Fake AI Skills Short -> AuroraEx Short
#                    -> Fake MCP Long -> Cisco Long -> AuroraEx Long
# Jo item queue ke bahar pehle se render/mix ho chuka ho, use SKIP se chhodo, jaise:
#   SKIP=fix-gitlab-short,batch7-aurora-long bash render_queue_fix.sh
cd ~/workspace/faceless-reel-studio || exit 1
FILES=~/workspace/goals/startups-ke-liye-cyber-security-business/files
mkdir -p .tmp logs
export TMPDIR=~/workspace/faceless-reel-studio/.tmp HYPERFRAMES_CACHE_DIR=/hf-cache-aivi

# CHROME_BIN pakka export (QA tool + HyperFrames dono ke liye) — seedha glob, find nahi.
# 22 Dec 12:49 IST queue isi wajah se band hui thi: QA ko Chrome mila hi nahi.
if [ -z "$CHROME_BIN" ] || [ ! -x "$CHROME_BIN" ]; then
  for p in /hf-cache-aivi/chrome/chrome-headless-shell/*/chrome-headless-shell-linux64/chrome-headless-shell; do
    if [ -x "$p" ]; then CHROME_BIN="$p"; break; fi
  done
fi
if [ -z "$CHROME_BIN" ] || [ ! -x "$CHROME_BIN" ]; then
  echo "QUEUE BAND: Chrome headless nahi mila (/hf-cache-aivi/chrome/... check karo)"; exit 2
fi
export CHROME_BIN
echo "CHROME_BIN=$CHROME_BIN"

# EK samay par EK hi queue: dusri queue copy chalegi hi nahi (flock, non-blocking).
exec 9>logs/render-queue.lock
if ! flock -n 9; then
  echo "QUEUE BAND: render queue pehle se chal rahi hai (logs/render-queue.lock) — dusri copy nahi chalegi"; exit 3
fi
echo "queue lock mil gaya (pid $$) $(date +%H:%M:%S)"

# EK samay par EK hi render: queue ke bahar chal raha koi bhi HyperFrames render
# khatam hue bina agla render shuru nahi hoga (silent.mp4 takraav / CPU ladai band).
other_render_running() {
  # Anchored pattern + apna/parent pid chhod kar, taaki queue ko launch karne wali
  # shell ki command-line mein ye shabd hon toh queue khud par atke nahi.
  local pid
  for pid in $(pgrep -f '(^|/)hyperframes render --fps' 2>/dev/null); do
    if [ "$pid" != "$$" ] && [ "$pid" != "$PPID" ]; then return 0; fi
  done
  return 1
}
wait_no_render() {
  local waited=0
  while other_render_running; do
    if [ "$waited" = "0" ]; then echo "WAIT: dusra render chal raha hai, khatam hone ka intezaar (ek samay ek render)..."; fi
    sleep 20; waited=$((waited + 20))
    if [ $((waited % 300)) = "0" ]; then echo "WAIT: abhi bhi render chal raha hai (${waited}s ho gaye) $(date +%H:%M:%S)"; fi
  done
  if [ "$waited" != "0" ]; then echo "WAIT khatam (${waited}s) — ab render shuru ho sakta hai"; fi
}

render_one() {
  local dir="$1" audio="$2" out="$3" w="$4" h="$5" drive_video="$6" drive_pack="$7" pack_local="$8"
  case ",$SKIP," in *",$dir,"*) echo "=== SKIP $dir (SKIP list mein hai)"; return 0;; esac
  echo "=== $(date +%H:%M:%S) START $dir -> $out"
  if [ "$w" = "1920" ]; then QAARGS="--width 1920 --height 1080"; else QAARGS=""; fi
  if ! node qa/aivi-qa.mjs "scenes/$dir" $QAARGS > "logs/qa-$dir.log" 2>&1; then
    echo "QA FAIL $dir — render band"; tail -3 "logs/qa-$dir.log"; return 1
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
  # Drive REJECTED pack exact-match update: wahi video file id replace, status REJECTED hi
  # (Final Check APPROVED bina AI Videos/final nahi). Pack txt bhi wahi id par update.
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
  echo "RECHECK-READY $dir $out dur=$dur — Final Check poora recheck baki, verdict pending, upload nahi"
}

# Queue order pakka (22 Dec 2026 PART 3 resume): GitLab Short -> Cisco Short ->
# Fake AI Skills Short -> AuroraEx Short (cream fix QA PASS) -> Fake MCP Long -> Cisco Long.
# AuroraEx Long queue mein NAHI: Boss faisla (22 Dec) APPROVED hi rahega, remake/recheck nahi;
# uska pack Drive AI Videos mein hai, REJECTED mein nahi.

render_one fix-gitlab-short        scenes/fix-gitlab-short/final.m4a            AIVI-Short-GitLab-ExifTool-Photo-Upload.mp4 1080 1920 1_7Y_f8YtuB-out_ulpZjSB8Uhs7mCFyj 1oC8Xi2JCM0lXSa9gwtjPghIiXsDGAGm0 AIVI-Short-GitLab-ExifTool-Photo-Upload-Upload-Pack.txt
render_one fix-cisco-short         scenes/fix-cisco-short/final.m4a             AIVI-Short-Cisco-Firewall-VPN-Khatra.mp4 1080 1920 1hUDbWF7nXSzonk7FFfkP55tah1azSPSA 1gWcQusnHKCUa8aPLwf9oyZWbSOFDX5fE AIVI-Short-Cisco-Firewall-VPN-Khatra-Upload-Pack.txt
render_one batch7-fake-skills-short scenes/batch7-fake-skills-short/audio/final.m4a AIVI-Short-Fake-AI-Agent-Skills.mp4 1080 1920 1IoEIwWX4ublioCA8Zyu1ORR1vHoUrHPW 1eaGR_tIftBSJxnAfVo3EdcZKdAwxlfgE AIVI-Short-Fake-AI-Agent-Skills-Upload-Pack.txt
render_one batch7-aurora-short     scenes/batch7-aurora-short/audio/final.m4a   AIVI-Short-AuroraEx-Investment-Scam.mp4 1080 1920 1SZ7wFEaJJUwuEkxOH9GIop2cTVEPGF5O 10cec7YQBN0cASe4yiudC-T4jDObwK3Nm AIVI-Short-AuroraEx-Investment-Scam-Upload-Pack.txt
render_one fix-fake-mcp-long       scenes/fix-fake-mcp-long/final.m4a           AIVI-Long-Fake-MCP-Server-Crypto-Chori.mp4 1920 1080 1O2LWOGBOUHaFpjhf7SseGCXEX98gtdkI 1PbkwBYKtJ64Pu1pyCQGthZhht0x01kS6 AIVI-Long-Fake-MCP-Server-Crypto-Chori-Upload-Pack.txt
render_one fix-cisco-long          scenes/batch4-cisco-long/audio/final.m4a     AIVI-Long-Cisco-Firewall-VPN-Khatra.mp4 1920 1080 1qzXuL4Ks9FJwDV1GTx2Z8wG4n87mIcso 1z6i_qeapPK_7Jc1Xh1wNQg792N4vBJKg AIVI-Long-Cisco-Firewall-VPN-Khatra-Upload-Pack.txt
echo "=== QUEUE KHATAM $(date +%H:%M:%S)"
