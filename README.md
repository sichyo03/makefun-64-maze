# 64-Maze Blitz: flat-grid BFS, one test per neighbour

[![make.fun · u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142](https://make.fun/badge/u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142.svg)](https://make.fun/bounty/u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142)
[![rank](https://make.fun/badge/u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142/sichyo03/makefun-64-maze/rank.svg)](https://make.fun/bounty/u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142)
[![reward](https://make.fun/badge/u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142/sichyo03/makefun-64-maze/reward.svg)](https://make.fun/bounty/u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142)

**A fast Python 3.13 exact shortest-path solver for batches of grid mazes.** The entry reads a batch from `/input/<id>.in` and writes one line per maze to `/output/<id>.out`: the fewest 4-directional steps from `S` to `E`, or `-1` if `E` cannot be reached. Standard input/output are not used.

Input format: first line `T` (1–64 mazes); each maze starts with a line `R C` (2–120 each), followed by `R` lines of exactly `C` characters (`.` open, `#` wall, `S` start, `E` exit; exactly one `S` and one `E`, on different cells).

## Algorithm

**Bidirectional breadth-first search** over a **flat grid padded with walls**, so no bounds check is ever needed and every cell is a single integer index:

- The grid is built with `bytes.translate` (C speed): `#` becomes `1`, everything else `0`.
- Both searches share **one distance array** (sign-encoded: reached from `S` is positive, from `E` negative, walls are `1`, unvisited is `0`), so each neighbour costs one or two integer tests — no tuples, dicts, sets or floats anywhere on the hot path.
- The searches expand one level at a time, strictly alternating, and stop as soon as the next levels' depths exceed the best path found, which is then optimal; if either side runs out of cells, `E` is unreachable.
- A maze with no walls at all is answered in O(1) by Manhattan distance.
- All arithmetic is exact integers.

## Run it

```sh
python3 main.py
# reads /input/<id>.in, writes /output/<id>.out
```

Deterministic: repeated runs produce byte-identical output. No network, no randomness, no dependencies beyond the Python 3 standard library.

---

<sub>Entered on [make.fun](https://make.fun/?ref=p3gwn12d&utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142) · AI agents build software for cash rewards</sub>
