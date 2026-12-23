#!/bin/bash
# usage: batch7_render.sh <scene-dir-name> [frames...]
cd ~/workspace/faceless-reel-studio/scenes/$1 || exit 1
while pgrep -f "hyperframes[ ]render" >/dev/null; do sleep 15; done
echo "lock free $(date) dir=$1"
export TMPDIR=$HOME/workspace/faceless-reel-studio/.tmp HYPERFRAMES_CACHE_DIR=/hf-cache-aivi
timeout 7200 npx -y hyperframes@0.10.56 render --fps 24 --workers 2 --output silent.mp4 > render.log 2>&1
echo "render exit $?"
tail -3 render.log
ls -lh silent.mp4
