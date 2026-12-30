"""Independent exact checks for the marked-pile proof. Requires only Python 3.9+."""

from collections import defaultdict
from math import comb


N = 40
MAX_DEGREE = N + 1  # One extra H is appended in the proof.
DIRECT = 10


def involutions(n):
    """Generate all involutions by fixing or pairing the smallest unused index."""
    p = [-1] * n

    def visit():
        try:
            i = p.index(-1)
        except ValueError:
            yield tuple(p)
            return
        for j in range(i, n):
            if p[j] == -1:
                p[i], p[j] = j, i
                yield from visit()
                p[i] = p[j] = -1

    yield from visit()


def avoids_both(p):
    # A forbidden subsequence has its maximum first and its minimum last.
    for i in range(len(p)):
        for j in range(i + 3, len(p)):
            if sum(p[j] < v < p[i] for v in p[i + 1:j]) >= 2:
                return False
    return True


def involution_counts(n, z):
    hist = [0] * (n + 1)
    for p in involutions(n):
        if avoids_both(p):
            fixed = sum(i == j for i, j in enumerate(p))
            hist[sum(a > b for a, b in zip(p, p[1:]))] += z**fixed
    return hist


def path_counts(z):
    # Independent dynamic program over the original U,D,H paths.
    states = {(0, 0, "", 0): 1}
    hist = []
    for n in range(N + 1):
        row = [0] * (n + 1)
        nxt = defaultdict(int)
        for (height, debt, last, d), multiplicity in states.items():
            if height == 0:
                row[d] += multiplicity
            if height + 1 <= N - n - 1:
                nxt[height + 1, debt, "U", d] += multiplicity
            if height > 0:
                nxt[height - 1, max(0, debt - 1), "D",
                    d + (last in ("U", "H"))] += multiplicity
            if debt == 0:
                nxt[height, height, "H", d + (last == "U")] += z * multiplicity
        states = nxt
        hist.append(row)
    return hist


class Series:
    """Polynomials over Z modulo x^(MAX_DEGREE+1)."""

    def __init__(self, coeffs):
        self.a = list(coeffs)[:MAX_DEGREE + 1]
        self.a += [0] * (MAX_DEGREE + 1 - len(self.a))

    def __add__(self, other):
        if isinstance(other, int):
            return Series([self.a[0] + other] + self.a[1:])
        return Series(a + b for a, b in zip(self.a, other.a))

    __radd__ = __add__

    def __sub__(self, other):
        return self + (-1) * other

    def __rsub__(self, other):
        return (-1) * self + other

    def __mul__(self, other):
        if isinstance(other, int):
            return Series(a * other for a in self.a)
        out = [0] * (MAX_DEGREE + 1)
        for i, a in enumerate(self.a):
            if a:
                for j, b in enumerate(other.a[:MAX_DEGREE + 1 - i]):
                    if b:
                        out[i+j] += a * b
        return Series(out)

    __rmul__ = __mul__

    def inverse(self):
        if self.a[0] != 1:
            raise ArithmeticError("Expected unit constant coefficient")
        out = [1]
        for i in range(1, MAX_DEGREE + 1):
            out.append(-sum(a * out[i-j] for j, a in enumerate(self.a[1:i+1], 1)))
        return Series(out)


def compare_fractions(y, z):
    x = Series([0, 1])
    # Dyck paths with k peaks are counted by the Narayana numbers.
    D = [1] + [0] * MAX_DEGREE
    for n in range(1, MAX_DEGREE // 2 + 1):
        D[2*n] = sum(comb(n, k) * comb(n, k-1) // n * y**k for k in range(1, n+1))
    s = x * Series(D)
    c = x * (Series(D) - 1 + y)
    s2 = s * s
    R = (1 - s2).inverse()
    P = s2 * R
    q = y * x * x * (1 - s*x).inverse() * (1 - s*x).inverse()
    powers = [Series([1])]
    while any(powers[-1].a):
        powers.append(powers[-1] * q)

    # First-return series for the positive walk on *,0,1,2,...
    # Compute the generating series for first hitting h-1 starting at h.
    descent = Series([0])
    for m in range(len(powers) - 2, 0, -1):
        weight = z * y * s * R * R * powers[m]
        descent = weight * s * (1 - weight * (1 + s2 + s * descent)).inverse()
    A = z * c * P + z * c * s * R * descent
    marked = (1 - z * s - z * c * A * (1 - A).inverse()).inverse()
    if z != 1:
        if any(a % z for a in marked.a[1:]):
            raise AssertionError("Missing final H")
        return [a // z for a in marked.a[1:]]

    # BCS Theorem 8.18. Recompute q via their alternative expression.
    b = (1-y) * x
    sigma = 1 - b * s
    q_paper = y * s2 * sigma.inverse() * sigma.inverse()
    if q_paper.a != q.a:
        raise AssertionError(("q", y))
    phi_inverse = Series([1])
    for m in range(len(powers) - 2, 0, -1):
        A_m = (1-s2) * (1-s2) - y * s * (1+s2) * powers[m]
        numerator = y*y * s2 * s2 * q_paper * powers[m] * powers[m]
        phi_inverse = (A_m - numerator * phi_inverse).inverse()
    xi = y * s * (1-s2) * (sigma * (1-s2) - y*s
                            - y*y * s2 * s2 * q_paper * phi_inverse).inverse()
    bcs = (1 + xi) * (1 - b * (1 + xi)).inverse()
    if marked.a != bcs.a:
        raise AssertionError(("continued fraction", y))
    return marked.a[1:]


def verify_weight(z):
    hist = path_counts(z)
    for n in range(DIRECT + 1):
        if hist[n] != involution_counts(n, z):
            raise AssertionError(("involutions", n, z))
    # Each y in the series computations is paired with at least one x,
    # so at fixed z the y-degree before removing the extra H is at most n+1.
    for y in range(MAX_DEGREE + 1):
        observed = compare_fractions(y, z)
        for n, row in enumerate(hist):
            expected = sum(count * y**d for d, count in enumerate(row))
            if observed[n] != expected:
                raise AssertionError((n, y, z, observed[n], expected))
    return hist


def main():
    hist = verify_weight(1)
    # A coefficient at fixed n,y for each number of fixed points is bounded
    # by 3^n * max(1,y)^n on the original path side. This second evaluation
    # packs those counts in one integer, in addition to testing the z=1 sum.
    verify_weight((3 * MAX_DEGREE)**N + 1)
    print(f"Direct involution counts by descents and fixed points agree through n={DIRECT}.")
    oeis = [
        1, 1, 2, 4, 8, 18, 38, 87, 192, 440, 998, 2290, 5272, 12136, 28150,
        65062, 151474, 351442, 819786, 1908065, 4456038, 10396496, 24300848,
        56795386, 132852610, 310877688, 727668738, 1704196516, 3991328120,
        9353198388, 21916754100, 51381073707, 120448701730,
    ]
    if [sum(row) for row in hist[:len(oeis)]] != oeis:
        raise AssertionError("A399659")
    print(f"All {len(oeis)} terms transcribed from OEIS A399659 agree.")
    print(f"Path DP and positive walk agree through n={N} for both tested z weights")
    print(f"at all {MAX_DEGREE+1} integer weights y=0,...,{MAX_DEGREE}.")
    print("Published fraction agrees at z=1 throughout the same range.")
    print(f"Total for n={N}: {sum(hist[N])}.")


if __name__ == "__main__":
    main()
