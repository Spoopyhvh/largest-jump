"""Finite checks of the exact operations in DYCK-GAP.md. Python 3.9+, stdlib."""

from collections import Counter
from functools import lru_cache
from itertools import accumulate, combinations
from math import comb


LIMIT = 9


def require(condition, message):
    if not condition:
        raise AssertionError(message)


def heights(increments):
    return tuple(accumulate(increments, initial=0))


def dyck_words(n):
    for ups in combinations(range(2*n), n):
        word = [-1] * (2*n)
        for i in ups:
            word[i] = 1
        if min(heights(word)) >= 0:
            yield tuple(word)


def peak_rotation(word):
    """Check the entire circular deficit sequence, not only its maximum."""
    w = word + (-1,)
    s = heights(w)
    peak = max(s)
    cut = max(i for i, x in enumerate(s) if x == peak)
    rotated = tuple(-step for step in w[cut:]+w[:cut])
    r = heights(rotated)
    require(r[-1] == 1 and min(r[1:]) == 1, "positive after rotation")
    for j in range(1, len(w)+1):
        wraps, index = divmod(cut+j, len(w))
        require(r[j] == peak-s[index]+wraps, "deficit identity")
    return rotated[1:]


def encode(word):
    """First signs are B increments and second signs are A increments."""
    b, a = word[::2], word[1::2]
    A, B = heights(a), heights(b)
    X = tuple((i+j)//2 for i, j in zip(A, B))
    H = max(X)
    p = tuple(v == 1 for v in a)
    q = tuple(v == -1 for v in b)
    targets = {bit: iter([i for i, v in enumerate(q, 1) if v == bit])
               for bit in (False, True)}
    perm = tuple(next(targets[bit]) for bit in p)
    for i, value in enumerate(perm, 1):
        require(abs(value-i) == A[i]+B[value], "D1")
        require(p[i-1] == (value > i), "excedance")
    require(not any(perm[i] > perm[j] > perm[k]
                    for i, j, k in combinations(range(len(p)), 3)), "321")
    require(max(heights(word)) in (2*H, 2*H+1), "even heights")
    require(H == 0 or any(p[i-1] and not p[i] and X[i] == H
                          for i in range(1, len(p))), "mixed pair at maximum")
    return a, b, X, perm


def admissible(a, b, start):
    level = 2*start
    for da, db in zip(a, b):
        level += db
        if level < 0:
            return False
        level += da
        if level < 0:
            return False
    return True


def rotation_images(a, b, start, h):
    r = b
    while True:
        r = r[h:]+r[:h]
        if r == b:
            return b[h:]+b[:h], b[-h:]+b[:-h], True
        if not admissible(a, r, start):
            return b, b, False


def swap_image(a, b, start, h):
    candidate = b[-h:]+b[h:-h]+b[:h]
    if admissible(a, candidate, start):
        return candidate, True
    return b, False


@lru_cache(maxsize=None)
def check_block(a, b, start):
    """Block endpoints are fixed, so verifying each block checks every partition."""
    h = min(2*start, len(a)//4)
    if h == 0:
        return 0, 0, 0
    left, right, allowed = rotation_images(a, b, start, h)
    swap, can_swap = swap_image(a, b, start, h)
    for image in (left, right, swap):
        require(admissible(a, image, start), "guard failure")
        require(sum(image) == sum(b), "endpoint changed")
    require(rotation_images(a, left, start, h)[1] == b, "right inverse")
    require(rotation_images(a, right, start, h)[0] == b, "left inverse")
    require(swap_image(a, swap, start, h)[0] == b, "swap inverse")
    B, plus, minus = heights(b), heights(left), heights(right)
    U, V = sum(b[:h]), sum(b[-h:])
    if allowed:
        for i in range(h, len(a)-h+1):
            require(plus[i] == B[i+h]-U, "left offset")
            require(minus[i] == B[i-h]+V, "right offset")
    if can_swap:
        require(sum(swap[:h])-sum(swap[-h:]) == V-U, "offset sign")
    return 1, int(left != b), int(swap != b)


def main():
    totals = [0, 0, 0]
    word_count = 0
    for n in range(1, LIMIT+1):
        words = set(dyck_words(n))
        require(len(words) == comb(2*n, n)//(n+1), "Catalan count")
        require({peak_rotation(w) for w in words} == words, "peak bijection")
        permutations, fibers = set(), Counter()
        for word in words:
            a, b, X, perm = encode(word)
            permutations.add(perm)
            fibers[X] += 1
            for f in range(n-3):
                for g in range(f+4, n+1):
                    result = check_block(a[f:g], b[f:g], X[f])
                    for i, count in enumerate(result):
                        totals[i] += count
        for X, count in fibers.items():
            free = sum(i == j > 0 for i, j in zip(X, X[1:]))
            require(count == 2**free, "conditional signs")
        require(len(permutations) == len(words), "permutation bijection")
        word_count += len(words)
    print(f"Dyck paths of semilength 1 through {LIMIT}: {word_count}.")
    print("Peak rotation, conditional sign counts, permutations and D1 passed.")
    print(f"Blocks with h>0: {totals[0]}.")
    print(f"Nonidentity left rotations: {totals[1]}. Nonidentity swaps: {totals[2]}.")
    print("All local inverses, admissibility checks and offsets passed.")


if __name__ == "__main__":
    main()
