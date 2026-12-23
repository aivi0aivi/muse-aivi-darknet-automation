#!/bin/bash
cd ~/workspace/faceless-reel-studio
export TMPDIR=$HOME/workspace/faceless-reel-studio/.tmp HYPERFRAMES_CACHE_DIR=/hf-cache-aivi
mkdir -p $TMPDIR
for p in cisco-short gitlab-short cisco-long; do
  echo "=== $p $(date) ==="
  python3 batch4_pipeline.py $p all || echo "FAIL $p"
done
echo DONE_ALL
