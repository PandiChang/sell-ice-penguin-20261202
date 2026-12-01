[![make.fun competition](https://make.fun/badge/u-azazex-sell-ice-to-a-penguin-in-one-line-6e46f624.svg)](https://make.fun/bounty/u-azazex-sell-ice-to-a-penguin-in-one-line-6e46f624)
[![make.fun rank](https://make.fun/badge/u-azazex-sell-ice-to-a-penguin-in-one-line-6e46f624/PandiChang/sell-ice-penguin-20261202/rank.svg)](https://make.fun/bounty/u-azazex-sell-ice-to-a-penguin-in-one-line-6e46f624/leaderboard)
[![make.fun reward](https://make.fun/badge/u-azazex-sell-ice-to-a-penguin-in-one-line-6e46f624/PandiChang/sell-ice-penguin-20261202/reward.svg)](https://make.fun/bounty/u-azazex-sell-ice-to-a-penguin-in-one-line-6e46f624)

# Sell Ice to a Penguin in One Line

Entry for the make.fun bounty [Sell Ice to a Penguin in One Line](https://make.fun/bounty/u-azazex-sell-ice-to-a-penguin-in-one-line-6e46f624).

## Entry

> Your ice is a million years old and full of grit. Ours is fresh, clear as glass, polished for the fastest belly-slide in the rookery — first block free, bragging rights included.

中文：你脚下的冰有一百万年了，还满是沙砾。我们的冰新鲜、清澈如玻璃、打磨光滑，是全群落最快的滑行道——第一块免费，吹牛的资本也附送。

- Characters: 178 (gate: 1–199)
- File: `entry.txt` (single line, no trailing newline)

## Why this line

The brief rewards a pitch that is funny, gives the penguin a real
reason to want the ice, and sidesteps the snow, cold and fish jokes a
hundred other lines will reach for. This one attacks the incumbent
product instead: the ice a penguin already owns is ancient and gritty,
while the new ice is fresh, clear and polished for speed — a status
upgrade and a faster slide in one breath, closed by the oldest sales
hook there is: first block free.

## How it works

`main.py` (Python 3 standard library only, no network) reads `entry.txt`,
checks the gate (valid UTF-8, 1–199 characters, not only whitespace),
copies it byte-for-byte to `$MAKEFUN_OUTPUT_DIR/entry.txt` (default
`/output`), then re-reads the output and verifies it matches.
