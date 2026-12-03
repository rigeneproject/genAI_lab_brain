"""SK-T02 exact discrete optimisation for small instances. Generic: no task objects.

- best_subset: exhaustive search over subsets with a feasibility test (up to about 2^20 subsets).
- best_assignment: exhaustive search over one choice per position (up to about 10^6 combinations).
- MinCostFlow: successive shortest paths with Bellman-Ford queues; integer capacities.
- resource_shortest_path: Dijkstra over (node, resource) states with refills.
"""
import heapq
from itertools import combinations, product


def search_size(n_items=None, choices_per_position=None, positions=None):
    """Number of candidates an exhaustive search would visit: decide before searching."""
    if n_items is not None:
        return 2 ** n_items
    return choices_per_position ** positions


def best_subset(items, feasible, objective, minimise=True):
    """Return (best value, best subset as a list in the order of items) over all feasible subsets.

    Items may be of any type, comparable or not (dicts included). Returns None if no subset is feasible.
    """
    best = None
    for n in range(len(items) + 1):
        for c in combinations(items, n):
            if feasible(c):
                v = objective(c)
                if best is None or (v < best[0] if minimise else v > best[0]):
                    best = (v, list(c))
    return best


def best_assignment(options_per_position, objective, maximise=True):
    best = None
    for cfg in product(*options_per_position):
        v = objective(cfg)
        if best is None or (v > best[0] if maximise else v < best[0]):
            best = (v, list(cfg))
    return best


class MinCostFlow:
    def __init__(self, n):
        self.g = [[] for _ in range(n)]

    def add_edge(self, u, v, cap, cost):
        self.g[u].append([v, cap, cost, len(self.g[v])])
        self.g[v].append([u, 0, -cost, len(self.g[u]) - 1])
        return (u, len(self.g[u]) - 1)

    def flow(self, s, t, limit=None):
        total_flow = total_cost = 0
        n = len(self.g)
        while limit is None or total_flow < limit:
            dist, prev, inq, queue = [None] * n, [None] * n, [False] * n, [s]
            dist[s] = 0
            while queue:
                u = queue.pop(0)
                inq[u] = False
                for k, (v, cap, c, _) in enumerate(self.g[u]):
                    if cap > 0 and (dist[v] is None or dist[u] + c < dist[v]):
                        dist[v], prev[v] = dist[u] + c, (u, k)
                        if not inq[v]:
                            inq[v] = True
                            queue.append(v)
            if dist[t] is None:
                break
            f, v = None, t
            while v != s:
                u, k = prev[v]
                f = self.g[u][k][1] if f is None else min(f, self.g[u][k][1])
                v = u
            if limit is not None:
                f = min(f, limit - total_flow)
            v = t
            while v != s:
                u, k = prev[v]
                self.g[u][k][1] -= f
                self.g[v][self.g[u][k][3]][1] += f
                v = u
            total_flow += f
            total_cost += f * dist[t]
        return total_flow, total_cost

    def edge_flow(self, handle, original_cap):
        u, k = handle
        return original_cap - self.g[u][k][1]


def resource_shortest_path(neighbours, start, goal, capacity, refill_nodes=()):
    """Least-cost path when each step uses resource equal to its cost and the resource must stay >= 0.

    neighbours(node) yields (next_node, cost). Entering a node in refill_nodes resets the resource to
    capacity after paying. Returns (cost, path) or (None, None).
    """
    refill = set(refill_nodes)
    best = {(start, capacity): 0}
    prev = {}
    heap = [(0, 0, start, capacity)]
    tie = 0
    while heap:
        c, _, node, res = heapq.heappop(heap)
        if best.get((node, res)) != c:
            continue
        if node == goal:
            path, st = [node], (node, res)
            while st in prev:
                st = prev[st]
                path.append(st[0])
            return c, path[::-1]
        for nxt, step in neighbours(node):
            r2 = res - step
            if r2 < 0:
                continue
            if nxt in refill:
                r2 = capacity
            if c + step < best.get((nxt, r2), float("inf")):
                best[(nxt, r2)] = c + step
                prev[(nxt, r2)] = (node, res)
                tie += 1
                heapq.heappush(heap, (c + step, tie, nxt, r2))
    return None, None
