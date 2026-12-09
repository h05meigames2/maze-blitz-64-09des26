# SPDX-License-Identifier: MIT
"""64-Maze Blitz: fastest exact shortest-path solver.

Reads a batch of mazes from /input/<id>.in and writes one answer line
per maze to /output/<id>.out. Falls back to stdin -> stdout when /input
holds no .in file (so the public sample check via pipe still works).

Algorithm: bidirectional BFS over a flat grid padded with walls.
Queues are plain lists of integer cell indices with a head index;
no coordinate pairs, dicts or sets on the hot path.
"""

import os
import sys

WALL = 35  # ord('#')


def solve_one(lines, pos):
    """Solve one maze. lines[pos] is 'R C'; returns (answer, next pos)."""
    r, c = lines[pos].split()
    r = int(r)
    c = int(c)
    pos += 1
    w = c + 2
    n = (r + 2) * w
    grid = bytearray(b'#' * n)
    start = -1
    goal = -1
    for i in range(r):
        row = lines[pos]
        pos += 1
        base = (i + 1) * w + 1
        grid[base:base + c] = row
        s = row.find(b'S')
        if s >= 0:
            start = base + s
        e = row.find(b'E')
        if e >= 0:
            goal = base + e

    # Bidirectional BFS on ONE distance array: 0 unvisited,
    # >0 means dist from S + 1, <0 means -(dist from E + 1).
    d = [0] * n
    qa = [start]
    qb = [goal]
    d[start] = 1
    d[goal] = -1
    ha = hb = 0
    g = grid

    while ha < len(qa) and hb < len(qb):
        # Expand the smaller frontier, one whole layer at a time.
        if len(qa) - ha <= len(qb) - hb:
            end = len(qa)
            while ha < end:
                u = qa[ha]
                ha += 1
                du = d[u] + 1
                v = u - w
                if g[v] != WALL:
                    dv = d[v]
                    if dv == 0:
                        d[v] = du
                        qa.append(v)
                    elif dv < 0:
                        return du - dv - 2, pos
                v = u + w
                if g[v] != WALL:
                    dv = d[v]
                    if dv == 0:
                        d[v] = du
                        qa.append(v)
                    elif dv < 0:
                        return du - dv - 2, pos
                v = u - 1
                if g[v] != WALL:
                    dv = d[v]
                    if dv == 0:
                        d[v] = du
                        qa.append(v)
                    elif dv < 0:
                        return du - dv - 2, pos
                v = u + 1
                if g[v] != WALL:
                    dv = d[v]
                    if dv == 0:
                        d[v] = du
                        qa.append(v)
                    elif dv < 0:
                        return du - dv - 2, pos
        else:
            end = len(qb)
            while hb < end:
                u = qb[hb]
                hb += 1
                du = d[u] - 1
                v = u - w
                if g[v] != WALL:
                    dv = d[v]
                    if dv == 0:
                        d[v] = du
                        qb.append(v)
                    elif dv > 0:
                        return dv - du - 2, pos
                v = u + w
                if g[v] != WALL:
                    dv = d[v]
                    if dv == 0:
                        d[v] = du
                        qb.append(v)
                    elif dv > 0:
                        return dv - du - 2, pos
                v = u - 1
                if g[v] != WALL:
                    dv = d[v]
                    if dv == 0:
                        d[v] = du
                        qb.append(v)
                    elif dv > 0:
                        return dv - du - 2, pos
                v = u + 1
                if g[v] != WALL:
                    dv = d[v]
                    if dv == 0:
                        d[v] = du
                        qb.append(v)
                    elif dv > 0:
                        return dv - du - 2, pos
    return -1, pos


def solve_all(data):
    lines = data.split(b'\n')
    t = int(lines[0])
    pos = 1
    out = []
    for _ in range(t):
        ans, pos = solve_one(lines, pos)
        out.append(str(ans))
    return '\n'.join(out) + '\n'


def main():
    in_dir = '/input'
    in_file = None
    if os.path.isdir(in_dir):
        for name in os.listdir(in_dir):
            if name.endswith('.in'):
                in_file = os.path.join(in_dir, name)
                break
    if in_file is not None:
        with open(in_file, 'rb') as f:
            data = f.read()
        result = solve_all(data)
        out_dir = '/output'
        os.makedirs(out_dir, exist_ok=True)
        base = os.path.basename(in_file)
        out_path = os.path.join(out_dir, base[:-3] + '.out')
        with open(out_path, 'wb') as f:
            f.write(result.encode('ascii'))
    else:
        data = sys.stdin.buffer.read()
        sys.stdout.write(solve_all(data))


if __name__ == '__main__':
    main()
