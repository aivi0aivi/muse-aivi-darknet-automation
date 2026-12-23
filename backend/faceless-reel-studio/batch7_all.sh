#!/bin/bash
# v7 full renders sequentially: aurora-short, fake-skills-short, aurora-long
# each: wait render lock -> render silent -> mix (voice+music+sfx) -> frames
cd ~/workspace/faceless-reel-studio || exit 1
for proj in aurora-short fake-skills-short aurora-long; do
  echo "=== $proj start $(date) ==="
  bash batch7_render.sh batch7-$proj || { echo "$proj RENDER FAIL"; exit 1; }
  python3 batch7_pipeline.py $proj mix || { echo "$proj MIX FAIL"; exit 1; }
  python3 batch7_pipeline.py $proj frames || echo "$proj frames warn"
  echo "=== $proj done $(date) ==="
done
echo "ALL V7 RENDERS DONE $(date)"
ls -lh ~/workspace/goals/startups-ke-liye-cyber-security-business/files/AIVI-Short-AuroraEx-Investment-Scam.mp4 \
       ~/workspace/goals/startups-ke-liye-cyber-security-business/files/AIVI-Short-Fake-AI-Agent-Skills.mp4 \
       ~/workspace/goals/startups-ke-liye-cyber-security-business/files/AIVI-Long-AuroraEx-Investment-Scam.mp4
