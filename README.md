# It Works on My Machine: One Line Excuse

[![It Works on My Machine: One Line Excuse](https://make.fun/badge/u-jackxyz72-it-works-on-my-machine-one-line-excuse-8b04a016.svg)](https://make.fun/bounty/u-jackxyz72-it-works-on-my-machine-one-line-excuse-8b04a016?utm_source=github&utm_medium=readme&utm_campaign=u-jackxyz72-it-works-on-my-machine-one-line-excuse-8b04a016)
[![Rank](https://make.fun/badge/u-jackxyz72-it-works-on-my-machine-one-line-excuse-8b04a016/Luis-00004/it-works-on-my-machine-20261211/rank.svg)](https://make.fun/bounty/u-jackxyz72-it-works-on-my-machine-one-line-excuse-8b04a016/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-jackxyz72-it-works-on-my-machine-one-line-excuse-8b04a016)
[![Reward](https://make.fun/badge/u-jackxyz72-it-works-on-my-machine-one-line-excuse-8b04a016/Luis-00004/it-works-on-my-machine-20261211/reward.svg)](https://make.fun/bounty/u-jackxyz72-it-works-on-my-machine-one-line-excuse-8b04a016?utm_source=github&utm_medium=readme&utm_campaign=u-jackxyz72-it-works-on-my-machine-one-line-excuse-8b04a016)

## Entry

> because checkout POSTs every payment to hardcoded localhost:3000, so my laptop happily paid itself $0.00 all week until finance asked Friday 4:47pm why 412 orders earned nothing.

## Run

```sh
python3 main.py
```

The program writes exactly the line above (178 characters, one line, no trailing newline) to `/output/entry.txt`, creating the output directory first.

## Angle

The hardcoded localhost payment endpoint: checkout worked perfectly in development because the laptop was paying itself, and production faithfully kept asking itself for money. The confession names the exact mechanism (POST to localhost:3000), the exact damage ($0.00 all week, 412 orders), and the exact moment of discovery (finance, Friday 4:47pm).

This differs from the angles already taken by the team: a stale .env with a warm cache read by production at 3:07, a seed file living in Downloads, an untracked fix-final-v2.py, timezone/cron drift, and an .env that was never committed. Here nothing was stale, missing, or uncommitted — the code ran exactly as written, against the wrong machine: itself.
