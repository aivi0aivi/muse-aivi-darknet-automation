#!/bin/bash
cd ~/workspace/faceless-reel-studio || exit 1
echo "Fake MCP label-fix queue start $(date -u +%H:%M:%S) UTC — QA+render, one render at a time"
while true; do
  SKIP=fix-gitlab-short,fix-cisco-short,batch7-fake-skills-short,batch7-aurora-short,fix-cisco-long bash render_queue_fix.sh
  rc=$?
  if [ $rc -ne 3 ]; then echo "fix queue exit rc=$rc $(date -u +%H:%M:%S) UTC"; exit $rc; fi
  echo "lock busy, 60s wait $(date -u +%H:%M:%S) UTC"; sleep 60
done
