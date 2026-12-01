#!/usr/bin/env bash
# Makes every practice page of the deck and the real results the slides show.
# 1. pages.py writes the pages, 2. Prettier formats them like VS Code's Format On Save,
# 3. shoot.js opens each one in Chromium and saves the screenshot and cell positions,
# 4. pandas prints the timetable as a DataFrame and as HTML (the 45 comparison slide).
# The 36 psql comparison slide comes from tools/psql.sh (bash tools/psql.sh > tools/psql.log 2>&1).
# Usage: bash tools/demo.sh > tools/demo.log 2>&1   (from the chapter folder)
set -u
TOOLS=$(cd "$(dirname "$0")" && pwd)
cd "$TOOLS/.." || exit 1
run() { echo; echo "\$ $*"; eval "$@" 2>&1; }
rm -rf tools/pages tools/img
run python3 tools/pages.py tools/pages
run prettier --version
echo; echo "# messy.html before Prettier"; cat tools/pages/messy.html
cp tools/pages/messy.html tools/messy-before.html
run prettier --write "tools/pages/*.html"
echo; echo "# messy.html after Prettier"; cat tools/pages/messy.html
run node -e "\"console.log(require('playwright/package.json').version)\""
run node tools/shoot.js tools/pages tools/img
run python3 -c "\"import pandas; print('pandas', pandas.__version__)\""
run python3 tools/frame.py
