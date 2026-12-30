"""Finite checks for the bounded-jumps note. Python 3.10+, standard library only.
No simulation of limiting regimes and no numerical step in the proof.
"""
from bisect import bisect_left
from collections import Counter, defaultdict
from itertools import permutations, combinations, product
from math import comb, factorial, isclose, pi, prod, sin, sqrt
import cmath
import sys


def ranks(values):
    # Patience sorting on negated values gives LDS length ending here, minus 1.
    tops, out = [], []
    for value in values:
        j = bisect_left(tops, -value)
        if j == len(tops):
            tops.append(-value)
        else:
            tops[j] = -value
        out.append(j)
    return tuple(out)


def decode(p, q):
    places = defaultdict(list)
    for i in reversed(range(len(q))):
        places[q[i]].append(i)
    result = tuple(places[a].pop() for a in p)
    assert not any(places.values())
    return result


def jumps(s):
    return max((abs(b - a) for a, b in zip(s, s[1:])), default=0)


def add(x, index, change):
    return x[:index] + (x[index] + change,) + x[index+1:]


def strict(x, L=None):
    return (L is None or x[0] - x[-1] < L) and all(a>b for a,b in zip(x,x[1:]))


def neighbours(x, L=None):
    d = len(x)
    for a in range(d):
        mid = add(x,a,1)
        if strict(mid,L):
            for b in range(d):
                y = add(mid,b,-1)
                if strict(y,L):
                    yield y


def advance(counts, L=None):
    out = Counter()
    for x, number in counts.items():
        for y in neighbours(x,L):
            out[y] += number
    return out


def check_permutations():
    totals = Counter()
    expected3 = [1,2,6,23,59,111,201,409,898]
    seen = 0
    for n in range(1,9):
        for sig in permutations(range(n)):
            seen += 1
            p = ranks(sig)
            d = 1+max(p)
            q = [0]*n
            for i,v in enumerate(sig):
                q[v] = p[i]
            assert decode(p,q) == sig
            m = jumps(sig)
            assert max(abs(i-v) for i,v in enumerate(sig)) <= (d-1)*m
            for D in range(max(2,d),5):
                totals[D,n] += 1
    for d in (2,3,4):
        start = tuple(reversed(range(d)))
        counts = Counter({start:1})
        for n in range(1,9):
            counts = advance(counts)
            assert counts[start] == totals[d,n]
            if d == 2:
                assert counts[start] == comb(2*n,n)//(n+1)
    # Independent DFS constrained by jumps before testing the subsequence bound.
    def extend(path, unused):
        if not unused:
            return int(max(ranks(path)) < 3)
        return sum(extend(path+(j,),unused-{j}) for j in unused
                   if not path or abs(j-path[-1])<=3)
    small = [extend((),set(range(n))) for n in range(1,10)]
    assert small == expected3
    print(f"PASS  {seen:,} permutations, all lengths 1..8. Matched 24 chamber returns.")
    print("PASS  d=3, m=3 direct counts agree with Schubr section 9:", *small)


def signature(perm):
    return (-1)**sum(i>j for i,j in combinations(perm,2))


def states(d,L,c):
    # Construct all decreasing integer tuples, independently of residue lifts.
    return [x for x in (tuple(reversed(t)) for t in
            combinations(range(c//d-L, c//d+L+1),d))
            if sum(x)==c and x[0]-x[-1]<L]


def check_reflection():
    number=0
    for d,L in [(2,6),(3,6),(3,7),(4,7),(4,8),(5,8)]:
        for c in (0, d*(d-1)//2, -1):
            X = states(d,L,c)
            # Free difference walk folded only modulo L, without any wall.
            zero = (0,)*d
            free = Counter({zero:1})
            perms=[(j,signature(j)) for j in permutations(range(d))]
            signed={y:[(tuple(y[i] for i in j),sgn) for j,sgn in perms] for y in X}
            killed={x:Counter({x:1}) for x in X}
            for t in range(7):
                for x in X:
                    for y in X:
                        reflected=sum(sgn*free[tuple((b-a)%L for a,b in zip(x,z))]
                                      for z,sgn in signed[y])
                        assert reflected == killed[x][y], (d,L,c,x,y,t)
                        number+=1
                if t == 6:
                    break
                free_next=Counter()
                for z,count in free.items():
                    for a,b in product(range(d),repeat=2):
                        out=add(add(z,a,1),b,-1)
                        free_next[tuple(v%L for v in out)]+=count
                free=free_next
                killed={x:advance(killed[x],L) for x in X}
    print(f"PASS  {number:,} exact affine reflection identities, d=2..5, three sums per case.")


def psi(x,L):
    return prod(sin(pi*(i-j)/L) for i,j in combinations(x,2))


def check_fourier():
    # Compare full complex character expansion with exact walk entries.
    errors=[]
    leading=[]
    for d,L in [(2,7),(3,6),(3,7),(4,7),(4,8)]:
        perms=[(j, signature(j)) for j in permutations(range(d))]
        roots=[cmath.exp(2j*pi*k/L) for k in range(L)]
        for c in (0,1):
            X=states(d,L,c)
            mass=sum(psi(x,L)**2 for x in X)
            assert isclose(mass*4**comb(d,2), L**(d-1), rel_tol=1e-12)
            modes=[]
            for choice in permutations(range(1,L),d-1):
                k=choice+(0,)
                lam=(abs(sum(roots[a] for a in k))/d)**2
                det={x:sum(sign*roots[sum(a*x[j] for a,j in zip(k,perm))%L]
                           for perm,sign in perms) for x in X}
                modes.append((lam,det))
            principal=(sin(pi*d/L)/(d*sin(pi/L)))**2
            dominant = [e for e in modes if abs(e[0]-principal)<1e-12]
            assert len(dominant)==factorial(d)
            for x in X:
                counts=Counter({x:1})
                for t in range(6):
                    for y in X:
                        denom=factorial(d)*L**(d-1)
                        entry=sum(lam**t*det[x].conjugate()*det[y] for lam,det in modes)/denom
                        errors.append(abs(entry-counts[y]/d**(2*t)))
                        base=sum(det[x].conjugate()*det[y] for _,det in dominant)/denom
                        leading.append(abs(base-psi(x,L)*psi(y,L)/mass))
                    counts=advance(counts,L)
    assert max(errors+leading)<1e-11
    print(f"PASS  {len(errors):,} Fourier entries and leading factors. "
          f"Max absolute errors {max(errors):.3g}, {max(leading):.3g}.")


def check_constants():
    for d in range(2,11):
        r, D, power=d-1,comb(d,2),d*d-1
        s=prod(factorial(i) for i in range(1,d))
        A=s*sqrt(d)*(d/2)**(power/2)/(2*pi)**(r/2)
        gram=prod(sqrt(pi*d)*(d/2)**j*factorial(j) for j in range(d))
        assert isclose(gram/sqrt(pi)/(2*pi)**r,A,rel_tol=1e-12)
        K=(2*pi)**(2*D)*d**power*s**2/A
        paper=(2*pi)**((d-1)*(2*d+1)/2)*(2*d)**(power/2)*s/sqrt(d)
        assert isclose(K,paper,rel_tol=1e-12)
        if d in (2,3):
            assert isclose(K,32*pi**2.5 if d==2 else 2592*(2*pi)**7/sqrt(3))
    print("PASS  Gaussian normalization and K_d agree for d=2..10 (floating point).")


def check_joins():
    """Make genuine rank-matching changes across both seams in small examples.
    These exercise the local logic, not the large asymptotic cut scales.
    """
    num=0
    for d in (2,3,4,5):
        h=tuple(8*(d-1-2*i) for i in range(d))
        up=tuple(i for i,x in enumerate(h) for _ in range(max(x,0)))
        down=tuple(i for i,x in enumerate(h) for _ in range(max(-x,0)))
        def period(offset):
            return tuple((a+offset)%d for a in range(d))
        def core(index,n):
            return tuple(a for j in range(n) for a in period(index+3*j))
        for f,g in product(range(d),repeat=2):
            # Anchor the two extreme periods so the centre colour in odd
            # dimensions supplies a witness even at the last occurrence.
            left=(up+period(0)+core(f,63),down[::-1]+core(g,64))
            right=(core(g,64)+down,core(f,63)+period(0)[::-1]+up[::-1])
            assert tuple(left[0].count(a)-left[1].count(a) for a in range(d))==h
            assert tuple(right[1].count(a)-right[0].count(a) for a in range(d))==h
            old_p,old_q=(l+r for l,r in zip(left,right))
            old=decode(old_p,old_q)
            assert ranks(old)==old_p
            for s in (2,13,37):
                p=left[0]+core(f+g,s)+right[0]
                q=left[1]+core(f-g,s)+right[1]
                sig=decode(p,q)
                assert ranks(sig)==p
                assert jumps(sig)<=d*(max(h)-min(h)+5)
                cut=len(left[0])
                assert any(v>=cut for v in sig[:cut])
                assert any(v<cut+d*s for v in sig[cut+d*s:])
                assert all(sig[j]==v for j,v in enumerate(old[:cut]) if v<cut)
                assert all(sig[j+d*s]==v+d*s for j,v in enumerate(old[cut:],cut) if v>=cut)
                num+=1
    print(f"PASS  {num} two-sided word joins with changed rank matches, d=2..5.")


if __name__ == "__main__":
    if not __debug__:
        sys.exit("Run without -O to enable assertions.")
    check_permutations()
    check_reflection()
    check_fourier()
    check_constants()
    check_joins()

