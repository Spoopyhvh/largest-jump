"""Verify connected-extrema.md. Python 3.10+, no dependencies.

Every connected graph has a vertex whose deletion leaves a connected graph,
e.g. a spanning tree leaf. Thus, starting from K1, we cover the entire
next order by adding a vertex with each possible nonempty neighborhood.
Canonical codes remove isomorphic copies without any graph library.
"""
from argparse import ArgumentParser
from itertools import permutations, product


def check(condition, data):
    if not condition:
        raise AssertionError(data)


def vertices(mask):
    while mask:
        bit = mask & -mask
        mask -= bit
        yield bit.bit_length() - 1


def canonical(graph):
    """Minimize the adjacency code over all orders within invariant classes."""
    n = len(graph)
    colors = [v.bit_count() for v in graph]
    while True:
        signatures = [
            (colors[u], tuple(sorted(colors[v] for v in vertices(row))))
            for u, row in enumerate(graph)
        ]
        names = {sig: i for i, sig in enumerate(sorted(set(signatures)))}
        nxt = [names[sig] for sig in signatures]
        if len(names) == len(set(colors)):
            break
        colors = nxt
    groups = [[u for u in range(n) if nxt[u] == color] for color in range(len(names))]
    choices = []
    for group in groups:
        # A class of pairwise twins is freely permutable, so an arbitrary
        # order for it produces the same adjacency code.
        u = group[0]
        twins = all(not ((graph[u] ^ graph[v]) & ~((1 << u) | (1 << v)))
                    for v in group[1:])
        choices.append([group] if twins else permutations(group))
    best = None
    for blocks in product(*choices):
        order = [u for block in blocks for u in block]
        code = 0
        for i, u in enumerate(order):
            for j in range(i):
                code = (code << 1) | ((graph[u] >> order[j]) & 1)
        if best is None or code < best:
            best = code
    return best


def grow(graphs):
    classes = {}
    for graph in graphs:
        n = len(graph)
        for neighbors in range(1, 1 << n):
            next_graph = list(graph) + [neighbors]
            for v in vertices(neighbors):
                next_graph[v] |= 1 << n
            classes.setdefault(canonical(next_graph), next_graph)
    return list(classes.values())


def count(graph):
    n = len(graph)
    full = (1 << n) - 1
    z = [0] * (n + 1)
    for mask in range(1, full + 1):
        # Flood the induced subgraph, then run parallel rounds of forcing.
        reached = mask & -mask
        while reached != mask:
            nxt = reached
            for u in vertices(reached):
                nxt |= graph[u] & mask
            if nxt == reached:
                break
            reached = nxt
        if reached != mask:
            continue
        blue = mask
        while blue != full:
            add = 0
            for u in vertices(blue):
                white = graph[u] & ~blue
                if white.bit_count() == 1:
                    add |= white
            if not add:
                break
            blue |= add
        if blue == full:
            z[mask.bit_count()] += 1
    return tuple(z)


def verify(graphs, n):
    groups = {}
    for graph in graphs:
        p = sum(x.bit_count() == 1 for x in graph)
        groups.setdefault(p, []).append(count(graph))
    check(set(groups) == (set(range(n)) if n >= 4 else {0, 2}), (n, groups.keys()))
    for p, vectors in groups.items():
        lower = tuple(map(min, zip(*vectors)))
        upper = tuple(map(max, zip(*vectors)))
        if p == 0:
            least = greatest = n <= 4
        elif p == 1:
            least, greatest = n == 4, n <= 5
        else:
            least, greatest = n <= p + 2 or p == 4, n <= p + 2
        check((lower in vectors) == least, ("least", n, p, lower))
        check((upper in vectors) == greatest, ("greatest", n, p, upper))
        if p == 4 and n >= 7:
            check(lower == (0,) * (n - 2) + (4, 4, 1), (n, lower))
            check(vectors.count(lower) == 1, (n, vectors.count(lower)))
        if n == 5 and p == 1:
            rows = sorted(z[2:5] for z in vectors)
            check(rows == [(0, 4, 4), (2, 6, 4), (3, 3, 3), (4, 6, 4), (4, 6, 4)], rows)
    return len(groups)


def main():
    parser = ArgumentParser(description=__doc__)
    parser.add_argument("--through", type=int, default=7,
                        help="maximum order (default 7); growth is exponential")
    limit = parser.parse_args().through
    if limit < 3:
        parser.error("--through must be at least 3")
    graphs = [[0]]
    families = total = subsets = 0
    print("order  connected graphs  families  nonempty subsets")
    for n in range(2, limit + 1):
        graphs = grow(graphs)
        if n < 3:
            continue
        f = verify(graphs, n)
        g = len(graphs)
        s = g * ((1 << n) - 1)
        total += g
        families += f
        subsets += s
        print(f"{n:5}  {g:16}  {f:8}  {s:16}")
    print(f"PASS: {total} unlabelled connected graphs, {families} families, "
          f"{subsets} nonempty subsets.")


if __name__ == "__main__":
    main()
