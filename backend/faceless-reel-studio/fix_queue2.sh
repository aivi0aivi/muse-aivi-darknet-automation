#!/bin/bash
# PURANI queue (22 Dec 2026 se superseded) — ye sirf 4 fix_pipeline project chalati thi,
# order bhi purana tha. Asli queue ab render_queue_fix.sh hai (CHROME_BIN export +
# flock ek-queue lock + ek samay ek render wait + pakka order:
# GitLab Short -> Cisco Short -> Fake AI Skills Short -> AuroraEx Short ->
# Fake MCP Long -> Cisco Long -> AuroraEx Long).
# Galti se ye chale toh wahi sahi queue chalegi, purani galat order wali nahi.
echo "fix_queue2.sh purani hai — render_queue_fix.sh chala raha hoon (SKIP=$SKIP)"
cd ~/workspace/faceless-reel-studio || exit 1
exec bash render_queue_fix.sh
