#!/usr/bin/env bash
# 56 덱에 넣은 브라우저 화면을 실제로 다시 찍어요.
# 1. 예제 그림(me.png, latte.png)을 그려요.
# 2. 예제 HTML이 Prettier 모양 그대로인지 확인해요.
# 3. Live Preview를 흉내 낸 서버(127.0.0.1:3000)에 예제 폴더를 띄우고 Chromium으로 찍어요.
# 이 폴더에서 bash tools/demo.sh 로 쳐요. 결과는 tools/shots/와 tools/shoot.log에 남아요.
set -e
cd "$(dirname "$0")/.."
python3 tools/make_images.py
npx --yes prettier@3 --check "example/**/*.html"
node tools/shoot.js 2>&1 | tee tools/shoot.log
