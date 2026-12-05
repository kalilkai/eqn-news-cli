"""Offline unit test: rendering + filtering against a fixture (no network)."""
import json, pathlib, sys
from datetime import datetime
from zoneinfo import ZoneInfo
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1]))
import eqn_news

items = json.loads((pathlib.Path(__file__).parent / "fixture.json").read_text(encoding="utf-8"))["items"]
tz = ZoneInfo("Asia/Taipei")
out = eqn_news.render(items, tz)
assert "2026-01-01 08:00:00 Asia/Taipei" in out, out
assert "source: https://example.com/a" in out
assert "no original link" in out
assert len(eqn_news.filter_items(items, datetime(2026, 1, 1, 8, 30, tzinfo=tz), tz, None)) == 1
assert [i["no"] for i in eqn_news.filter_items(items, None, tz, "listing")] == [1]
print("test_render ok")
