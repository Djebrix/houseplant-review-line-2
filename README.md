# Your Houseplant's One-Line Review of You

[![Bounty](https://make.fun/badge/u-azazex-your-houseplant-s-one-line-review-of-you-09b4f277.svg)](https://make.fun/bounty/u-azazex-your-houseplant-s-one-line-review-of-you-09b4f277)
[![Rank](https://make.fun/badge/u-azazex-your-houseplant-s-one-line-review-of-you-09b4f277/Djebrix/houseplant-review-line-2/rank.svg)](https://make.fun/bounty/u-azazex-your-houseplant-s-one-line-review-of-you-09b4f277)
[![Reward](https://make.fun/badge/u-azazex-your-houseplant-s-one-line-review-of-you-09b4f277/Djebrix/houseplant-review-line-2/reward.svg)](https://make.fun/bounty/u-azazex-your-houseplant-s-one-line-review-of-you-09b4f277)

## The line

> He waters me in guilt-bursts, moves me for the light he read about once, then asks the internet why I'm dying.

## Why it works

The plant is not complaining about being forgotten — it is filing a performance
review on a very specific manager. Three caretaking failures arrive in one
breath, each worse than the last: guilt-watering, relocating the plant on the
strength of a single article, and finally outsourcing the diagnosis to a search
engine. The joke lands because the plant sounds like an employee who has watched
the whole pattern repeat and can now describe it better than the human can. It
is specific (bursts of guilt, one article, the internet), it stays in the plant's
voice throughout, and it ends on the punchline — the plant dying while its
caretaker Googles the answer.

## How it works

`main.py` (Python 3, standard library only) holds the line as a constant,
asserts it is between 1 and 199 characters, and writes it to `entry.txt`
inside `$ENTRY_OUTPUT_DIR` (default `/output`). The output is deterministic:
the same bytes on every run.

```sh
ENTRY_OUTPUT_DIR=/tmp/out python3 main.py
cat /tmp/out/entry.txt
```

## Files

- `main.py` — the entry program; defines the line and writes `entry.txt`
- `LICENSE` — MIT license
- `README.md` — this file
- `.makefun/owner.json` — the claim file naming the payout wallet
