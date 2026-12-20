"""Fastest Python 3.13 maze shortest-path solver.

Reads every maze of the test file and writes one answer per maze: the number
of moves in a shortest path from S to E, or -1 when E cannot be reached.

Each maze is searched one level at a time from the E side, like a breadth
first search, but every row's frontier is one Python integer used as a
bitset: bit c+1 of row r is cell (r, c), bit 0 is a padding wall column so
no shift can wrap across the grid edge.  A level's moves are a few big-int
operations per row instead of a per-cell Python loop.
"""
import os

HASH = 35


TRANS = bytes.maketrans(b"#SE.", b"0111")


def _open_rows(lines):
    """Open-cell bitmask per row: bit c+1 set when cell c is not '#'.

    Built with int() on a translated 0/1 string: no per-cell Python loop.
    """
    return [int(line[::-1].translate(TRANS), 2) << 1 for line in lines]


def solve_maze(lines, cols):
    rows = len(lines)
    open_rows = [line for line in lines if line]
    text = b"".join(open_rows)
    s = text.find(b"S")
    e = text.find(b"E")
    sr, sc = divmod(s, cols)
    target = 1 << (sc + 1)
    open_ = _open_rows(open_rows)

    front = [0] * rows
    er, ec = divmod(e, cols)
    front[er] = 1 << (ec + 1)
    seen = front[:]
    dist = 0
    while True:
        dist += 1
        nxt = [0] * rows
        for r in range(rows):
            f = front[r]
            if f:
                nxt[r] = ((f << 1) | (f >> 1)) & open_[r]
        # Copy the previous layer once so vertical propagation is a flat
        # zip over (prev row, current row, next row) without index lookups
        # into the old list on every row.
        prev = [0] + front + [0]
        for r in range(rows):
            m = open_[r]
            nb = nxt[r] | prev[r] | prev[r + 2]
            nxt[r] = nb & m & ~seen[r]
        live = False
        for v in nxt:
            if v:
                live = True
                break
        if nxt[sr] & target:
            return dist
        if not live:
            return -1
        for r in range(rows):
            seen[r] |= nxt[r]
        front = nxt


def solve_test(raw):
    answers = []
    pos = 0
    n = len(raw)
    while pos < n:
        end = raw.find(b"\n\n", pos)
        if end < 0:
            block = raw[pos:]
            pos = n
        else:
            block = raw[pos:end]
            pos = end + 2
        lines = block.rstrip(b"\n").split(b"\n")
        answers.append(solve_maze(lines, len(lines[0])))
    return answers


def main():
    in_dir = os.environ.get("MAKEFUN_INPUT_DIR", "/input")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    for name in sorted(n for n in os.listdir(in_dir) if n.endswith(".in")):
        with open(os.path.join(in_dir, name), "rb") as fh:
            raw = fh.read()
        out = solve_test(raw)
        with open(os.path.join(out_dir, name[:-3] + ".out"), "w", encoding="ascii", newline="\n") as fh:
            fh.write("\n".join(str(x) for x in out))
            fh.write("\n")


if __name__ == "__main__":
    main()
