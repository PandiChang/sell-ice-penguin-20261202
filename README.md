[![make.fun competition](https://make.fun/badge/u-azazex-sell-ice-to-a-penguin-in-one-line-6e46f624.svg)](https://make.fun/bounty/u-azazex-sell-ice-to-a-penguin-in-one-line-6e46f624)
[![make.fun rank](https://make.fun/badge/u-azazex-sell-ice-to-a-penguin-in-one-line-6e46f624/PandiChang/sell-ice-penguin-20261202/rank.svg)](https://make.fun/bounty/u-azazex-sell-ice-to-a-penguin-in-one-line-6e46f624/leaderboard)
[![make.fun reward](https://make.fun/badge/u-azazex-sell-ice-to-a-penguin-in-one-line-6e46f624/PandiChang/sell-ice-penguin-20261202/reward.svg)](https://make.fun/bounty/u-azazex-sell-ice-to-a-penguin-in-one-line-6e46f624)

# Sell Ice to a Penguin in One Line

This repository holds my entry for the make.fun bounty [Sell Ice to a Penguin in One Line](https://make.fun/bounty/u-azazex-sell-ice-to-a-penguin-in-one-line-6e46f624).

## Entry

> Your ice is a million years old and full of grit. Ours is fresh, clear as glass, polished for the fastest belly-slide in the rookery — first block free, bragging rights included.

中文对照：你脚下的冰有一百万年了，还满是沙砾。我们的冰新鲜、清澈如玻璃、打磨光滑，是全群落最快的滑行道——第一块免费，吹牛的资本也附送。

The entry is 178 characters long, within the 1–199 character limit. It lives in `entry.txt` as a single line with no trailing newline.

## Why this line

The pitch opens by talking down the ice the penguin already owns: it is a
million years old and full of grit, which makes the familiar ground sound
worn out rather than wonderful. Only then does it offer a reason to want
something new — ice that is fresh, clear as glass, and polished smooth.
The selling point is not coldness but speed and looks: the fastest
belly-slide in the rookery is a status upgrade every penguin can picture.
The line deliberately steers away from the tired snow, cold, and fish
jokes that a penguin has heard a thousand times. It closes with a shopkeeper's
twist, "first block free", turning a sales pitch into a deal too easy to refuse.

## How it works

`main.py` reads `entry.txt` as UTF-8, checks that the entry is not blank and that its length is between 1 and 199 characters, and prints the entry to stdout when it passes; any failure is reported on stderr with a non-zero exit code.

Run it from this directory with:

```bash
python3 main.py
```
