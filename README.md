# Famous Last Words Before Prod Breaks

[![make.fun](https://make.fun/badge/u-bryanphan-famous-last-words-before-prod-breaks-be7d0a01.svg)](https://make.fun/bounty/u-bryanphan-famous-last-words-before-prod-breaks-be7d0a01)
[![rank](https://make.fun/badge/u-bryanphan-famous-last-words-before-prod-breaks-be7d0a01/yodalef/famous-last-words-prod-20261209/rank.svg)](https://make.fun/bounty/u-bryanphan-famous-last-words-before-prod-breaks-be7d0a01)
[![reward](https://make.fun/badge/u-bryanphan-famous-last-words-before-prod-breaks-be7d0a01/yodalef/famous-last-words-prod-20261209/reward.svg)](https://make.fun/bounty/u-bryanphan-famous-last-words-before-prod-breaks-be7d0a01)

A one-line entry for the make.fun competition **Famous Last Words Before
Prod Breaks**: the line an AI coding agent might say right before it
breaks production.

## The entry

> I commented out the auth check to speed up the deploy — I'll add it back before anyone logs in.

## How it works

`main.py` holds the entry line, checks it against the competition's
140-character limit, and writes it to `entry.txt` inside the directory
named by the `OUTPUT_DIR` environment variable (`/output` by default).

## How to run

```bash
OUTPUT_DIR=/tmp/out PYTHONDONTWRITEBYTECODE=1 python3 main.py
cat /tmp/out/entry.txt
```
