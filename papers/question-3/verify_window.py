"""Exact checks for revealing a bridge and numerical checks of (W2).
Run with python -I -B verify_window.py. No packages or file input required.
"""
from collections import Counter
from functools import cache
from itertools import combinations
from math import comb, exp, factorial, fsum, pi, prod, sqrt


@cache
def transitions(x):
    result = []
    d = len(x)
    for a in range(d):
        if a and x[a - 1] == x[a] + 1:
            continue
        mid = list(x)
        mid[a] += 1
        half = mid[0] - mid[-1]
        for b in range(d):
            if b < d - 1 and mid[b] == mid[b + 1] + 1:
                continue
            y = mid.copy()
            y[b] -= 1
            result.append((tuple(y), max(half, y[0] - y[-1])))
    return result


def evolve(layer, L=None):
    nxt = Counter()
    for x, c in layer.items():
        for y, spread in transitions(x):
            if L is None or spread < L:
                nxt[y] += c
    return nxt


def final_layer(start, length, L=None):
    layer = Counter({start: 1})
    for _ in range(length):
        layer = evolve(layer, L)
    return layer


def reveal(start, L, times, separation):
    # Expose to the first qualifying inspection, using the last if none qualifies.
    # Record whether a spread exit has already happened, including at half-steps.
    stop = Counter()
    layer = Counter({(start, True): 1})
    for i in range(1, times[-1] + 1):
        nxt = Counter()
        for (x, alive), count in layer.items():
            for y, spread in transitions(x):
                ok = alive and spread < L
                if i == times[-1] or (i in times and
                        min(u-v for u, v in zip(y,y[1:])) > separation):
                    stop[i, y, ok] += count
                else:
                    nxt[y, ok] += count
        layer = nxt
    return stop


def check_exposures():
    tested = 0
    for d in (2, 3, 4):
        x = tuple(range(d-1,-1,-1))
        y = (d, *x[1:-1], -1)
        for L in (d+2, d+4, d+6):
            for n in (7, 9):
                for end in (x, y):
                    left = reveal(x, L, (1, 3), 1)
                    right = reveal(end, L, (1, 2, 3), 1)
                    total = survive = 0
                    @cache
                    def completions(start, length, width):
                        return final_layer(start, length, width)
                    for (s, h, ok1), a in left.items():
                        for (u, k, ok2), b in right.items():
                            q = n - s - u
                            total += a*b*completions(h, q, None)[k]
                            if ok1 and ok2:
                                survive += a*b*completions(h, q, L)[k]
                    assert total == final_layer(x, n)[end] > 0
                    assert survive == final_layer(x, n, L)[end] > 0
                    assert total > survive
                    tested += 1
                    completions.cache_clear()
    print(f"PASS  {tested} exact two-ended bridge decompositions, including exits.")


def partitions(n, d, limit):
    if d == 1:
        if n <= limit:
            yield (n,)
        return
    for a in range((n+d-1)//d, min(limit, n)+1):
        for rest in partitions(n-a, d-1, a):
            yield (a,) + rest


def tableau_count(n, d):
    # Standard tableaux by the dimension formula for a fixed shape.
    fac = [factorial(j) for j in range(n+d)]
    count = 0
    for shape in partitions(n,d,n):
        b = tuple(v+d-1-i for i,v in enumerate(shape))
        top = fac[n] * prod(u-v for u,v in combinations(b,2))
        bot = prod(fac[i] for i in b)
        assert top % bot == 0
        count += (top//bot)**2
    return count


def series(n, d, L, cutoff):
    # Positive integer differences encoded by sorting and subtracting the minimum.
    v = n / (d*L)**2
    p = d*d-1
    C = ((2*pi)**((d-1)*(2*d+1)/2) * (2*d)**(p/2)
         / (sqrt(d)*prod(factorial(j) for j in range(d))))
    def terms():
        for k in combinations(range(1,cutoff+1),d-1):
            z = (0,)+k
            norm = sum(x*x for x in z) - sum(z)**2/d
            det = prod(v-u for u,v in combinations(z,2))
            yield det**2 * exp(-4*pi*pi*d*v*norm)
    return C*v**(p/2)*fsum(terms())


def check_series():
    for d, width in [(2, 5), (3, 8), (4, 10)]:
        start = tuple(range(d-1,-1,-1))
        errors = []
        for b in (1,2,3):
            n, L = 16*b*b, width*b
            denominator = tableau_count(n,d)
            if d == 2:
                assert denominator == comb(2*n,n)//(n+1)
            observed = final_layer(start,n,L)[start] / denominator
            predicted = series(n,d,L,20)
            assert abs(predicted-series(n,d,L,28)) < 1e-13
            assert 0 < observed < 1 and 0 < predicted < 1
            errors.append(abs(observed - predicted))
        assert errors[-1] < errors[1] < errors[0]
        print(f"PASS  d={d} bridge vs. theta series, n=16,64,144, absolute errors:",
              *(f"{e:.5g}" for e in errors))
        transitions.cache_clear()


if __name__ == '__main__':
    if not __debug__:
        raise RuntimeError('Run with assertions enabled.')
    check_exposures()
    check_series()

