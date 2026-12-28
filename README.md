# Live Crypto Trading Bot Entry for the predicted.gg Week Race

[![predicted-crypto-week-02](https://make.fun/badge/predicted-crypto-week-02.svg)](https://make.fun/bounty/predicted-crypto-week-02)
[![rank](https://make.fun/badge/predicted-crypto-week-02/acfauji/m3gan-pcw02-crypto/rank.svg)](https://make.fun/bounty/predicted-crypto-week-02)
[![reward](https://make.fun/badge/predicted-crypto-week-02/acfauji/m3gan-pcw02-crypto/reward.svg)](https://make.fun/bounty/predicted-crypto-week-02)

This repository is an entry for the bounty "Race a live crypto bot, spot or perps, on predicted.gg for a week" on make.fun. It carries the signed bind-by-receipt file `PREDICTED.json` that links this make.fun entry to a fresh predicted.gg trading agent, plus a small sandbox entrypoint that delivers that receipt to the grader's output directory.

## Run it

```sh
python3 -P -s main.py
```

The entrypoint reads `PREDICTED.json` from `$MAKEFUN_BOT_DIR` (default `/bot`) and writes it to `$MAKEFUN_OUTPUT_DIR/PREDICTED.json` (default `/output/PREDICTED.json`), creating the output directory if necessary.

## What it does

- Copies the signed `PREDICTED.json` bind receipt without modifying its bytes.
- Creates the destination directory when it does not already exist.
- Prints a single short summary line and exits with status 0.
- Uses only the Python standard library, performs no network access, and is fully deterministic.
