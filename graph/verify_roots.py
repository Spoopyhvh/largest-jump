"""Check root-unimodality.md by exact enumeration. Python 3.10+ standard library."""
from argparse import ArgumentParser
from collections import Counter
from functools import cache
from itertools import product
from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parent))
from verify import adjacency, coefficients, require, unicyclic


@cache
def path_length(node):
    """Count vertices when the rooted tree is a path starting at its root."""
    if not node:
        return 1
    if len(node) == 1 and (size := path_length(node[0])):
        return size + 1
    return 0


def arms(node):
    return tuple(size for child in node if (size := path_length(child)))


def classify(ring):
    """Return theorem case, removable root, and a valid orientation."""
    movable = [i for i, node in enumerate(ring) if node and path_length(node)]
    fixed = [i for i, node in enumerate(ring) if node and not path_length(node)]
    if not movable:
        return 1, None, 1
    if len(movable) > 1:
        return 0, None, 1
    w, = movable
    if len(fixed) < 2:
        return 2, w, 1
    for step in (1, -1):
        c = len(ring)
        left = min(((w - i) * step) % c for i in fixed)
        right = min(((i - w) * step) % c for i in fixed)
        lengths = arms(ring[(w - step * left) % c])
        if left == 1 or len(lengths) <= 1 or max(lengths) <= right:
            return 3, w, step
    return 0, w, 1


def add(a, b):
    out = [0] * max(len(a), len(b))
    for poly in (a, b):
        for i, x in enumerate(poly):
            out[i] += x
    return out


def multiply(a, b):
    out = [0] * (len(a) + len(b) - 1)
    for i, x in enumerate(a):
        for j, y in enumerate(b):
            out[i + j] += x * y
    return out


@cache
def factors(node):
    """Count path suffix choices directly, suppressing deeper branching factors."""
    lengths = arms(node)
    counts = [Counter(), Counter()]
    for suffixes in product(*(range(a + 1) for a in lengths)):
        blocked = sum(j == a for j, a in zip(suffixes, lengths))
        if blocked <= 1:
            counts[blocked][sum(suffixes)] += 1
    states = tuple((blocked, [freq[i] for i in range(max(freq) + 1)])
                   for blocked, freq in enumerate(counts) if freq)
    off = [1]
    for child in node:
        if not path_length(child):
            child_states, deeper = factors(child)
            total = [0]
            for _, poly in child_states:
                total = add(total, poly)
            off = multiply(off, multiply(total, deeper))
    return states, off


def formula_length(ring, blocked, start, w, step):
    """Maximum allowed gap from Section 4, including the cap for few fixed roots."""
    c = len(ring)
    at = lambda offset: (start + step * offset) % c
    d = next((d for d in range(c) if ring[at(d)]), c)
    if d > c - 2:
        return c - 2
    if not d and start != w:
        return 0
    left = blocked[at(-1)]
    if at(d) != w:
        return d - int(left and blocked[at(d)])
    if not blocked[w]:
        return d
    if d and left:
        return d - 1
    vdist = next((j for j in range(d + 1, c) if ring[at(j)]), c)
    if vdist > c - 2:
        return c - 2
    right = blocked[at(vdist)]
    if vdist == d + 1:
        return vdist - int(left and right)
    return vdist - int(right)


def gap_lengths(ring, blocked, start, w, step):
    """Independent cycle test. Blocked positions may not be separated."""
    c = len(ring)
    choices = [0]
    for gap in range(1, c - 1):
        arc = [(start + step * j) % c for j in range(-1, gap + 1)]
        if any(ring[x] and not (x == w and blocked[x]) for x in arc[1:-1]):
            continue
        stops = [i for i, x in enumerate(arc) if blocked[x]]
        if not stops or max(stops) - min(stops) <= 1:
            choices.append(gap)
    return choices


def check_formula(ring, w, step, actual):
    c = len(ring)
    off = [1]
    options = []
    for tree in ring:
        states, deeper = factors(tree)
        options.append(states)
        off = multiply(off, deeper)
    F, Z = [0], [0]
    P = [[0] for _ in ring]
    for choices in product(*options):
        blocked = [bool(flag) for flag, _ in choices]
        weight = [1]
        for _, poly in choices:
            weight = multiply(weight, poly)
        F = add(F, weight)
        Z = add(Z, weight)
        for x in range(c):
            length = formula_length(ring, blocked, x, w, step)
            require(gap_lengths(ring, blocked, x, w, step) == list(range(length + 1)),
                    (ring, blocked, x, length))
            if x != w or blocked[w]:
                # At w, its unblocked contribution cancels against F/t.
                P[x] = add(P[x], [0] * length + weight)
            if length:
                Z = add(Z, multiply([0] + [1] * length, weight))
    for x, poly in enumerate(P):
        values = add(poly, [0] * len(F))
        for k in range(len(F) - 1):
            require(values[k] * F[k+1] <= values[k+1] * F[k], (ring, x, F, values))
    padded = Z + [0, 0]
    diffs = [b - a for a, b in zip(padded, padded[1:])]
    for k in range(len(F) - 1):
        require(diffs[k] * F[k+1] >= diffs[k+1] * F[k], (ring, Z, F))
    require(all(d <= 0 for d in diffs[len(F):]), (ring, diffs))
    result = multiply(Z, off)
    result += [0] * (len(actual) - len(result))
    require(tuple(reversed(result)) == actual, (ring, result, actual))


def main():
    parser = ArgumentParser(description=__doc__)
    parser.add_argument("--through", type=int, default=11)
    limit = parser.parse_args().through
    if limit < 3:
        parser.error("--through must be at least 3")
    counts = Counter()
    subsets = covered_sets = 0
    for n in range(3, limit + 1):
        for ring in unicyclic(n):
            case, w, step = classify(ring)
            counts[case] += 1
            z = coefficients(adjacency(ring))
            subsets += (1 << n) - 1
            peak = z.index(max(z))
            require(all(a <= b for a, b in zip(z[:peak], z[1:peak+1])) and
                    all(a >= b for a, b in zip(z[peak:], z[peak+1:])), (ring, z))
            if case:
                covered_sets += (1 << n) - 1
                check_formula(ring, w, step, z)
    print(f"Orders 3 to {limit}. All {sum(counts.values()):,} graphs passed "
          f"unimodality by direct coloring of {subsets:,} nonempty subsets.")
    print(f"Theorem cases: {counts[1]:,}, {counts[2]:,}, {counts[3]:,}. "
          f"Outside scope: {counts[0]:,}.")
    print(f"Gap lengths, coefficient ratios, and polynomials verified for "
          f"{sum(counts.values())-counts[0]:,} graphs ({covered_sets:,} subsets).")


if __name__ == "__main__":
    main()

