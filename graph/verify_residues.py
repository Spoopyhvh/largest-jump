"""Finite certificate for residue-stability.md. Python 3.10+, standard library.

No orders n or leg lengths m are sampled. Iterates all reduced profiles after
the pairwise transfers in the proof. Exact integer arithmetic throughout.
"""
from collections import Counter, defaultdict
from itertools import combinations
from math import comb


def profiles(p, k):
    """Sizes decreasing, short counts increasing within equal sizes."""
    def fill(parts, left, slots):
        if slots == 0:
            if left == 0:
                yield parts
            return
        min_size = (left + slots - 1) // slots
        max_size = min(parts[-1][0] if parts else p, left - slots + 1)
        for size in range(min_size, max_size + 1):
            lo, hi = 0, size
            for old, a in parts:
                if old == size:
                    lo = max(lo, a)
                    hi = min(hi, a + 1)
                elif old == size + 1:
                    # The exception is that both groups are entirely short.
                    lo = max(lo, min(a, size))
                else:
                    lo = max(lo, a + 1)
            for short in range(lo, hi + 1):
                yield from fill(parts + ((size, short),), left - size, slots - 1)
    yield from fill((), p, k)


def signature(profile):
    # Product of 1 + N*V + a*D. Index (i,j) means V^(i-j)*D^j.
    coeff = {(0, 0): 1}
    for size, short in profile:
        nxt = defaultdict(int, coeff)
        for (i, j), val in coeff.items():
            nxt[i + 1, j] += val * size
            nxt[i + 1, j + 1] += val * short
        coeff = nxt
    return coeff


def test_pair(a, b):
    """Check the sign criterion from both ends of the coefficient array."""
    terms = [(i, j, a[i, j] - b[i, j]) for i, j in a if a[i, j] != b[i, j]]
    forced = set()
    tied = set()
    for side in (0, 1):
        # At a start only its least cost matters. It is unique for this start.
        by_start = {}
        for i, j, value in terms:
            s = (i, j)[side]
            cost = i + j
            if s not in by_start or cost < by_start[s][0]:
                by_start[s] = (cost, value > 0)
        record = float("inf")
        for s in sorted(by_start):
            cost, sign = by_start[s]
            if cost < record:
                forced.add(sign)
                record = cost
            elif cost == record:
                tied.add(sign)
    # Opposite strict records imply incomparability. Otherwise all tied
    # records must have the forced sign. Empty support means equality.
    return len(forced) == 2 or tied <= forced


def check(limit=33):
    counts = Counter()
    for p in range(6, limit + 1):
        for k in range(1, (p + 1) // 3 + 1):
            groups = defaultdict(list)
            by_short = Counter()
            for row in profiles(p, k):
                s = sum(a for n, a in row)
                if not s:  # At least one leg has length m.
                    continue
                by_short[s] += 1
                # Equal coefficients through cost 3 are equivalent to
                # equality of these three moments at fixed p, k and S.
                key = (s, sum(n*n for n, a in row),
                       sum(n**3 for n, a in row), sum(n*a for n, a in row))
                groups[key].append(row)
            counts["profiles"] += sum(by_short.values())
            counts["pairs"] += sum(comb(n, 2) for n in by_short.values())
            for rows in groups.values():
                if len(rows) < 2:
                    continue
                data = [(row, signature(row)) for row in rows]
                for (x, a), (y, b) in combinations(data, 2):
                    counts["higher"] += 1
                    if not test_pair(a, b):
                        raise AssertionError(("unresolved tie", p, k, x, y))
    return counts


if __name__ == "__main__":
    totals = check()
    print("PASS: p=6..33, all reduced profiles and all residue classes")
    print("Profiles:", totals["profiles"])
    print("Same-k, same-S pairs:", totals["pairs"])
    print("Pairs needing the higher-cost sign test:", totals["higher"])
    print("Unresolved ties: 0")
