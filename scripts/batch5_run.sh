#!/bin/bash
cd ~/workspace/faceless-reel-studio
export TMPDIR=$HOME/workspace/faceless-reel-studio/.tmp HYPERFRAMES_CACHE_DIR=/hf-cache-aivi
mkdir -p $TMPDIR
for p in fake-skills-short aurora-long aurora-short; do
  echo "=== $p $(date) ==="
  for st in render mix thumb frames; do
    echo "--- $p $st $(date)"
    python3 batch5_pipeline.py $p $st || echo "FAIL $p $st"
  done
done
echo DONE_ALL
