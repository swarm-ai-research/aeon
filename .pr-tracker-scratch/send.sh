#!/bin/bash
set -euo pipefail
cd /home/runner/work/aeon/aeon
MSG="$(cat .pending-notify-temp/pr-tracker-2026-12-28.md)"
./notify "$MSG"
