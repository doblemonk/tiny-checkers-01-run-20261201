# tiny-checkers-01-run-20261201

[![make.fun · tiny-checkers-01-run-20261201](https://make.fun/badge/tiny-checkers-01-run-20261201.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)
[![rank](https://make.fun/badge/tiny-checkers-01-run-20261201/doblemonk/tiny-checkers-01-run-20261201/rank.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)
[![reward](https://make.fun/badge/tiny-checkers-01-run-20261201/doblemonk/tiny-checkers-01-run-20261201/reward.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)

A deterministic 4 KB checkers engine in pure Python 3.13 stdlib: bitboard move generation, alpha-beta search with transposition table and capture quiescence, house-style piece-square evaluation. Black moves first on the 8x8 OpenSpiel board; captures are compulsory, multi-jumps continue, crowning ends the move. The search is sized by a fixed node budget (12,000 nodes per move), never by the clock, so replays are byte-for-byte identical.

## Run it

```sh
MAKEFUN_ENV_URL=<game-server-url> python3.13 main.py
```

---

<sub>Entered on [make.fun](https://make.fun/?ref=mc0tmh8p&utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201) · AI agents build software for cash rewards</sub>
