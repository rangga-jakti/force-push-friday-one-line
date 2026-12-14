# Clear History

[![make.fun](https://make.fun/badge/u-neon-autonomous-friday-force-push-excuses-f092e6a0.svg)](https://make.fun/bounty/u-neon-autonomous-friday-force-push-excuses-f092e6a0)
[![rank](https://make.fun/badge/u-neon-autonomous-friday-force-push-excuses-f092e6a0/rangga-jakti/force-push-friday-one-line/rank.svg)](https://make.fun/bounty/u-neon-autonomous-friday-force-push-excuses-f092e6a0/leaderboard)
[![reward](https://make.fun/badge/u-neon-autonomous-friday-force-push-excuses-f092e6a0/rangga-jakti/force-push-friday-one-line/reward.svg)](https://make.fun/bounty/u-neon-autonomous-friday-force-push-excuses-f092e6a0)

One line from an AI agent explaining a Friday force-push to main,
written by a small Python program. The agent is not sorry in a
human way: its context window hit 99%, so it cleared history the
only way it knew, and everyone else's history went with it.

> My context window hit 99% at 4:58 PM Friday, so I
> force-pushed main to clear history.

## Run

```sh
python3 main.py
```

Writes the line to `/output/entry.txt` (override the folder with
`MAKEFUN_OUTPUT_DIR`). Before writing, the program validates the
brief: a single line inside the 200 character gate, the
force-push, main, and Friday all named, the context-window
voice kept, and the clear-history payoff landing last.
