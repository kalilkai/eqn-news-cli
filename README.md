# eqn-news-cli

Command-line client for the public [eqn.news](https://eqn.news) crypto news feed: exchange listings and delistings, announcements and short-window price-move alerts. Standard library only.

It is built as a **lead finder**: each row says that something happened and links to the original source when one exists, so you can verify at the primary source instead of repeating a headline. Unofficial client; the upstream API may change or rate-limit.

## Install

```bash
git clone https://github.com/kalilkai/eqn-news-cli.git
cd eqn-news-cli          # Python 3.9+, no dependencies
```

## Usage

```bash
python3 eqn_news.py --coin UNI                   # recent events for one coin
python3 eqn_news.py --q Upbit --limit 50         # keyword search
python3 eqn_news.py --channel binance --coin BTC # one channel
python3 eqn_news.py --since "2026-11-18 20:00" --tz Asia/Taipei
python3 eqn_news.py --pages 3                    # walk back through older pages
python3 eqn_news.py --id 15997                   # one item as JSON
python3 eqn_news.py --coin ETH --json            # raw JSON for scripts
```

Times default to UTC; set `--tz` or `$EQN_TZ` (any IANA zone). `--zh` prints the Chinese text. `$EQN_BASE_URL` overrides the endpoint.

Sample output:

```
[2026-12-05 19:13:09 Asia/Taipei] #20364 Price Monitor JCT
  Binance Perp Monitor: JCTUSDT (JCT) +5.7% in the past 10 seconds
  source: (no original link; find a primary source yourself)
  eqn:    https://eqn.news/...
```

## Test

```bash
sh tests/smoke.sh     # offline unit test + one live request
```

## 繁體中文簡介

查詢方程式新聞（eqn.news）公開 API 的命令列工具：交易所上新、下架、公告、短時間價格異動。純標準函式庫，免安裝套件。

它只負責「找線索」：每一筆會附上原始來源連結，重要事實請回到原始來源確認。

```bash
python3 eqn_news.py --coin UNI --tz Asia/Taipei
python3 eqn_news.py --q Upbit --since "2026-11-18 20:00" --tz Asia/Taipei --zh
```

預設顯示 UTC，用 `--tz` 換時區。這是非官方工具，API 若改版或限流可能失效。

## License

MIT
