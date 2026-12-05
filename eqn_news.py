#!/usr/bin/env python3
"""Command-line client for the public eqn.news crypto news feed (exchange listings,
delistings, announcements, price-move alerts). Standard library only.

Treat it as a lead finder: a row tells you *that* something happened and links to the
original source (source_url) when there is one. Confirm important facts at that source.
This is an unofficial client; the API may change or rate-limit.

Usage:
  eqn_news.py --coin UNI                      # recent events for a coin
  eqn_news.py --q Upbit --limit 50            # keyword
  eqn_news.py --channel binance --coin BTC    # one channel
  eqn_news.py --since "2026-11-18 20:00"      # only after a local time (see --tz)
  eqn_news.py --pages 3                       # page back further
  eqn_news.py --id 15997                      # one item, full JSON
  eqn_news.py --coin ETH --json               # raw JSON for scripting
Times display in UTC by default; use --tz Asia/Taipei (or $EQN_TZ) to change.
"""
import argparse
import json
import os
import sys
import urllib.parse
import urllib.request
from datetime import datetime, timezone
from zoneinfo import ZoneInfo

BASE = os.environ.get("EQN_BASE_URL", "https://api.eqn.news/public/v1/news")


def get(url):
    req = urllib.request.Request(url, headers={"User-Agent": "eqn-news-cli/1.0"})
    with urllib.request.urlopen(req, timeout=20) as r:
        return json.load(r)


def local(iso, tz):
    return datetime.fromisoformat(iso.replace("Z", "+00:00")).astimezone(tz)


def fetch(params, pages, since, tz):
    items, before = [], None
    for _ in range(pages):
        q = dict(params, **({"before": before} if before else {}))
        d = get(BASE + "?" + urllib.parse.urlencode(q))
        batch = d.get("items", [])
        items += batch
        before = d.get("next_cursor")
        if not before or not batch:
            break
        if since and local(batch[-1]["time"], tz) < since:
            break
    return items


def filter_items(items, since, tz, q):
    if since:
        items = [i for i in items if local(i["time"], tz) >= since]
    if q:  # safety net in case the server ignores q
        kw = q.lower()
        hit = [i for i in items if kw in (i.get("zh", "") + i.get("en", "") + i.get("source", "")).lower()]
        items = hit or items
    return items


def render(items, tz):
    lines = []
    for i in items:
        t = local(i["time"], tz).strftime("%Y-%m-%d %H:%M:%S")
        src = i.get("source_url") or "(no original link; find a primary source yourself)"
        lines.append(f"[{t} {tz.key}] #{i['no']} {i.get('source', '')} {','.join(i.get('coins') or [])}")
        lines.append(f"  {i.get('en') or i.get('zh')}")
        lines.append(f"  source: {src}")
        lines.append(f"  eqn:    {i.get('url')}")
    return "\n".join(lines)


def main(argv=None):
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument("--coin")
    p.add_argument("--q", help="keyword")
    p.add_argument("--channel")
    p.add_argument("--limit", type=int, default=30)
    p.add_argument("--pages", type=int, default=1)
    p.add_argument("--since", help="YYYY-MM-DD HH:MM in --tz")
    p.add_argument("--id")
    p.add_argument("--json", action="store_true")
    p.add_argument("--zh", action="store_true", help="show the Chinese text instead of English when both exist")
    p.add_argument("--tz", default=os.environ.get("EQN_TZ", "UTC"), help="IANA timezone (default UTC)")
    a = p.parse_args(argv)
    tz = ZoneInfo(a.tz)
    if a.id:
        print(json.dumps(get(f"{BASE}/{a.id}"), ensure_ascii=False, indent=2))
        return 0
    since = datetime.strptime(a.since, "%Y-%m-%d %H:%M").replace(tzinfo=tz) if a.since else None
    params = {"limit": a.limit}
    if a.coin:
        params["coin"] = a.coin.upper()
    if a.q:
        params["q"] = a.q
    if a.channel:
        params["channel"] = a.channel
    items = filter_items(fetch(params, a.pages, since, tz), since, tz, a.q)
    if a.zh:
        for i in items:
            i["en"] = i.get("zh") or i.get("en")
    print(json.dumps(items, ensure_ascii=False, indent=2) if a.json else render(items, tz))
    return 0


if __name__ == "__main__":
    sys.exit(main())
