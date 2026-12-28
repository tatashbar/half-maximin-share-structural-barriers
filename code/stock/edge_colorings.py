#!/usr/bin/env python3
"""Edge colorings in the proof of the theorem on stocks of size eight (four roles).

The tiles of a stock are divided among four roles, with 5111, 4211, 3311, 3221 or 2222 tiles.
For each choice R of the tiles that remain when one tile of every role is removed (four tiles),
the six pairs inside R carry at most two labels; two disjoint pairs never carry the same label;
there are six labels.  The program lists all colorings of the pairs with these properties, up to
the names of the labels, by a complete search.  It uses the standard library only.

With the option --z3 the four systems written in the text are decided a second time by the
solver z3 (Python package z3-solver), with two labels per quartet, and with three as a control.
"""
import sys
from itertools import combinations, product


def colorings(quartets, labels=6):
    edges = sorted({frozenset(p) for q in quartets for p in combinations(q, 2)}, key=sorted)
    inside = [[i for i, e in enumerate(edges) if e <= set(q)] for q in quartets]
    color = [-1] * len(edges)
    count = [0, 0]                       # complete colorings, search nodes

    def search(i, used):
        count[1] += 1
        if i == len(edges):
            count[0] += 1
            return
        for c in range(min(used + 1, labels)):
            if any(color[j] == c and not (edges[j] & edges[i]) for j in range(i)):
                continue
            color[i] = c
            if all(len({color[j] for j in q if color[j] >= 0}) <= 2 for q in inside if i in q):
                search(i + 1, max(used, c + 1))
            color[i] = -1

    search(0, 0)
    return len(edges), len(quartets), count[0], count[1]


def remaining(profile):
    roles, k = [], 0
    for size in profile:
        roles.append(range(k, k + size))
        k += size
    return sorted({tuple(x for x in range(k) if x not in t) for t in product(*roles)})


def report(name, quartets):
    e, q, n, nodes = colorings(quartets)
    print(f"{name}: pairs {e}, quartets {q}, colorings {n}, search nodes {nodes}")
    return n


assert report("control, one quartet", [(0, 1, 2, 3)]) > 0
bad = 0
for p in [(5, 1, 1, 1), (4, 2, 1, 1), (3, 3, 1, 1), (3, 2, 2, 1), (2, 2, 2, 2)]:
    bad += report("all quartets of the profile " + "".join(map(str, p)), remaining(p))
bad += report("system of the text, 5111", list(combinations(range(5), 4)))
bad += report("system of the text, 4211", [(0,) + s for s in combinations(range(1, 5), 3)])
bad += report("system of the text, 3311 and 3221", [(0, 1) + s for s in combinations(range(2, 5), 2)])
assert bad == 0
print("OK no coloring exists")

if "--z3" in sys.argv[1:]:
    import z3
    A = [f"a{i}" for i in range(5)]
    B = [f"b{i}" for i in range(3)]
    systems = {
        "5111": list(combinations(A, 4)),
        "4211": [q + ("b0",) for q in combinations(A[:4], 3)],
        "3311": [tuple(A[:2]) + q for q in combinations(B, 2)],
        "3221": [p + ("b0", "c0") for p in combinations(A[:3], 2)],
    }
    for cap in (2, 3):
        for name, quartets in systems.items():
            edges = sorted({tuple(sorted(e)) for q in quartets for e in combinations(q, 2)})
            c = {e: z3.Int(str(e)) for e in edges}
            s = z3.Solver()
            for e in edges:
                s.add(c[e] >= 0, c[e] < 6)
            for e, f in combinations(edges, 2):
                if not set(e) & set(f):
                    s.add(c[e] != c[f])
            for q in quartets:
                es = [c[tuple(sorted(e))] for e in combinations(q, 2)]
                for t in combinations(es, cap + 1):
                    s.add(z3.Not(z3.Distinct(*t)))
            answer = s.check()
            print(f"z3, {name}, at most {cap} labels in a quartet: {answer}")
            assert answer == (z3.unsat if cap == 2 else z3.sat)
    print("OK z3 agrees")
