"""Finite consistency checks for QUARTER-POWER.md and GAUSSIAN.md.

Everything here uses integers or exact rationals. No asymptotic bound is
inferred from the finite calculations. Python 3.10+, no external modules.
"""
from collections import defaultdict
from fractions import Fraction as F
from itertools import product, permutations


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
    # Formula (12) uses inclusive prefix counts at the position and image.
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
    # noise in G1 cancels it identically. Check every grid covariance below.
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
    half=F(1,2)
    cut,block,strip=F(999,1000),F(4,5),F(17,25)
    weight=1-block
    near=weight+3*(block-cut)/2
    bad_edge=weight+3*(strip-cut)/2
    double=weight+3*(block-cut)
    shift_error=half-strip/2
    per_block=block/4-block/2
    assert shift_error==F(4,25)<block/4
    assert near==F(-985,10000)
    assert bad_edge==F(-2785,10000) and double==F(-397,1000)
    assert max(bad_edge,double,near+per_block)<F(-27,100)
    assert (strip-block)>per_block   # lower survival power beats coupling error
    errors = [
        half+bad_edge, half+double, half+near+per_block,
        block/2+near+(F(1,4)-block/2), strip/2+strip-block,
        F(1,4)+cut/2-1+half, F(2,3)-1+half, block/4, shift_error
    ]
    assert max(errors)==F(499,2000)<F(1,4)
    print("PASS  exact power comparison. Largest final error exponent in mean units:",
          max(errors), "< 1/4, before logarithmic factors.")


if __name__=="__main__":
    if not __debug__:
        raise RuntimeError("Run with assertions enabled.")
    check_canonical()
    check_gaussian()
    check_exponents()

