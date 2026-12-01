#!/bin/bash
# Makes every browser picture (tools/img/*.png) and tools/demo.log for the 58 deck.
# Needs: Chromium (Playwright), xvfb-run, ImageMagick, fonts-nanum, python3, prettier.
# 1. writes the practice pages and formats them with Prettier (same as saving in VS Code)
# 2. serves them at http://127.0.0.1:3000 like Live Preview
# 3. drives a real Chromium window and takes the pictures
set -e
cd "$(dirname "$0")"
python3 pages.py
prettier --write "pages/**/*.html" > /dev/null
export SRV=$(mktemp -d)
python3 -m http.server 3000 --bind 127.0.0.1 --directory "$SRV" > /dev/null 2>&1 &
SERVER=$!
trap "kill $SERVER" EXIT
sleep 1
xvfb-run -a -s "-screen 0 1800x1300x24" node shots.js
# the Prettier slide: the long line before and after saving
sed -n '/<form/,/<\/form>/p' pages/prettier/contact.html > prettier-after.txt
echo done
