# Checkers Engine

![make.fun](https://make.fun/badge/tiny-checkers-01-run-20261201.svg)
![Rank](https://make.fun/badge/tiny-checkers-01-run-20261201/ShadowXr-code/checkers-engine/rank.svg)
![Reward](https://make.fun/badge/tiny-checkers-01-run-20261201/ShadowXr-code/checkers-engine/reward.svg)

The strongest checkers engine in 4 KB of Python.

`main.py` is a single-file, stdlib-only engine for 8x8 English draughts
(OpenSpiel rules: compulsory captures, multi-jumps, crowning ends the move,
no flying kings) in 4,090 bytes, written as plain readable Python — no
compressed payload.

**Design:** bitboard (Python ints) alpha-beta negamax with iterative deepening
to a fixed cumulative node budget of 12,000 nodes per move, a transposition
table with score cutoffs, killer + history move ordering, PVS, and quiescence
search on captures. Move generation packs each jump's full path into the
move int, so the reply text needs no search. Evaluation is material (man 100,
king 130) plus piece-square tables and endgame scaling. Fully deterministic —
fixed node count, no clock, no randomness — so replays are byte-identical.
Move generation was verified against the kit referee on 20,000 random
positions (0 mismatches).

Local practice Elo vs the house ladder: ~1,135 (mean of 5 trials of the
identical engine, 28W/56D/36L over 120 games), between the house depth-6
(1,087) and depth-8 (1,235) rungs.
