#!/usr/bin/env bash
# Real output for the deck: Prettier (the formatter students run on save) on CSS files, then the browser shots (shots.js).
# Usage (in the chapter folder): bash tools/demo.sh > tools/demo.log 2>&1
set -u
CH=$(cd "$(dirname "$0")/.." && pwd)
cd "$CH" || exit 1
run() { echo; echo "\$ $*"; eval "$@" 2>&1; }
run prettier --version
run prettier --check examples/profile/style.css examples/cafe-site/style.css examples/profile/index.html examples/cafe-site/index.html
run prettier tools/samples/css/messy.css
run prettier tools/samples/css/e-semicolon.css
run prettier tools/samples/css/e-unclosed.css
run prettier tools/samples/css/e-colour.css
python3 tools/build_steps.py
echo; echo "\$ node tools/shots.js tools/out"
NODE_PATH=$(npm root -g) node tools/shots.js tools/out
cat tools/out/shots.log
