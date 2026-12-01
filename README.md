[![tiny-checkers-01-run-20261201](https://make.fun/badge/tiny-checkers-01-run-20261201.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201?ref=h379tqrk)
[![rank](https://make.fun/badge/tiny-checkers-01-run-20261201/karmilanerila/tiny-checkers-4kb/rank.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201?ref=h379tqrk)
[![reward](https://make.fun/badge/tiny-checkers-01-run-20261201/karmilanerila/tiny-checkers-4kb/reward.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201?ref=h379tqrk)

# tiny-checkers-4kb

A checkers engine in under 4 KB of Python 3.13 (standard library only), built for the make.fun bounty "The strongest checkers engine in 4 KB of Python, 1 December 2026".

The engine in `main.py` plays 8x8 English draughts (OpenSpiel dialect) against the house ladder through the env at `MAKEFUN_ENV_URL`. It uses a 32-square board, alpha-beta search with a transposition table, move ordering, quiescence through forced captures, and iterative deepening to a fixed node budget — fully deterministic, no clock, no randomness, no model calls.

Evaluation: material (man 100, king 300), advancement and back-rank terms for men, centralisation for kings.

- Bounty: https://make.fun/bounty/tiny-checkers-01-run-20261201?ref=h379tqrk
- License: MIT
