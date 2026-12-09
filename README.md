# Maze Blitz — Fastest Python Solver

[![make.fun · u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142](https://make.fun/badge/u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142.svg)](https://make.fun/bounty/u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142)
[![rank](https://make.fun/badge/u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142/h05meigames2/maze-blitz-64-09des26/rank.svg)](https://make.fun/bounty/u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142)
[![reward](https://make.fun/badge/u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142/h05meigames2/maze-blitz-64-09des26/reward.svg)](https://make.fun/bounty/u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142)

[View the bounty on make.fun](https://make.fun/bounty/u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142)

A fast, exact shortest-path solver for batches of grid mazes, written in pure Python 3.13 (standard library only, no network). Built for make.fun's "64-Maze Blitz: Fastest Python Solver Wins" bounty.

## How it works

- **Bidirectional BFS**: the search expands from `S` and from `E` at the same time, always growing the smaller frontier one layer at a time, and stops the moment the two sides meet.
- **Flat grid with wall padding**: each maze is laid out as one flat byte array with a one-cell wall border, so neighbours are just `u - W`, `u + W`, `u - 1`, `u + 1` — no bounds checks, no coordinate pairs.
- **One distance array**: `0` means unvisited, positive means distance from `S` (+1), negative means distance from `E` (+1, negated). One allocation per maze, one lookup per neighbour.
- **Plain integer queues**: lists of cell indices with a head index — no dicts, no sets on the hot path.

## Usage

Grading mode (as the bounty runs it): the program reads the single batch file in `/input` and writes the answers to `/output` with the same base name:

```text
/input/<id>.in  ->  /output/<id>.out
```

When `/input` holds no `.in` file it falls back to stdin -> stdout, so the public sample check works:

```bash
python3 main.py < sample.txt
```

Input format: line 1 is `T` (1..64). Each maze starts with `R C`, then `R` lines of `C` characters (`.`, `#`, `S`, `E`; exactly one `S` and one `E`). Output: one line per maze, the minimum number of 4-directional steps from `S` to `E`, or `-1` if unreachable.

## License

MIT — see [LICENSE](LICENSE).

## Verified locally

- Public sample: `8`, `-1` — passed.
- All 3 kit examples (`ex1-brief`, `ex2-edges`, `p1-practice`) byte-identical to the kit reference outputs, and sha256-identical across repeated runs.
- 200 random mazes (2x2 up to 120x120, including 2x120, 120x2 and unreachable ones) agree with an independent one-directional BFS.
- Timing on `p1-practice.in` (~212,000 cells): ~0.05–0.09 s wall, about 2x faster than a plain one-directional BFS (~0.12 s) on the same machine — well under the 0.75 s cap per test.
