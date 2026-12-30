"""Exact certificate for the two poles in TWO-POLES.md. Python 3, no packages."""

from fractions import Fraction as F


def check(statement, label):
    if not statement:
        raise AssertionError(label)


# Integer polynomials in order of increasing degree.
def add(a, b):
    out = a + [0] * max(0, len(b) - len(a))
    for i, value in enumerate(b):
        out[i] += value
    return out


def multiply(a, b):
    out = [0] * (len(a) + len(b) - 1)
    for i, v in enumerate(a):
        for j, w in enumerate(b):
            out[i+j] += v*w
    return out


def diagonal(j):
    if j == 0:
        return [1, -1, -1]
    return add([1, 0, -2, 0, 1], [0]*(2*j+1) + [-1, 0, -1])


def determinant(start, end):
    prev, curr = [1], diagonal(start)
    for j in range(start+1, end+1):
        prev, curr = curr, add(multiply(diagonal(j), curr),
                               [0]*(4*j+2) + [-v for v in prev])
    return curr


def evaluate(poly, s):
    value = 0
    for coeff in reversed(poly):
        value = value*s + coeff
    return value


def derivative(a):
    return [i * a[i] for i in range(1, len(a))]


def norm(poly, r):
    return evaluate([abs(v) for v in poly], r)


def rouche():
    r = F(7, 10)
    check((1-r*r)**2 - r**15*(1+r)**2 > F(1, 5), "tail bound")
    check(5/(r-F(683, 1000)) < 300, "Cauchy derivative bound")
    D = determinant(0, 6)
    # b is the reciprocal series of D, through degree M+2.
    M = 256
    b = [1]
    for i in range(1, M+3):
        b.append(-sum(v*b[i-j] for j, v in enumerate(D[1:i+1], 1)))
    # Choose a quadratic A whose product with b has zeros at M+1 and M+2.
    A = [b[M]**2 - b[M-1]*b[M+1],
         b[M-1]*b[M+2] - b[M]*b[M+1],
         b[M+1]**2 - b[M]*b[M+2]]
    if A[0] < 0:
        A = [-v for v in A]
    W = multiply(A, b)[:M+1]
    a, d, e = A
    check(a > 0 and e > 0 and 0 < -d < 2*r*e and d*d > 4*a*e,
          "quadratic roots real, positive and centered left of r")
    low = evaluate(A, r)/a
    err1 = norm(add(multiply(W, D), [-v for v in A]), r)/a
    err2 = 5*r**30*norm(multiply(W, determinant(0, 5)), r)/a
    check(low > F(66, 10000), "quadratic lower bound")
    check(err1 < F(17, 100000), "polynomial error")
    check(err2 < F(2, 1000), "tail error")
    check(low > err1 + err2, "Rouche inequality")
    print("Rouche certificate passed: 0.0066 > 0.00017 + 0.002.")


# Closed intervals with endpoints in 10^-60 Z. Every operation rounds outward.
SCALE = 10**60


class Box:
    def __init__(self, lo, hi):
        if lo > hi:
            raise ArithmeticError("Empty interval")
        self.lo, self.hi = lo, hi

    @staticmethod
    def number(x):
        if isinstance(x, Box):
            return x
        if not isinstance(x, int):
            raise TypeError(x)
        return Box(x*SCALE, x*SCALE)

    def __neg__(self):
        return Box(-self.hi, -self.lo)

    def __add__(self, other):
        other = Box.number(other)
        return Box(self.lo+other.lo, self.hi+other.hi)

    __radd__ = __add__

    def __sub__(self, other):
        return self + (-other)

    def __rsub__(self, other):
        return (-self) + other

    def __mul__(self, other):
        other = Box.number(other)
        products = [a*b for a in (self.lo, self.hi) for b in (other.lo, other.hi)]
        return Box(min(products)//SCALE, -((-max(products))//SCALE))

    __rmul__ = __mul__

    def __pow__(self, exponent):
        if not isinstance(exponent, int) or exponent < 0:
            raise ArithmeticError("Expected a nonnegative integer power")
        value = Box.number(1)
        for _ in range(exponent):
            value *= self
        return value

    def inverse(self):
        if self.lo <= 0 <= self.hi:
            raise ArithmeticError("Interval denominator contains zero")
        return Box(SCALE**2 // self.hi, -((-SCALE**2) // self.lo))

    def check_prefix(self, prefix):
        step = F(1, 10**len(prefix.split(".")[1]))
        left = F(prefix)
        check(left < F(self.lo, SCALE) and F(self.hi, SCALE) < left + step,
              (prefix, self.lo, self.hi))


def values(s):
    check(0 < s.lo <= s.hi < 683*SCALE//1000, "small real s")
    # At level 13 the infinite tail and its derivative are rigorously bounded.
    H = Box(-5*SCALE, 5*SCALE)
    dH = Box(-300*SCALE, 300*SCALE)
    for j in range(12, 6, -1):
        b = diagonal(j)
        exponent = 4*j+6
        Hnew = (evaluate(b, s) - s**exponent * H).inverse()
        dH = Hnew**2 * (exponent*s**(exponent-1)*H + s**exponent*dH
                         - evaluate(derivative(b), s))
        H = Hnew
    g = s**30 * H
    dg = 30*s**29*H + s**30*dH
    D6, D5 = determinant(0, 6), determinant(0, 5)
    D = evaluate(D6, s) - g*evaluate(D5, s)
    dD = (evaluate(derivative(D6), s) - dg*evaluate(D5, s)
          - g*evaluate(derivative(D5), s))
    T = evaluate(determinant(1, 6), s) - g*evaluate(determinant(1, 5), s)
    return D, dD, T


def certify_root(digits, mu_prefix, amplitude_prefix, negative_residue_prefix):
    step = SCALE // 10**len(digits)
    lo = int(digits) * step
    hi = lo + step
    a = values(Box(lo, lo))[0]
    b = values(Box(hi, hi))[0]
    check(a.hi < 0 < b.lo or b.hi < 0 < a.lo, "opposite endpoint signs")
    s = Box(lo, hi)
    _, dD, T = values(s)
    mu = s + s.inverse()
    amplitude = -((1-s**2)**2) * T * (s*dD).inverse()
    mu.check_prefix(mu_prefix)
    amplitude.check_prefix(amplitude_prefix)
    (amplitude * mu.inverse()).check_prefix(negative_residue_prefix)
    print(f"Certified prefixes for s = 0.{digits}...")
    print(f"  mu = {mu_prefix}..., C = {amplitude_prefix}..., -res = {negative_residue_prefix}...")
    return mu, amplitude


def path_sanity_check(mu1, C1, mu2):
    # Independent finite checks on the two constants using the original paths.
    # They are not part of the analytic certificate.
    counts = {(0, 0): 1}
    expected = {40: ("0.16351034", "0.03817815"),
                100: ("0.16243234", "0.03094736"),
                220: ("0.16242815", "0.02994553")}
    for n in range(1, 221):
        after = {}
        for (h, debt), count in counts.items():
            moves = [(h+1, debt)]
            if h:
                moves.append((h-1, max(debt-1, 0)))
            if not debt:
                moves.append((h, h))
            for state in moves:
                if state[0] <= 220-n:
                    after[state] = after.get(state, 0) + count
        counts = after
        if n in expected:
            # Divide the count one step at a time to avoid underflow on the grid.
            ratio1 = Box.number(counts[0, 0])
            for _ in range(n):
                ratio1 *= mu1.inverse()
            ratio2 = (ratio1-C1) * (mu1*mu2.inverse())**n
            ratio1.check_prefix(expected[n][0])
            ratio2.check_prefix(expected[n][1])
    print("Original path counts confirm both scaled coefficient prefixes at n=40,100,220.")


if __name__ == "__main__":
    rouche()
    mu1, C1 = certify_root("558850618058606230215533616158", "2.34823756277364415252",
                          "0.16242815939391331231", "0.06917024153299876370")
    mu2, C2 = certify_root("682154075587922981561808890476", "2.14809855321658414862",
                          "0.02991086158223806402", "0.01392434324647220783")
    path_sanity_check(mu1, C1, mu2)
