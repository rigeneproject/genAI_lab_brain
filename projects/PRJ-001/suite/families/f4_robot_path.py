"""F4. Mobile robot on a grid with a battery and chargers: least-energy path."""
import heapq
from suite.common import rng, task

FAMILY = "F4"
TITLE = "Least-energy path of a battery-limited mobile robot"
DOMAINS = ["robotics", "logistics", "energy"]
COMPETENCES = ["motion planning", "graph algorithms", "energy budgeting"]
SUBPROBLEMS = ["SP06-resource-shortest-path", "SP14-feasibility-check"]

STATEMENT = (
    "A robot moves on a grid by one cell up, down, left or right. Entering a cell costs its terrain value in "
    "energy; cells marked -1 are obstacles. The battery starts full at capacity B and must never go below 0; "
    "after paying to enter a charger cell the battery is refilled to B. Find a path from start to goal with "
    'the least total energy. Answer as JSON: {"path": [[row, col], ...] from start to goal, "energy": integer}.')


def _search(pub):
    g, B = pub["grid"], pub["B"]
    n = len(g)
    chargers = {tuple(c) for c in pub["chargers"]}
    start, goal = tuple(pub["start"]), tuple(pub["goal"])
    best = {(start, B): 0}
    prev = {}
    heap = [(0, start, B)]
    while heap:
        e, cell, b = heapq.heappop(heap)
        if best.get((cell, b), None) != e:
            continue
        if cell == goal:
            path, s = [list(cell)], (cell, b)
            while s in prev:
                s = prev[s]
                path.append(list(s[0]))
            return e, path[::-1]
        for dr, dc in ((1, 0), (-1, 0), (0, 1), (0, -1)):
            r2, c2 = cell[0] + dr, cell[1] + dc
            if 0 <= r2 < n and 0 <= c2 < n and g[r2][c2] > 0:
                nb = b - g[r2][c2]
                if nb < 0:
                    continue
                if (r2, c2) in chargers:
                    nb = B
                s2 = ((r2, c2), nb)
                if e + g[r2][c2] < best.get(s2, 10 ** 9):
                    best[s2] = e + g[r2][c2]
                    prev[s2] = (cell, b)
                    heapq.heappush(heap, (e + g[r2][c2], (r2, c2), nb))
    return None, None


def generate(seed, level):
    r = rng(FAMILY, seed, level)
    n = 5 + level
    while True:
        grid = [[(-1 if r.random() < 0.15 else r.randint(1, 4)) for _ in range(n)] for _ in range(n)]
        start, goal = [0, 0], [n - 1, n - 1]
        grid[0][0], grid[n - 1][n - 1] = 1, 1
        free = [[i, j] for i in range(n) for j in range(n) if grid[i][j] > 0 and [i, j] not in (start, goal)]
        chargers = r.sample(free, 1 + level // 2)
        pub = {"grid": grid, "B": r.randint(n, 2 * n), "start": start, "goal": goal, "chargers": sorted(chargers)}
        e, _ = _search(pub)
        if e is not None:
            return task(FAMILY, seed, level, STATEMENT, pub, {"optimum": e})


def solve(pub):
    e, path = _search(pub)
    return {"path": path, "energy": e}


def verify(t, ans):
    pub = t["public"]
    g, B, n = pub["grid"], pub["B"], len(pub["grid"])
    chargers = {tuple(c) for c in pub["chargers"]}
    try:
        path, rep = [tuple(p) for p in ans["path"]], ans["energy"]
    except (KeyError, TypeError):
        return False, "malformed answer"
    if not path or list(path[0]) != pub["start"] or list(path[-1]) != pub["goal"]:
        return False, "path does not join start and goal"
    b, e = B, 0
    for (r1, c1), (r2, c2) in zip(path, path[1:]):
        if abs(r1 - r2) + abs(c1 - c2) != 1 or not (0 <= r2 < n and 0 <= c2 < n) or g[r2][c2] <= 0:
            return False, "illegal move"
        b -= g[r2][c2]
        e += g[r2][c2]
        if b < 0:
            return False, "battery below zero"
        if (r2, c2) in chargers:
            b = B
    if e != t["hidden"]["optimum"]:
        return False, "not optimal"
    if rep != e:
        return False, "reported energy does not match the path"
    return True, "ok"


def mutate(ans, r):
    return {"path": ans["path"], "energy": ans["energy"] + r.choice([-1, 1, 2])}
