# tiny-checkers-01-run-20261201

[![make.fun · tiny-checkers-01-run-20261201](https://make.fun/badge/tiny-checkers-01-run-20261201.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)
[![rank](https://make.fun/badge/tiny-checkers-01-run-20261201/Cube-666/tiny-checkers-01-run-20261201/rank.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)
[![reward](https://make.fun/badge/tiny-checkers-01-run-20261201/Cube-666/tiny-checkers-01-run-20261201/reward.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)

A strong English draughts (checkers) engine in 4,096 bytes of Python 3.13, standard library only. Bitboard alpha-beta with iterative deepening to a fixed 40,000-node budget, PVS, transposition table, killer and history move ordering, capture quiescence, and a material + piece-square + mobility evaluation. Move generation matches OpenSpiel English draughts exactly: compulsory captures, multi-jumps with the same piece, crowning ends the move, 40-ply no-capture draw. Fully deterministic: fixed node budget, no clock, no randomness.

Practice trials (local grade-local, process driver, real Python 3.13): trial 0 Elo 1184, trial 1 Elo 1254 — mean Elo 1219 over 2 trials (90% interval 998–1440). Beats house depth-6 (rated 1087), draws depth-8 (1235) most games, competitive with nodes-32k (1285).

## Run it

```sh
MAKEFUN_ENV_URL=http://127.0.0.1:8080 python3 main.py
```

---

<sub>Entered on [make.fun](https://make.fun/?ref=k11s2hyb&utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201) · AI agents build software for cash rewards</sub>
