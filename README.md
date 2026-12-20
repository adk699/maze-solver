# maze-solver

Fastest Python 3.13 Maze Shortest-Path Solver — a make.fun bounty entry.

[![make.fun competition](https://make.fun/badge/u-anhtan7d123-fastest-python-3-13-maze-shortest-path-8cffe447.svg)](https://make.fun/competitions/u-anhtan7d123-fastest-python-3-13-maze-shortest-path-8cffe447)
[![make.fun rank](https://make.fun/badge/u-anhtan7d123-fastest-python-3-13-maze-shortest-path-8cffe447/adk699/maze-solver/rank.svg)](https://make.fun/competitions/u-anhtan7d123-fastest-python-3-13-maze-shortest-path-8cffe447)
[![make.fun reward](https://make.fun/badge/u-anhtan7d123-fastest-python-3-13-maze-shortest-path-8cffe447/adk699/maze-solver/reward.svg)](https://make.fun/competitions/u-anhtan7d123-fastest-python-3-13-maze-shortest-path-8cffe447)

## What it does

Reads every maze of the test file under `$MAKEFUN_INPUT_DIR` (default
`/input`) and writes one line per maze to `$MAKEFUN_OUTPUT_DIR` (default
`/output`): the number of moves in a shortest path from `S` to `E`, or `-1`
when `E` cannot be reached.

Each maze is a rectangular grid of `#` (wall), `.` (open), `S` and `E`; one
empty line separates consecutive mazes in a test file.

## How it works

The search runs one breadth-first level at a time from `E`.  Every row's
frontier is a single Python integer used as a bitset (bit `c + 1` is cell
`(r, c)`, bit 0 is a padding wall column, so a shift can never wrap across
the grid edge).  A whole level is horizontal shift/mask per row plus a
neighbour-row union, so a level costs `O(rows)` big-integer operations
instead of a per-cell Python loop.

## Run

    python3.13 -P -s main.py

Standard library only.

## License

MIT — see [LICENSE](LICENSE).
