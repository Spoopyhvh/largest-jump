"""Exact finite checks for unicyclic-extrema.md, Python 3.10+, standard library.

Run python verify.py. No graph packages, downloads, or data files required.
"""
from argparse import ArgumentParser
from functools import cache
from itertools import product


def require(condition, detail):
    if not condition:
        raise AssertionError(detail)


@cache
def rooted(size):
    """A rooted tree is the sorted tuple of its children's rooted trees."""
    if size == 1:
        return ((),)
    candidates = [(j, node) for j in range(1, size) for node in rooted(j)]

    def children(left, first):
        if not left:
            yield ()
            return
        for i in range(first, len(candidates)):
            j, node = candidates[i]
            if j > left:
                break
            for rest in children(left - j, i):
                yield (node,) + rest

    return tuple(children(size - 1, 0))


def compositions(n, k):
    """Ordered k-tuples of positive parts with sum n."""
    if k == 1:
        yield (n,)
        return
    for j in range(1, n - k + 2):
        for rest in compositions(n - j, k - 1):
            yield (j,) + rest


def canonical_cycle(ring):
    """The unique cycle can be rotated and reversed, independently of branches."""
    size = len(ring)
    for seq in (ring, ring[::-1]):
        for shift in range(size):
            if seq[shift:] + seq[:shift] < ring:
                return False
    return True


def unicyclic(n):
    # Every graph has a unique cycle. Deleting its edges leaves a rooted
    # tree per cycle vertex. Two cyclic tuples yield isomorphic graphs
    # precisely when they agree up to rotation and reversal.
    for c in range(3, n + 1):
        for sizes in compositions(n, c):
            for ring in product(*(rooted(s) for s in sizes)):
                if canonical_cycle(ring):
                    yield ring


def adjacency(ring):
    c = len(ring)
    adj = [0] * c

    def edge(u, v):
        adj[u] |= 1 << v
        adj[v] |= 1 << u

    def build(u, children):
        for node in children:
            v = len(adj)
            adj.append(0)
            edge(u, v)
            build(v, node)

    for i, root in enumerate(ring):
        edge(i, (i + 1) % c)
        build(i, root)
    return adj


def connected(mask, adj):
    seen = frontier = mask & -mask
    while frontier:
        u = frontier & -frontier
        frontier ^= u
        fresh = adj[u.bit_length() - 1] & mask & ~seen
        seen |= fresh
        frontier |= fresh
    return seen == mask


def forces(blue, adj):
    all_vertices = (1 << len(adj)) - 1
    while blue != all_vertices:
        # Perform one legal force at a time. Coloring a vertex cannot
        # disable a legal force except by coloring its target first.
        for u, neighbors in enumerate(adj):
            if blue & (1 << u):
                white = neighbors & ~blue
                if white.bit_count() == 1:
                    blue |= white
                    break
        else:
            return False
    return True


def coefficients(adj):
    z = [0] * (len(adj) + 1)
    for mask in range(1, 1 << len(adj)):
        if connected(mask, adj) and forces(mask, adj):
            z[mask.bit_count()] += 1
    return tuple(z)


def one_leaf(n, c):
    """Equation (2), evaluated without polynomial libraries."""
    z = [0] * (n + 1)
    for j in range(2, c + 1):
        z[j] += c - j
        for path_prefix in range(n - c + 1):
            z[j + path_prefix] += j if j < c else 1
    return tuple(z)


def dominates(a, b):
    return all(i >= j for i, j in zip(a, b))


def verify_order(n):
    classes = {}
    graphs = 0
    for ring in unicyclic(n):
        adj = adjacency(ring)
        require(len(adj) == n, ring)
        require(sum(v.bit_count() for v in adj) == 2 * n, ring)
        require(connected((1 << n) - 1, adj), ring)
        p = sum(mask.bit_count() == 1 for mask in adj)
        if not p:
            continue
        graphs += 1
        c = len(ring)
        q = sum(bool(t) for t in ring)
        z = coefficients(adj)
        require(z[n - 1] == p + c - q, (ring, z))
        if p == 1:
            require(z == one_leaf(n, c), (ring, z))
        classes.setdefault(p, []).append((c, z))

    require(set(classes) == set(range(1, n - 2)), (n, classes.keys()))
    for p, entries in classes.items():
        bounds = list(zip(*(z for c, z in entries)))
        lower = tuple(map(min, bounds))
        upper = tuple(map(max, bounds))
        least = [c for c, z in entries if z == lower]
        greatest = [c for c, z in entries if z == upper]
        require(least == ([3] if p == 1 else []), (n, p, least))
        expected = [n - 1] if p == 1 and n <= 6 else []
        require(greatest == expected, (n, p, greatest))
        if p == 1:
            maximal = [c for c, z in entries
                       if not any(w != z and dominates(w, z) for _, w in entries)]
            start = min(n - 1, n // 2 + 2)
            require(maximal == list(range(start, n)), (n, maximal))

    return graphs, len(classes)


def main():
    parser = ArgumentParser(description=__doc__)
    parser.add_argument("--through", type=int, default=10,
                        help="maximum graph order, default 10. Work grows exponentially.")
    limit = parser.parse_args().through
    if limit < 4:
        parser.error("--through must be at least 4")
    graphs = families = subsets = 0
    print("order  graphs  leaf-count families  nonempty subsets")
    for n in range(4, limit + 1):
        g, f = verify_order(n)
        s = g * ((1 << n) - 1)
        print(f"{n:5}  {g:6}  {f:19}  {s:16}")
        graphs += g
        families += f
        subsets += s
    print(f"PASS: {graphs} unlabelled graphs with leaves, {families} families, "
          f"{subsets} nonempty subsets.")
    print("All extrema and all maximal one-leaf cases agree with the theorem.")


if __name__ == "__main__":
    main()
