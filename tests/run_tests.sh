#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")/.."
python3 scripts/hook_score.py '50 applications. 0 replies. Why?' | grep -q ship
python3 scripts/storyboard_check.py templates/storyboard.json | grep -q '"ok": true'
python3 scripts/calendar.py /tmp/cal.csv
python3 scripts/analytics.py | grep -q diagnosis
echo ALL TESTS PASS
