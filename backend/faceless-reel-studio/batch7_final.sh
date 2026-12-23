#!/bin/bash
# STOPPED 22 Dec 2026 — the AuroraEx Long is APPROVED; the Boss decided against a remake.
# This chain could have overwritten the APPROVED AuroraEx Short/Fake Skills/AuroraEx Long.
echo "STOPPED: batch7_final.sh is disabled — do not touch the APPROVED files."
exit 0
export HYPERFRAMES_RENDER_DETACHED=1
cd ~/workspace/faceless-reel-studio || exit 1
FILES=~/workspace/goals/startups-ke-liye-cyber-security-business/files
declare -A OUT=( [aurora-short]=AIVI-Short-AuroraEx-Investment-Scam [fake-skills-short]=AIVI-Short-Fake-AI-Agent-Skills [aurora-long]=AIVI-Long-AuroraEx-Investment-Scam )
for proj in aurora-short fake-skills-short aurora-long; do
  if [ -s "scenes/batch7-$proj/final-v7.mp4" ]; then echo "=== $proj SKIP final-v7 exists ==="; continue; fi
  echo "=== $proj $(date -u) ==="
  python3 batch7_pipeline.py $proj html || exit 1
  ( cd scenes/batch7-$proj && TMPDIR=$HOME/workspace/faceless-reel-studio/.tmp HYPERFRAMES_CACHE_DIR=/hf-cache-aivi timeout 7200 npx -y hyperframes@0.10.56 render --fps 24 --workers 2 --output silent.mp4 > render.log 2>&1 )
  echo "$proj render exit $?"
  tail -3 scenes/batch7-$proj/render.log
  python3 batch7_pipeline.py $proj mix || exit 1
  python3 batch7_pipeline.py $proj frames || true
  cp "$FILES/${OUT[$proj]}.mp4" "scenes/batch7-$proj/final-v7.mp4"
  echo "=== $proj DONE $(date -u) size=$(stat -c%s "$FILES/${OUT[$proj]}.mp4") ==="
done
echo "ALL V7 FINAL DONE $(date -u)"
