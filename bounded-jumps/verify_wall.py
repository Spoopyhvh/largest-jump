"""Finite checks of two reflection formulas used for the sharp rate.
Integer path counts, including a two-color walk of fixed parity.
"""
from collections import Counter
from itertools import combinations, permutations


def step(x, i, s):
    return x[:i]+(x[i]+s,)+x[i+1:]


def sign(order):
    return (-1)**sum(a>b for a,b in combinations(order,2))


def check_alternation():
    tests = 0
    for d in (2,3,4):
        for initial in [tuple(reversed(range(d))),
                        tuple(2*(d-j)-d for j in range(d))]:
            images = [(sign(y),tuple(initial[j] for j in y))
                      for y in permutations(range(d))]
            origin=(0,)*d
            free=Counter({origin:1})
            ordered=Counter({initial:1})
            for half in range(1,13):
                s=1 if half%2 else -1
                f=Counter()
                g=Counter()
                for x,num in free.items():
                    for i in range(d):
                        f[step(x,i,s)] += num
                for x,num in ordered.items():
                    for i in range(d):
                        y=step(x,i,s)
                        if all(a>b for a,b in zip(y,y[1:])):
                            g[y]+=num
                free=f
                ordered=g
                for y,count in ordered.items():
                    total=sum(sgn*free[tuple(b-a for a,b in zip(z,y))]
                              for sgn,z in images)
                    assert total==count,(d,initial,half,y,count,total)
                    tests+=1
    print(f"PASS  {tests:,} exact ordered half-step counts by alternating the start.")


def check_wall():
    tests = 0
    for d in range(2,8):
        for a in range(1,9):
            free=Counter({0:1})
            killed=Counter({a:1})
            for half in range(1,25):
                def push(layer, positive):
                    out=Counter()
                    for x,c in layer.items():
                        for delta,mu in ((-1,1),(0,d-2),(1,1)):
                            if mu and (not positive or x+delta>0):
                                out[x+delta]+=mu*c
                    return out
                free=push(free,False)
                killed=push(killed,True)
                assert sum(free.values())==d**half
                tail=0
                for v in range(a+half+1,0,-1):
                    assert killed[v]==free[v-a]-free[v+a]
                    tail+=killed[v]
                    assert tail==sum(free[i] for i in range(v-a,v+a))
                    tests+=1
    print(f"PASS  {tests:,} reflected upper-wall counts and as many telescoping tails.")


if __name__=="__main__":
    if not __debug__:
        raise RuntimeError("Run with assertions enabled.")
    check_alternation()
    check_wall()

