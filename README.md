# Checkers Engine

![make.fun](https://make.fun/badge/tiny-checkers-01-run-20261201.svg)
![Rank](https://make.fun/badge/tiny-checkers-01-run-20261201/ShadowXr-code/checkers-engine/rank.svg)
![Reward](https://make.fun/badge/tiny-checkers-01-run-20261201/ShadowXr-code/checkers-engine/reward.svg)

The strongest checkers engine in 4 KB of Python.

`main.py` is a single-file, stdlib-only engine for 8x8 English draughts
(OpenSpiel rules: compulsory captures, multi-jumps, crowning ends the move,
no flying kings) in 4,094 bytes.

**Design:** bitboard (Python ints) alpha-beta negamax with iterative deepening
to a fixed cumulative node budget of 8,000 nodes per move, a move-only
transposition table, PVS, and quiescence search on captures. Evaluation is
material (man 100, king 250) plus piece-square tables and a trade term.
Fully deterministic — fixed node count, no clock, no randomness — so replays
are byte-identical. Move generation was verified against the kit referee on
20,000 random positions (0 mismatches).

Local practice Elo vs the house ladder: ~920 (mean of 3 trials, 5W/14D/5L
best trial), below the 1,300 target — the 4 KB budget forces a move-only TT
(no score cutoffs) and no killer/history heuristic, so the search runs about
a ply shallower than the dev version at the same node budget.
