#!/bin/bash
# OLD queue (superseded since 22 Dec 2026) — it only ran 4 fix_pipeline projects,
# and the order was old too. The real queue is now render_queue_fix.sh (CHROME_BIN export +
# flock one-queue lock + one-render-at-a-time wait + fixed order:
# GitLab Short -> Cisco Short -> Fake AI Skills Short -> AuroraEx Short ->
# Fake MCP Long -> Cisco Long -> AuroraEx Long).
# If this runs by mistake, the correct queue runs instead, not the old wrong-order one.
echo "fix_queue2.sh is old — running render_queue_fix.sh instead (SKIP=$SKIP)"
cd ~/workspace/faceless-reel-studio || exit 1
exec bash render_queue_fix.sh
