#!/usr/bin/env bash
# Runs Prettier 3 (the engine inside the VS Code "Prettier - Code formatter" extension) on the deck's before-files
# and prints the real after-files, then checks the example pages. Browser pictures come from tools/shots.js.
# Usage (in the chapter folder): bash tools/demo.sh /tmp/html-demo > tools/demo.log 2>&1
set -u
TOOLS=$(cd "$(dirname "$0")" && pwd)
ROOT=${1:-/tmp/html-demo}
if [ -e "$ROOT" ]; then echo "$ROOT already exists. Pick a new folder."; exit 1; fi
mkdir -p "$ROOT" && cd "$ROOT" || exit 1
run() { echo; echo "\$ $*"; eval "$@" 2>&1; }
npm init -y >/dev/null && npm i -s prettier@3.10.1 >/dev/null
run npx prettier --version
for f in emmet messy; do
  cp "$TOOLS/pages/$f.html" "$ROOT/$f.html"
  echo; echo "=== before: $f.html"; cat "$ROOT/$f.html"
  run npx prettier "$f.html"
done
cd "$TOOLS/.." || exit 1
for f in examples/profile/index.html examples/cafe-site/index.html; do
  echo; echo "\$ npx prettier --check $f"; "$ROOT/node_modules/.bin/prettier" --check "$f" 2>&1
done
