#!/usr/bin/env bash
# Real output for the deck: Prettier (the formatter students run on save) and the Nu Html Checker
# (vnu, the engine behind validator.w3.org/nu) on every example page, then the browser shots (shots.js).
# Usage (in the chapter folder): bash tools/demo.sh /tmp/html-tools > tools/demo.log 2>&1
set -u
CH=$(cd "$(dirname "$0")/.." && pwd)
WORK=${1:-/tmp/html-tools}
mkdir -p "$WORK" && cd "$WORK" || exit 1
[ -d node_modules/vnu-jar ] || npm i -s vnu-jar@26.11.28 prettier@3.10.1 >/dev/null
VNU="java -jar $WORK/node_modules/vnu-jar/build/dist/vnu.jar"
# vnu prints the absolute file: URL; keep only the path inside the chapter folder.
run() { echo; echo "\$ $*"; eval "$@" 2>&1 | grep -v -E '^Picked up' | sed "s#file:$CH/#file:#g"; }
cd "$CH"
run npx --prefix "$WORK" prettier --version
run npx --prefix "$WORK" prettier --check examples/*/index.html
run npx --prefix "$WORK" prettier --check tools/samples/e-div-in-p.html
for f in examples/profile-start/index.html examples/profile-div/index.html examples/profile/index.html examples/cafe-site/index.html tools/samples/*.html; do
  run $VNU --format text "$f"
done
echo; echo "\$ node tools/shots.js tools/out"
NODE_PATH=$(npm root -g) node tools/shots.js tools/out
cat tools/out/shots.log
