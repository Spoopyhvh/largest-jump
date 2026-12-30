"""Verify the two-leaf note by enumerating blue sets. Python 3.10+, no packages."""

from argparse import ArgumentParser


def graph(c, p, q, *, stem=0, a=None):
    """An adjacency bit mask per vertex. None selects the one-fork case."""
    edges = [0] * c

    def join(i, j):
        edges[i] |= 1 << j
        edges[j] |= 1 << i

    def path(i, length):
        for _ in range(length):
            edges.append(0)
            join(i, len(edges) - 1)
            i = len(edges) - 1
        return i

    for i in range(c):
        join(i, (i + 1) % c)
    if a is None:
        x = y = path(0, stem)
    else:
        x, y = 0, a + 1
    path(x, p)
    path(y, q)
    assert sum(m.bit_count() == 1 for m in edges) == 2
    return edges


def connected(edges, blue):
    todo = blue & -blue
    seen = todo
    while todo:
        bit = todo & -todo
        todo ^= bit
        new = edges[bit.bit_length() - 1] & blue & ~seen
        todo |= new
        seen |= new
    return seen == blue


def forces(edges, blue):
    target = (1 << len(edges)) - 1
    while blue != target:
        check = blue
        while check:
            bit = check & -check
            check ^= bit
            white = edges[bit.bit_length() - 1] & ~blue
            if white.bit_count() == 1:
                blue |= white
                break
        else:
            return False
    return True


def brute_counts(edges):
    n = len(edges)
    z = [0] * (n + 1)
    for mask in range(1, 1 << n):
        if connected(edges, mask) and forces(edges, mask):
            z[n - mask.bit_count()] += 1
    return z


def gap_counts(edges, c):
    """Evaluate D only on the cycle arcs with both pendant paths empty."""
    d = [1] + [0] * (c - 2)
    for j in range(1, c - 1):
        for first in range(c):
            arc = sum(1 << ((first + i) % c) for i in range(c - j))
            d[j] += forces(edges, arc)
    assert all(d[i] >= d[i + 1] for i in range(1, len(d) - 1))
    return d


def formula(edges, c, p, q, a):
    z = [0] * (len(edges) + 1)
    C = [1] + list(range(c - 1, 1, -1))
    if a is not None:
        b = c - 2 - a
        A = [1] + [max(a + 1 - j, 0) + max(b + 1 - j, 0)
                   for j in range(1, c - 1)]
        D = gap_counts(edges, c)
    for i in range(p + 1):
        for j in range(q + 1):
            if a is None:
                if i == p and j == q:
                    continue
                gap = C
            elif i < p and j < q:
                gap = A
            elif i == p and j == q:
                gap = D
            else:
                gap = C
            for k, ways in enumerate(gap):
                z[i + j + k] += ways
    return z


def check(c, p, q, stem=0, a=None):
    edges = graph(c, p, q, stem=stem, a=a)
    z = brute_counts(edges)
    expected = formula(edges, c, p, q, a)
    assert z == expected, (c, p, q, stem, a, z, expected)
    decreasing = False
    for prev, curr in zip(z, z[1:]):
        if curr < prev:
            decreasing = True
        assert not decreasing or curr <= prev, (c, p, q, stem, a, z)
    return (1 << len(edges)) - 1


def main():
    parser = ArgumentParser(description=__doc__)
    parser.add_argument("--through", type=int, default=11)
    args = parser.parse_args()
    if args.through < 5:
        parser.error("the first two-leaf example has order 5")
    forks = pairs = subsets = 0
    for n in range(5, args.through + 1):
        for c in range(3, n - 1):
            for stem in range(n - c - 1):
                total = n - c - stem
                for p in range(1, total // 2 + 1):
                    q = total - p
                    subsets += check(c, p, q, stem)
                    forks += 1
                    if stem == 0:
                        # Reflection lets us choose the shorter intervening run.
                        for a in range((c - 2) // 2 + 1):
                            subsets += check(c, p, q, a=a)
                            pairs += 1
    print(f"Orders 5 through {args.through}: {forks} forks, {pairs} distinct-root graphs.")
    print(f"All {forks+pairs} formulas and unimodality checks passed.")
    print(f"Tested {subsets:,} nonempty blue sets directly.")


if __name__ == "__main__":
    main()
