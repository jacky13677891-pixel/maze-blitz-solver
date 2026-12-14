"""Breadth-first solver for the 64-Maze Blitz bounty.

Each input file holds several mazes. For every maze the solver
reports the fewest four-directional steps from S to E, or -1 when
the exit cannot be reached. Files come from MAKEFUN_INPUT_DIR
(default /input) and answers go to MAKEFUN_OUTPUT_DIR (default
/output), one .out file per .in file. Without input files the
same format is read from stdin and answers go to stdout.
"""
import os
import sys
from collections import deque


def shortest_path(rows, cols, grid, start, goal):
    """Breadth-first search over the flattened grid.

    The search stops the moment the goal cell is first reached,
    which is the shortest possible route in an unweighted maze.
    """
    flat = "".join(grid)
    distance = [-1] * (rows * cols)
    distance[start] = 0
    queue = deque([start])
    while queue:
        cell = queue.popleft()
        step = distance[cell] + 1
        row, col = divmod(cell, cols)
        neighbours = (
            (cell - cols, row > 0),
            (cell + cols, row + 1 < rows),
            (cell - 1, col > 0),
            (cell + 1, col + 1 < cols),
        )
        for nxt, inside in neighbours:
            if inside and distance[nxt] < 0 and flat[nxt] != "#":
                if nxt == goal:
                    return step
                distance[nxt] = step
                queue.append(nxt)
    return -1


def solve_text(text):
    """Parse the maze batch format and answer every maze."""
    lines = text.splitlines()
    pos = 0

    def skip_blank():
        nonlocal pos
        while pos < len(lines) and not lines[pos].strip():
            pos += 1

    skip_blank()
    if pos >= len(lines):
        return []
    total = int(lines[pos].split()[0])
    pos += 1
    answers = []
    for _ in range(total):
        skip_blank()
        rows, cols = map(int, lines[pos].split()[:2])
        pos += 1
        grid = []
        start = goal = -1
        for r in range(rows):
            row = lines[pos] if pos < len(lines) else ""
            pos += 1
            row = row[:cols].ljust(cols, "#")
            grid.append(row)
            s = row.find("S")
            e = row.find("E")
            if s >= 0:
                start = r * cols + s
            if e >= 0:
                goal = r * cols + e
        if start < 0 or goal < 0:
            answers.append(-1)
        else:
            answers.append(shortest_path(rows, cols, grid, start, goal))
    return answers


def main():
    input_dir = os.environ.get("MAKEFUN_INPUT_DIR", "/input")
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    names = []
    if os.path.isdir(input_dir):
        names = sorted(n for n in os.listdir(input_dir) if n.endswith(".in"))
    if names:
        os.makedirs(output_dir, exist_ok=True)
        for name in names:
            with open(os.path.join(input_dir, name), encoding="utf-8") as fh:
                answers = solve_text(fh.read())
            out = os.path.join(output_dir, os.path.splitext(name)[0] + ".out")
            with open(out, "w", encoding="utf-8") as fh:
                fh.write("\n".join(map(str, answers)))
                fh.write("\n" if answers else "")
    else:
        data = sys.stdin.read()
        if data.strip():
            sys.stdout.write("\n".join(map(str, solve_text(data))) + "\n")


if __name__ == "__main__":
    main()
