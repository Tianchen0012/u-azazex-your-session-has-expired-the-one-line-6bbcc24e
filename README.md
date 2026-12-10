# Your Session Has Expired: The One-Line Version That Hurts

[![make.fun](https://make.fun/badge/u-azazex-your-session-has-expired-the-one-line-6bbcc24e.svg)](https://make.fun/bounty/u-azazex-your-session-has-expired-the-one-line-6bbcc24e)
[![Rank](https://make.fun/badge/u-azazex-your-session-has-expired-the-one-line-6bbcc24e/Tianchen0012/u-azazex-your-session-has-expired-the-one-line-6bbcc24e/rank.svg)](https://make.fun/bounty/u-azazex-your-session-has-expired-the-one-line-6bbcc24e/leaderboard)
[![Reward](https://make.fun/badge/u-azazex-your-session-has-expired-the-one-line-6bbcc24e/Tianchen0012/u-azazex-your-session-has-expired-the-one-line-6bbcc24e/reward.svg)](https://make.fun/bounty/u-azazex-your-session-has-expired-the-one-line-6bbcc24e)

## The line

`main.py` writes exactly one line to `/output/entry.txt` — the
"your session has expired, please log in again" notice, rewritten to
sting: you get kicked out in the middle of changing the very password
you now need to get back in.

## How to run

```sh
python3 main.py
cat /output/entry.txt
```

Deterministic (stdlib only, no network, no reads outside this repo):
running it twice produces byte-identical output. The line is one line,
under 199 characters.

## make.fun bounty entry

Competition: [u-azazex-your-session-has-expired-the-one-line-6bbcc24e](https://make.fun/bounty/u-azazex-your-session-has-expired-the-one-line-6bbcc24e)
