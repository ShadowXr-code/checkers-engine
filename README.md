# Checkers Engine

![make.fun](https://make.fun/badge/tiny-checkers-01-run-20261201.svg)
![Rank](https://make.fun/badge/tiny-checkers-01-run-20261201/ShadowXr-code/checkers-engine/rank.svg)
![Reward](https://make.fun/badge/tiny-checkers-01-run-20261201/ShadowXr-code/checkers-engine/reward.svg)

The strongest checkers engine in 4 KB of Python.

`main.py` is a single-file, stdlib-only engine for 8x8 English draughts
(OpenSpiel rules: compulsory captures, multi-jumps, crowning ends the move,
no flying kings) in 3,869 bytes. The engine source is compressed with lzma
and base85 inside the file (the rules allow a compressed payload); it
unpacks and runs on import with no other file.

**Design:** bitboard (Python ints) alpha-beta negamax with iterative deepening
to a fixed cumulative node budget of 8,000 nodes per move, a transposition
table with score cutoffs, killer + history move ordering, PVS, and quiescence
search on captures. Evaluation is material (man 100, king 250) plus
piece-square tables and endgame scaling. Fully deterministic — fixed node
count, no clock, no randomness (fixed-seed Zobrist) — so replays are
byte-identical. Move generation was verified against the kit referee on
20,000 random positions (0 mismatches).

Local practice Elo vs the house ladder: ~1,055 (mean of 4 trials of the
identical engine, 23W/45D/28L over 96 games), between the house depth-6
(1,087) and depth-4 (911) rungs.
