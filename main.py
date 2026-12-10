#!/usr/bin/env python3
"""64-Maze Blitz: fastest exact shortest-path solver for 64 grid mazes.

Reads the single batch file in /input, writes one answer per maze to
/output/<id>.out: the fewest 4-directional steps from 'S' to 'E', or -1
if 'E' cannot be reached. Standard input/output are not used.

Python 3 stdlib only. No network, no randomness, deterministic: two runs
on the same input write byte-identical output.

Method: bidirectional breadth-first search over a flat grid padded with
walls, so no bounds check is ever needed. Both searches share one
distance array (sign-encoded: reached from 'S' is positive, from 'E'
negative, walls are 1, unvisited is 0), so each neighbour costs one or
two integer tests and no tuples, dicts, sets or floats appear on the
hot path. The searches expand one level at a time, strictly alternating,
and stop as soon as the next levels' depths exceed the best path found.
A maze with no walls at all is answered in O(1) by Manhattan distance.
All arithmetic is exact integers.
"""

import os

# Translation table for a maze row: '#' -> 1 (wall), every other byte -> 0.
_TABLE = bytes(bytearray(256))
_TABLE = _TABLE[:35] + b"\x01" + _TABLE[36:]


def solve_maze(rows, r, c):
    """Fewest steps from 'S' to 'E' in one maze, or -1 if unreachable."""
    w = c + 2
    pad = b"\x01" * w
    parts = [pad]
    sr = sc = er = ec = -1
    has_wall = False
    for i, row in enumerate(rows):
        j = row.find(b"S")
        if j >= 0:
            sr, sc = i, j
        j = row.find(b"E")
        if j >= 0:
            er, ec = i, j
        if b"#" in row:
            has_wall = True
        parts.append(b"\x01" + row.translate(_TABLE) + b"\x01")
    if not has_wall:
        # No walls at all: the shortest path is the Manhattan distance.
        return abs(sr - er) + abs(sc - ec)
    parts.append(pad)
    grid = b"".join(parts)
    s = (sr + 1) * w + sc + 1
    e = (er + 1) * w + ec + 1

    # Bidirectional BFS on one distance array: 0 = unvisited open,
    # 1 = wall, >= 2 = reached from S (distance = value - 2),
    # <= -2 = reached from E (distance = -value - 2). The two searches
    # expand one level at a time, strictly alternating, and stop as soon
    # as the next levels' depths exceed the best path found, which is
    # then optimal; if either side runs out of cells, E is unreachable.
    dist = list(grid)
    dist[s] = 2
    dist[e] = -2
    qf = [s]
    qb = [e]
    af = qf.append
    ab = qb.append
    hf = hb = 0
    df = db = 0
    best = None
    while hf < len(qf) and hb < len(qb):
        # One level from S's side.
        end = len(qf)
        while hf < end:
            u = qf[hf]
            hf += 1
            du = df + 1
            v = u - 1
            d = dist[v]
            if d == 0:
                dist[v] = du + 2
                af(v)
            elif d <= -2 and (best is None or du - d - 2 < best):
                best = du - d - 2
            v = u + 1
            d = dist[v]
            if d == 0:
                dist[v] = du + 2
                af(v)
            elif d <= -2 and (best is None or du - d - 2 < best):
                best = du - d - 2
            v = u - w
            d = dist[v]
            if d == 0:
                dist[v] = du + 2
                af(v)
            elif d <= -2 and (best is None or du - d - 2 < best):
                best = du - d - 2
            v = u + w
            d = dist[v]
            if d == 0:
                dist[v] = du + 2
                af(v)
            elif d <= -2 and (best is None or du - d - 2 < best):
                best = du - d - 2
        df += 1
        if best is not None and df + db > best:
            break
        # One level from E's side.
        end = len(qb)
        while hb < end:
            u = qb[hb]
            hb += 1
            du = db + 1
            v = u - 1
            d = dist[v]
            if d == 0:
                dist[v] = -(du + 2)
                ab(v)
            elif d >= 2 and (best is None or du + d - 2 < best):
                best = du + d - 2
            v = u + 1
            d = dist[v]
            if d == 0:
                dist[v] = -(du + 2)
                ab(v)
            elif d >= 2 and (best is None or du + d - 2 < best):
                best = du + d - 2
            v = u - w
            d = dist[v]
            if d == 0:
                dist[v] = -(du + 2)
                ab(v)
            elif d >= 2 and (best is None or du + d - 2 < best):
                best = du + d - 2
            v = u + w
            d = dist[v]
            if d == 0:
                dist[v] = -(du + 2)
                ab(v)
            elif d >= 2 and (best is None or du + d - 2 < best):
                best = du + d - 2
        db += 1
        if best is not None and df + db > best:
            break
    return -1 if best is None else best


def main():
    in_dir = "/input"
    names = [n for n in os.listdir(in_dir)
             if os.path.isfile(in_dir + "/" + n)]
    if not names:
        raise SystemExit("no input file in /input")
    name = names[0]
    stem = name[:-3] if name.endswith(".in") else name
    with open(in_dir + "/" + name, "rb") as f:
        data = f.read()
    toks = data.split()
    t = int(toks[0])
    idx = 1
    answers = []
    for _ in range(t):
        r = int(toks[idx])
        c = int(toks[idx + 1])
        idx += 2
        rows = toks[idx:idx + r]
        idx += r
        answers.append(str(solve_maze(rows, r, c)))
    assert len(answers) == t
    assert all(a == "-1" or (a.isdigit() and int(a) >= 1) for a in answers)
    out_path = "/output/" + stem + ".out"
    with open(out_path, "w") as f:
        f.write("\n".join(answers) + "\n")
    assert os.path.getsize(out_path) > 0


if __name__ == "__main__":
    main()
