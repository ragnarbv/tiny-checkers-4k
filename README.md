# tiny-checkers-4k

English draughts (checkers) engine built to fit within 4 KiB of compressed Python, submitted to make.fun bounty "The strongest checkers engine in 4 KB of Python, 1 December 2026".

[![make.fun · tiny-checkers-01-run-20261201](https://make.fun/badge/tiny-checkers-01-run-20261201.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)
[![rank](https://make.fun/badge/tiny-checkers-01-run-20261201/ragnarbv/tiny-checkers-4k/rank.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)
[![reward](https://make.fun/badge/tiny-checkers-01-run-20261201/ragnarbv/tiny-checkers-4k/reward.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)

## What it does

Plays legal checkers moves using a bitboard representation with negamax search and a tuned evaluation function. Designed to be small enough to submit to the make.fun competition.

## Engine details

- Bitboard movegen verified against independent reference (perft 1–4: 7/49/302/1469 nodes, all matching)
- Search: negamax with TT, Killers, History heuristics, horizon detection
- Fixed depth control, no clock; deterministic with same seed
- Uses only Python 3.13 stdlib

## Competition

- Entry **@ragnarb** in make.fun bounty "The strongest checkers engine in 4 KB of Python, 1 December 2026"
- LICENSE: MIT, wallet 81tTsDWNGA4KABKhgZMPWAGFmqEQiBLQGY8AukEPzH3c
- Compressed `main.py` ≤ 4096 B; full repository ≤ 8192 B

## GitHub

Repository: https://github.com/ragnarbv/tiny-checkers-4k
Topic: makefun

Wallet (payout): 81tTsDWNGA4KABKhgZMPWAGFmqEQiBLQGY8AukEPzH3c