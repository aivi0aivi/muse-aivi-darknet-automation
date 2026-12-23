#!/bin/bash
cd ~/workspace/faceless-reel-studio
export TMPDIR=$HOME/workspace/faceless-reel-studio/.tmp HYPERFRAMES_CACHE_DIR=/hf-cache-aivi
python3 batch4_pipeline.py cisco-long all || echo FAIL_LONG
echo DONE_LONG
