"""Exact, standard-library checks for the weighted-power coefficient counts.

Run with Python 3. No network, floating point, or external packages are used.
"""
from collections import Counter


def multiply(coeffs, step, q):
    """Direct convolution with 1 + x**step + ... + x**((q-1)*step)."""
    out = [0] * (len(coeffs) + (q - 1) * step)
    for i, c in enumerate(coeffs):
        if c:
            for j in range(i, i + q * step, step):
                out[j] += c
    return out


def sparse_points(weights, q):
    points = [0]
    for h in weights:
        points = [x + j * h for j in range(q) for x in points]
    return points


def local_count(points, k, delta):
    """Count prefixes, suffixes and windows spanning one internal gap."""
    count = 2 * max(0, points[k] - max(points[k - 1], delta))
    for i in range(1, k):
        lo = max(points[i - 1], delta - points[k - i])
        hi = min(points[i] - 1, delta - 1 - points[k - i - 1])
        count += max(0, hi - lo + 1)
    return count


def gap_count(weights, q, width, k):
    """Use the local formula only when a complete block fits in a window."""
    L = 1
    while q**L <= k:
        L += 1
    if L > len(weights):
        return None
    points = sparse_points(weights[:L], q)
    if width <= points[-1]:
        return None
    result = 2 * (points[k] - points[k - 1])
    has_transition = False
    span = points[-1]
    for j in range(L, len(weights)):
        gap = weights[j] - span
        assert gap > 0
        delta = width - gap
        result += ((q - 1) * q ** (len(weights) - j - 1)
                   * local_count(points, k, delta))
        has_transition |= 0 < delta < 2 * points[k]
        span += (q - 1) * weights[j]
    return result, has_transition


def check_products():
    checked, transitions = 0, 0
    for q in (2, 3, 4):
        for p in (lambda j: 1, lambda j: 3, lambda j: j + 1,
                  lambda j: 1 + (q - 1) * j, lambda j: (j + 1)**2,
                  lambda j: 1 + j * (j + 1) // 2, lambda j: 1 + j**3):
            coeffs, weights = [1], []
            for j in range(10):
                if (q - 1) * q**j * (1 + p(j)) + len(coeffs) > 220_000:
                    break
                for sparse, step in enumerate((q**j, q**j * p(j))):
                    coeffs = multiply(coeffs, step, q)
                    if sparse:
                        weights.append(step)
                    width = q ** (j + 1)
                    hist = Counter(coeffs)
                    assert sum(coeffs) == width * (q ** len(weights))
                    for k in range(1, min(q**len(weights), 15)):
                        result = gap_count(weights, q, width, k)
                        if result is not None:
                            expected, transition = result
                            assert hist[k] == expected, (weights, q, width, k, hist[k], expected)
                            checked += 1
                            transitions += transition
    assert checked > 1000 and transitions > 20
    return checked, transitions


def sweep(weights, width):
    """Independent event sweep over interval starts and ends for the binary case."""
    pts = sparse_points(weights, 2)
    events = [(x, 1) for x in pts] + [(x + width, -1) for x in pts]
    out, count, prev = Counter(), 0, 0
    for pos, change in sorted(events):
        if pos > prev and count > 0:
            out[count] += pos - prev
        count += change
        prev = pos
    assert count == 0 and sum(k * n for k, n in out.items()) == width * len(pts)
    return out


def binary_gap(j):
    return (2 * j - 1) * 2 ** (j + 1) + 3


def plateau(n):
    assert n >= 4
    r = 2
    while 2 ** (r - 1) + r + 2 <= n:
        r += 1
    return r


def check_quadratic():
    count = 0
    values = []
    for N in range(1, 17):
        weights = [(j + 1)**2 * 2**j for j in range(N)]
        assert weights[-1] - sum(weights[:-1]) == binary_gap(N - 1)
        for eps in (0, 1):
            W = 2 ** (N + eps)
            hist = sweep(weights, W)
            if eps == 0:
                values.append(hist[1])
            if N + eps < 4:
                continue
            for k in range(1, min(2**N, 33)):
                v = (k & -k).bit_length() - 1
                L = k.bit_length()
                uk = sum(x for j, x in enumerate(weights) if (k >> j) & 1)
                while 2 ** (L + 1) - 3 < 2 * uk:
                    L += 1
                if L > N or W <= max(sum(weights[:L]), binary_gap(L-1)):
                    continue
                expected = 2 * binary_gap(v) * 2 ** (plateau(N + eps) - eps)
                assert hist[k] == expected, (N, eps, k, hist[k], expected)
                count += 1
    assert count > 70
    return count, values


def check_ratios():
    """The second quadratic family has a distinct ratio at each exact crossing."""
    examples = []
    for N in (6, 7, 10, 11, 12):
        weights = [(1 + (j*j + 5*j) // 2) * 2**j for j in range(N)]
        hist = sweep(weights, 2**N)
        if N in (6, 11):  # N = 2**r + r for r = 2 or 3.
            assert 2 * hist[2] == 29 * hist[1]
        else:
            assert hist[2] == 7 * hist[1]
        examples.append((N, hist[1], hist[2]))
    return examples


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Please run without -O so assertion checks are active.")
    matched, transitions = check_products()
    print(f"Direct expansion versus local formula: {matched} counts match.")
    print(f"Of these, {transitions} include a gap in the transition range.")
    total, prefix = check_quadratic()
    print(f"Event sweep versus quadratic closed form: {total} counts match.")
    print("Binary quadratic example, number of unit coefficients at n = 2,4,...,32:")
    print(*prefix, sep=", ")
    print("Second quadratic example (N, unit count, double count):", check_ratios())
