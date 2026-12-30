"""Two exact, independent ways to compute every A399659 coefficient through n=220."""
from math import comb
from collections import defaultdict
from pathlib import Path
import sys

PREFIX = [1, 1, 2, 4, 8, 18, 38, 87, 192, 440, 998, 2290, 5272, 12136, 28150,
          65062, 151474, 351442, 819786, 1908065, 4456038, 10396496, 24300848,
          56795386, 132852610, 310877688, 727668738, 1704196516, 3991328120,
          9353198388, 21916754100, 51381073707, 120448701730]


def transfer(n):
    # A state records the number of open arcs before/after the latest fixed point.
    states = {(0,0): 1}
    yield 1
    for step in range(1,n+1):
        nxt = defaultdict(int)
        for (old,new), count in states.items():
            if old+new+1 <= n-step:
                nxt[old,new+1] += count
            if old:
                nxt[old-1,new] += count
            else:
                if new <= n-step:
                    nxt[new,0] += count
                if new:
                    nxt[0,new-1] += count
        states = nxt
        yield states[0,0]


def inverse(series):
    assert series[0] == 1
    c = [1]
    for k in range(1,len(series)):
        c.append(-sum(series[j]*c[k-j] for j in range(1,k+1)))
    return c


def continued_fraction(n):
    # Start at the first depth where a missing tail has order > n.
    depth = (n-6)//4+1
    tail = [0]*(n+1)
    for j in range(depth, -1, -1):
        denom = [0]*(n+1)
        if j:
            denom[0],denom[2],denom[4] = 1,-2,1
            denom[2*j+1] -= 1
            denom[2*j+3] -= 1
        else:
            denom[:3] = [1,-1,-1]
        hop = 4*j+6
        for k in range(hop,n+1):
            denom[k] -= tail[k-hop]
        tail=inverse(denom)
    # First multiply by 1-s^4, then apply Lagrange inversion s=x(1+s^2).
    f=[v-(tail[i-4] if i>=4 else 0) for i,v in enumerate(tail)]
    yield f[0]
    for m in range(1,n+1):
        numer=sum(k*f[k]*comb(m,(m-k)//2) for k in range(m,0,-2))
        value, remainder = divmod(numer,m)
        assert not remainder
        yield value


if __name__ == "__main__":
    if not __debug__:
        sys.exit("Run without -O.")
    terms=list(transfer(220))
    assert len(terms)==221
    assert terms[:len(PREFIX)] == PREFIX
    assert terms==list(continued_fraction(220))
    data=''.join(f"{n} {a}\n" for n,a in enumerate(terms))
    if '--write' in sys.argv:
        Path(__file__).with_name('A399659-0-220.txt').write_bytes(data.encode('ascii'))
    else:
        assert Path(__file__).with_name('A399659-0-220.txt').read_text('ascii')==data
    print("PASS  All 221 exact terms from n=0 through 220 agree by two methods.")
    print("PASS  All 33 published initial terms agree.")
    print("a(220) =",terms[-1])

