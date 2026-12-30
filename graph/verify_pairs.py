"""Exact finite checks for paired-arms.md. Python 3.10+, standard library only."""

from functools import cache
from itertools import combinations_with_replacement, permutations, product, zip_longest
from math import prod


# Coefficients start at degree zero. Preserve zeros when reversing a polynomial.
def add(*polys):
    return tuple(map(sum, zip_longest(*polys, fillvalue=0)))


def scale(c, poly):
    return tuple(c * x for x in poly)


def mul(a, b):
    out = [0] * (len(a) + len(b) - 1)
    for i, x in enumerate(a):
        for j, y in enumerate(b):
            out[i + j] += x * y
    return tuple(out)


def diff(poly):
    return mul((1, -1), poly)


def order(a, b):
    """All likelihood-ratio cross inequalities, including different supports."""
    assert min(a) >= 0 and min(b) >= 0
    entries = list(zip_longest(a, b, fillvalue=0))
    return all(x * v >= y * u for j, (u, v) in enumerate(entries)
               for x, y in entries[:j])


def decreasing(num, den):
    """Signed numerator, strictly positive denominator on its whole support."""
    assert len(num) == len(den) and min(den) > 0
    return all(num[i] * den[i + 1] >= num[i + 1] * den[i]
               for i in range(len(den) - 1))


@cache
def A(arms):
    if not arms:
        return (1,)
    return mul(A(arms[:-1]), (1,) * arms[-1])


@cache
def terms(arms):
    """Build B and K directly by deleting occurrences, including repeated arms."""
    deleted = [A(arms[:i] + arms[i + 1:]) for i in range(len(arms))]
    b = add(*((0,) * a + p for a, p in zip(arms, deleted)))
    k = add(*deleted)
    return b, k, add(A(arms), b)


def check_single(arms):
    a, m = A(arms), len(arms)
    b, k, f = terms(arms)
    da = diff(a)
    assert sum(a) == prod(arms)
    assert add(k, scale(-1, b)) == scale(m, da), arms
    assert f[::-1] == add((0,) + a, k) == add(f, scale(m - 1, da)), arms
    assert da[::-1] == scale(-1, da), arms
    assert order(a, b), arms
    assert decreasing(da, f) and decreasing(da, f[::-1]), arms
    assert all(y * y >= x * z for x, y, z in zip(f, f[1:], f[2:])), arms


def check_removals(arms):
    """Check (1) for each ordered choice of two different occurrences."""
    _, _, c = terms(arms)
    s, rest = arms[-1], arms[:-1]
    _, k0, _ = terms(rest)
    v = add(A(rest), k0)
    w = add((0,) + A(rest), k0)
    assert diff(c[::-1]) == add(v, (0,) * s + scale(-1, w)), arms
    p = tuple(max(0, x) for x in diff(c[::-1]))
    assert order(p, v) and order(v, w) and order(v, A(rest)), arms
    for i, j in permutations(range(len(arms)), 2):
        rest = tuple(a for k, a in enumerate(arms) if k != i and k != j)
        assert order(p, (0,) * arms[i] + A(rest)), (arms, i, j)
    return len(arms) * (len(arms) - 1)


def check_pair(left, right):
    m, n = len(left), len(right)
    bi, ki, fi = terms(left)
    bj, kj, fj = terms(right)
    arms = tuple(sorted(left + right))
    u = A(arms)
    _, _, c = terms(arms)
    f = mul(fi, fj)
    bb = mul(bi, bj)
    r = add(bb, (0,) + c)
    case = left, right
    assert f == add(c, bb) == add(r, diff(c)), case
    assert decreasing(diff(c), f) and order(f, r), case
    assert order(c, f) and order(f, bb), case
    rev = c[::-1]
    assert diff(c)[::-1] == scale(-1, diff(rev)), case
    assert f[::-1] == mul(fi[::-1], fj[::-1]), case
    # Equation (2) after clearing the denominator m+n.
    lhs = add(scale(m + n, f[::-1]), scale(-m * n, diff(rev)))
    middle = add(scale(m + n, rev), scale(-m * n, diff(u)))
    rhs = add((0,) + middle, scale(n, mul(bi, kj)), scale(m, mul(ki, bj)))
    assert lhs == rhs and min(middle) >= 0, case
    positive = tuple(max(0, x) for x in diff(rev))
    assert order(positive, f[::-1]), case


def main():
    if not __debug__:
        raise SystemExit("Run without -O so that assertions are enabled.")
    groups = [a for size in range(1, 4)
              for a in combinations_with_replacement(range(1, 6), size)]
    combined = {tuple(sorted(i + j)) for i, j in product(groups, repeat=2)}
    singles = set(groups) | combined
    for arms in sorted(singles):
        check_single(arms)
    removals = sum(check_removals(a) for a in sorted(combined))
    for left, right in product(groups, repeat=2):
        check_pair(left, right)
    print("Arm lengths 1 through 5, with 1 to 3 arms in each group.")
    print(f"Passed {len(singles):,} single lists and {removals:,} ordered removals in (1).")
    print(f"Passed {len(groups)**2:,} ordered pairs for signed ratios, reversals and (2).")


if __name__ == "__main__":
    main()
