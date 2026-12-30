"""Finite consistency checks for the single proof of Question 3 in paper.md.

Everything here uses integers or exact rationals. No asymptotic bound is
inferred from the finite calculations. Python 3.10+, no external modules.
"""
from collections import defaultdict
from fractions import Fraction as F
from itertools import product, permutations
from pathlib import Path


def canonical_labels(sigma):
    rank=[]
    for i, v in enumerate(sigma):
        rank.append(1 + max((rank[j] for j in range(i) if sigma[j] > v), default=-1))
    return tuple(rank)


def table(word, d):
    rows = [[0]*d]
    slots = [[] for _ in range(d)]
    for i, c in enumerate(word):
        row = rows[-1].copy()
        row[c] += 1
        rows.append(row)
        slots[c].append(i)
    return rows, slots


def local_tests(P, Q, sigma, d):
    # Formula (3) uses inclusive prefix counts at the position and image.
    for i,c in enumerate(P[0]):
        x = P[1][i+1]
        y = Q[1][sigma[i]+1]
        if c and x[c-1] <= y[c-1]:
            return False
        if any(x[j] > y[j] for j in range(c+1,d)):
            return False
    return True


def check_canonical():
    total=passed=0
    for d, largest in ((2,7),(3,6),(4,5)):
        for n in range(1, largest+1):
            groups = defaultdict(list)
            for word in product(range(d),repeat=n):
                counts, pos = table(word,d)
                groups[tuple(counts[-1])].append((word,counts,pos))
            images=set()
            for words in groups.values():
                for P,Q in product(words,repeat=2):
                    sigma=tuple(Q[2][c][P[1][i][c]] for i,c in enumerate(P[0]))
                    ok=local_tests(P,Q,sigma,d)
                    assert ok == (canonical_labels(sigma)==P[0])
                    total+=1
                    if ok:
                        assert sigma not in images
                        images.add(sigma)
                        passed+=1
            assert images == {s for s in permutations(range(n)) if max(canonical_labels(s))<d}
    print(f"PASS  {total:,} matched word pairs, {passed:,} canonical pairs, all local rank tests.")


def check_gaussian():
    # Standard scalar bridge covariance multiplied by l.
    # The law of shifted (-Q1,Qd) has a cross term. Adding the independent
    # noise in Section 17 cancels it identically. Check every grid covariance below.
    tests=0
    diffs=0
    for d in range(2,11):
        for l,h,k in ((18,2,3),(30,4,1),(24,3,3),(29,2,7)):
            def C(i,j):
                return l*min(i,j)-i*j
            r=max(h,k)
            for i,j in product(range(r,l-r+1),repeat=2):
                a,b,c,e=i+h,i-k,j+h,j-k
                # Overall covariance multiplier d^2*l for the Q part only.
                shifted=(d-1)*(C(a,c)+C(b,e))+C(a,e)+C(b,c)
                added=C(a,c)+C(b,e)-C(a,e)-C(b,c)
                target=d*(C(a,c)+C(b,e))
                assert shifted+added == target
                tests+=1
                if j-i==h+k:
                    assert a == e
                    # This difference of two adjacent increments has
                    # coefficients +1,-2,+1 on the three endpoints.
                    weights=((b,1),(a,-2),(c,1))
                    variance=sum(u*v*C(i0,j0) for i0,u in weights for j0,v in weights)
                    assert variance == 2*(h+k)*l
                    diffs+=1
    print(f"PASS  {tests:,} shifted covariance entries and {diffs:,} adjacent-interval variances.")


def check_exponents():
    """Compute the powers independently, then check the printed table in Section 2."""
    half, quarter = F(1, 2), F(1, 4)
    cut, block, strip = F(999, 1000), F(4, 5), F(17, 25)
    count = 1 - block
    gap = (block - cut) / 2
    edge = count + 3 * (strip - cut) / 2
    double = count + 6 * gap
    near = count + 3 * gap
    shift = half - strip / 2
    shuffle = block / 4
    test = shuffle - block / 2
    symmetric = quarter - block / 2
    contact = count + 4 * gap + symmetric
    cuts = max(F(2, 3) - 1, quarter + cut / 2 - 1)
    trim = strip - block + strip / 2
    reference = max(cuts, edge, double, near + test, contact, -half)
    assert shift < shuffle < quarter < strip / 2 < block / 2 < cut / 2 < half
    assert strip - block > test   # survival dominates approximation error
    assert max(edge, double, near + test, contact) < F(-27, 100)
    assert count + max(edge, double) < 0   # repeated bad data in Section 21
    assert max(quarter + near, trim, half + edge, half + double, shuffle,
               half + near + test, block / 2 + near + symmetric) < F(23, 100)
    assert reference + half == F(499, 2000) < quarter

    expected = {
        "Cut comparison": (cuts,),
        "Bad endpoints": (edge,),
        "Two small gaps": (double,),
        "Near blocks": (near,),
        "Order comparison": (near + test,),
        "Near and at width wall": (contact,),
        "Bad data in the mean": (half + max(edge, double),),
        "Trimming in the mean": (trim,),
        "Shuffle and time shift": (shuffle, shift),
        "Summed reference error": (reference + half,),
    }
    paper = Path(__file__).with_name("paper.md").read_text(encoding="utf-8")
    table = paper.split("| Error | Power of $n$ | Calculation |", 1)[1].split("\n\n", 1)[0]
    rows = [line.strip("|").split("|") for line in table.splitlines() if line.startswith("| ")]
    assert len(rows) == len(expected)
    for name, powers, _ in rows:
        values = tuple(F(x.strip()) for x in powers.strip().strip("$").replace("\\", "").split(","))
        assert values == expected.pop(name.strip()), (name, values)
    assert not expected
    print(f"PASS  All {len(rows)} error rows, largest mean error power {reference + half} < 1/4.")


if __name__=="__main__":
    if not __debug__:
        raise RuntimeError("Run with assertions enabled.")
    check_canonical()
    check_gaussian()
    check_exponents()
