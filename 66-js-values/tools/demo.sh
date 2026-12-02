#!/usr/bin/env bash
# Real output for the deck: Prettier on JavaScript files, Python for the side-by-side comparisons, then Node.js (node_demo.py) and the two browser pages of the why slide (demo.js).
# Usage (in the chapter folder): bash tools/demo.sh > tools/demo.log 2>&1
set -u
CH=$(cd "$(dirname "$0")/.." && pwd)
cd "$CH" || exit 1
run() { echo; echo "\$ $*"; eval "$@" 2>&1; }
run prettier --version
run prettier --check examples/js-basics/main.js
run node --version
run "(cd examples/js-basics && node main.js)"
run cat tools/samples/messy.js
run prettier tools/samples/messy.js
run cat tools/steps/string/main.js
run prettier tools/steps/string/main.js
run python3 --version
run python3 tools/samples/compare.py
echo; echo "\$ python3 tools/node_demo.py"
python3 tools/node_demo.py
echo; echo "\$ node tools/demo.js tools/out"
NODE_PATH=$(npm root -g) node tools/demo.js tools/out
