"""Fastest exact shortest-path solver for batches of 2D grid mazes.

Reads a batch from /input/<id>.in and writes one answer per maze to
/output/<id>.out (grading mode). If /input holds no case file, reads stdin
and writes stdout instead, so the public sample check works as documented.

Method: bidirectional breadth-first search over a flat grid padded with
walls, level by level, always expanding the smaller frontier. Distances are
kept in two flat int lists (0 = open/unvisited, 1 = wall or distance 0, so a
single `if not d[v]` test skips both walls and visited cells). A wall-free
maze is answered at once with the Manhattan distance.
"""

import os
import sys

_TR = bytes.maketrans(b"#.SE", bytes((1, 0, 0, 0)))


def _solve(g, W, s, e):
    """Shortest S->E distance on flat padded grid g (bytearray, 1 = wall).

    dS/dE hold dist+1 per cell (0 = open and unvisited; walls start at 1).
    Returns the fewest steps, or -1.
    """
    dS = list(g)
    dE = list(g)
    dS[s] = 1
    dE[e] = 1
    fs = [s]
    fe = [e]
    fl = 0
    el = 0
    best = None
    while True:
        if len(fs) <= len(fe):
            nxt = []
            ap = nxt.append
            store = fl + 2  # dist+1 of the nodes this level generates
            for u in fs:
                v = u - W
                if not dS[v]:
                    dv = dE[v]
                    if dv:
                        c = fl + dv
                        if best is None or c < best:
                            best = c
                    else:
                        dS[v] = store
                        ap(v)
                v = u + W
                if not dS[v]:
                    dv = dE[v]
                    if dv:
                        c = fl + dv
                        if best is None or c < best:
                            best = c
                    else:
                        dS[v] = store
                        ap(v)
                v = u - 1
                if not dS[v]:
                    dv = dE[v]
                    if dv:
                        c = fl + dv
                        if best is None or c < best:
                            best = c
                    else:
                        dS[v] = store
                        ap(v)
                v = u + 1
                if not dS[v]:
                    dv = dE[v]
                    if dv:
                        c = fl + dv
                        if best is None or c < best:
                            best = c
                    else:
                        dS[v] = store
                        ap(v)
            fs = nxt
            fl += 1
            if best is not None and best <= fl + el:
                return best
            if not fs:
                return -1 if best is None else best
        else:
            nxt = []
            ap = nxt.append
            store = el + 2
            for u in fe:
                v = u - W
                if not dE[v]:
                    dv = dS[v]
                    if dv:
                        c = el + dv
                        if best is None or c < best:
                            best = c
                    else:
                        dE[v] = store
                        ap(v)
                v = u + W
                if not dE[v]:
                    dv = dS[v]
                    if dv:
                        c = el + dv
                        if best is None or c < best:
                            best = c
                    else:
                        dE[v] = store
                        ap(v)
                v = u - 1
                if not dE[v]:
                    dv = dS[v]
                    if dv:
                        c = el + dv
                        if best is None or c < best:
                            best = c
                    else:
                        dE[v] = store
                        ap(v)
                v = u + 1
                if not dE[v]:
                    dv = dS[v]
                    if dv:
                        c = el + dv
                        if best is None or c < best:
                            best = c
                    else:
                        dE[v] = store
                        ap(v)
            fe = nxt
            el += 1
            if best is not None and best <= fl + el:
                return best
            if not fe:
                return -1 if best is None else best


def solve_all(data):
    lines = data.split(b"\n")
    t = int(lines[0])
    idx = 1
    out = []
    for _ in range(t):
        r, c = lines[idx].split()
        R = int(r)
        C = int(c)
        idx += 1
        W = C + 2
        g = bytearray(b"\x01" * ((R + 2) * W))
        s = e = -1
        sr = sc = er = ec = 0
        nwalls = 0
        base = W + 1
        for row in range(R):
            line = lines[idx]
            idx += 1
            nwalls += line.count(b"#")
            si = line.find(b"S")
            if si >= 0:
                s = base + row * W + si
                sr = row
                sc = si
            ei = line.find(b"E")
            if ei >= 0:
                e = base + row * W + ei
                er = row
                ec = ei
            tr = line.translate(_TR)
            if len(tr) != C:
                tr = (tr + b"\x01" * C)[:C]
            g[base + row * W:base + row * W + C] = tr
        if nwalls == 0:
            out.append(str(abs(sr - er) + abs(sc - ec)))
        else:
            out.append(str(_solve(g, W, s, e)))
    return ("\n".join(out) + "\n").encode()


def main():
    in_dir = os.environ.get("MAKEFUN_INPUT_DIR") or "/input"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    in_path = None
    out_path = None
    try:
        if os.path.isdir(in_dir):
            names = sorted(os.listdir(in_dir))
            if names:
                in_path = os.path.join(in_dir, names[0])
                name = names[0]
                out_path = os.path.join(out_dir, name[:-3] + ".out" if name.endswith(".in") else name + ".out")
    except OSError:
        in_path = None
    if in_path is not None:
        with open(in_path, "rb") as f:
            data = f.read()
    else:
        data = sys.stdin.buffer.read()
    result = solve_all(data)
    if out_path is not None:
        os.makedirs(out_dir, exist_ok=True)
        with open(out_path, "wb") as f:
            f.write(result)
    else:
        sys.stdout.buffer.write(result)


if __name__ == "__main__":
    main()
