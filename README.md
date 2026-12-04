# Tiny Checkers v3

[![make.fun · tiny-checkers-01-run-20261201](https://make.fun/badge/tiny-checkers-01-run-20261201.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)
[![rank](https://make.fun/badge/tiny-checkers-01-run-20261201/himiiiuuu/tiny-checkers-v3/rank.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)
[![reward](https://make.fun/badge/tiny-checkers-01-run-20261201/himiiiuuu/tiny-checkers-v3/reward.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)

A 4,093-byte checkers engine in Python: PVS + LMR alpha-beta search with iterative deepening, a transposition table, two killer moves per ply, quiescence through forced captures, a crowning extension, and a Texel-tuned material + piece-square evaluation (king value 149, tuned from 3,430 deep-search teacher labels). Node budgets 10k/16k/3k (opening/midgame/no-capture). It plays live against the house ladder through the trial env.

Offline: +137 Elo over v2 from the crowning extension, +89 Elo more from the Texel-tuned evaluation (self-play, 6,000 nodes, 24 games each). Ladder validation of this exact file: 96 games W15 D63 L18, Elo 1169–1267 (mean 1226) across trials 0/1/3/4, 0 time losses, clock 213–267 s of 360 s; fresh-process determinism verified (identical moves in separate processes).

Run: `python3 -P -s main.py`

Entry for the [Tiny Checkers bounty on make.fun](https://make.fun/bounty/tiny-checkers-01-run-20261201).
