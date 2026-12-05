#!/bin/sh
set -e
cd "$(dirname "$0")/.."
python3 tests/test_render.py
python3 eqn_news.py --help >/dev/null
python3 eqn_news.py --limit 3 --tz Asia/Taipei
echo "smoke ok"
