"""Finite exact-arithmetic verification for 2D triangular grid multiplicity covers.

Uses Python standard library only (exact integers and Fractions).
Verifies:
  1. Dual weights, layer coefficients p_a, and greedy triple pairing (k = 2..600).
  2. Fractional covering dual weights over all point-pair lines (k = 2..24).
  3. Staircase upper-bound construction pointwise (n = 1..80, k = 2..60).
  4. Exhaustive and randomized non-monotone boundary charging tests.
"""
from collections import Counter
from fractions import Fraction as F
from itertools import combinations, product
from math import gcd
from random import Random


def target_constant(k: int) -> F:
    j, c = divmod(k - 1, 3)
    return (
        F(2 * j + 1),
        F(2 * j + 1) + F(2 * j + 1, 3 * j + 2),
        F(2 * j + 2) + F(j + 1, 3 * j + 4),
    )[c]


def weights(k: int):
    j, c = divmod(k - 1, 3)
    h = j + c
    assert h > 0
    W = (j + 1) * (3 * j + 2 * c)
    w = [0] * k
    for i in range(1, h):
        w[j + i] = 3 * i - c
    w[j + h] = (3 - c) * (2 * j + c) // 2
    assert sum(w) * 2 == W
    return w, W


def transport(k: int):
    """Greedy triple pairing (counted in triple-scaled units)."""
    w, W = weights(k)
    if k == 3:
        return {}
    if k == 5:
        return {(2, 3, 3): F(4, 5), (2, 2, 3): F(1, 5)}
    remain = w[:]
    large = k - 1
    triples = Counter()
    waiting = None
    for i in range((k + 1) // 2):
        hungry = 2 * remain[i]
        remain[i] = 0
        while hungry:
            while large >= 0 and not remain[large]:
                large -= 1
            assert large >= 0 and i + large >= k
            take = min(hungry, remain[large])
            hungry -= take
            remain[large] -= take
            if waiting is not None:
                triples[i, large, waiting] += 3
                waiting = None
                take -= 1
            if take >= 2:
                triples[i, large, large] += 3 * (take // 2)
            if take % 2:
                waiting = large
        assert waiting is None
    for i, a in enumerate(remain):
        if a:
            triples[i, i, i] += a
    assert sum(triples.values()) == W // 2
    return {x: F(v, W // 2) for x, v in triples.items()}


def check_weights(top: int) -> None:
    tri = 0
    for k in range(2, top + 1):
        L = (2 * (k - 1) + 2) // 3
        w, W = weights(k)
        assert F(3 * L * (L + 1), 2 * (3 * L - k + 1)) == target_constant(k)
        assert F(3 * sum((k - i) * v for i, v in enumerate(w)), W) == target_constant(k)
        prev = 0
        for i in range(k - 1, -1, -1):
            prev += w[k - 1 - i]
            coeff = (k - i) * w[i] + 2 * prev
            assert coeff == W if i < L else 0 <= coeff <= W
        if k == 3:
            continue
        p = transport(k)
        tri += len(p)
        hist = Counter()
        for t, mass in p.items():
            pairs = sorted(a + b for a, b in combinations(t, 2))
            assert pairs[0] >= k or (k == 5 and pairs[0] == 4 and pairs[1] >= 5)
            for r in t:
                hist[r] += mass / 3
        assert all(hist[i] == F(2 * v, W) for i, v in enumerate(w))
    print(f"Weights & triple pairing: k=2..{top} passed ({tri} weighted triples checked; k=3 handled separately).")


def points(n: int):
    return [(x, y, n - 1 - x - y) for x in range(n) for y in range(n - x)]


def point_pair_lines(pts):
    obj = {}
    for a, b in combinations(pts, 2):
        u, v = b[1] - a[1], a[0] - b[0]
        g = gcd(u, v) * (1 if u > 0 or (u == 0 and v > 0) else -1)
        u, v = u // g, v // g
        obj.setdefault((u, v, u * a[0] + v * a[1]), set()).update([a, b])
    return obj


def check_fractional_dual(top: int) -> None:
    count = 0
    for k in range(2, top + 1):
        w, W = weights(k)
        P = points(k)
        q = {v: sum(w[t] for t in v) for v in P}
        assert sum(q.values()) == W * target_constant(k)
        assert all(t <= W for t in q.values())
        for S in point_pair_lines(P).values():
            assert sum(q[x] for x in S) <= W
            count += 1
    print(f"Fractional dual weights: k=2..{top} passed ({count} point-pair lines and all singletons).")


def check_staircase_construction(topn: int, topk: int) -> None:
    count = 0
    for k in range(2, topk + 1):
        m = k - 1
        L = (2 * m + 2) // 3
        M = 3 * L - m
        for n in range(1, topn + 1):
            cut = [(n * a + M - 1) // M for a in range(1, L + 1)]
            freq = [sum(x < t for t in cut) for x in range(n)]
            assert 3 * sum(freq) == 3 * sum(cut)
            assert n * target_constant(k) <= 3 * sum(freq) < n * target_constant(k) + 3 * L
            for x, y, z in points(n):
                assert freq[x] + freq[y] + freq[z] >= k
                count += 1
    print(f"Staircase upper bound: n=1..{topn}, k=2..{topk} passed ({count} pointwise evaluations).")


def check_boundary(H, k, R, P, skew=None):
    """Independent check of anchored boundary charging for arbitrary non-monotone H."""
    n = len(H[0])
    A = [[sum(h > r for h in arr) for r in range(k)] for arr in H]
    u = [next((a for a, b in enumerate(H[i]) if b <= R[i]), n) for i in range(3)]
    err = sum(r + s == k - 1 for r, s in combinations(R, 2))
    assert err <= 1 and min(r + s for r, s in combinations(R, 2)) >= k - 1
    D = 0
    cost = Counter()
    for i, r in enumerate(R):
        j, l = (i + 1) % 3, (i + 2) % 3
        sub = sum(max(n - A[i][r] - A[j][s] - A[l][k - 1 - r - s], 0) for s in range(k - r))
        D += sub
        actual = 0
        for x in P:
            if x[i] != u[i]:
                continue
            y, z = H[j][x[j]], H[l][x[l]]
            w = max(0, k - r - y - z)
            if w:
                assert x[j] >= u[j] and x[l] >= u[l]
                cost[x] += w
                actual += w
        assert sub <= actual
    boundary = [x for x in P if all(x[a] >= u[a] for a in range(3)) and any(x[a] == u[a] for a in range(3))]
    if skew is not None:
        assert all(len(S.intersection(boundary)) <= 2 for S in skew)

    def missing(x):
        return max(0, k - sum(H[a][x[a]] for a in range(3)))

    if sum(u) == n - 1:
        assert sum(cost.values()) <= 2 * missing(tuple(u))
        return "point"
    assert sum(max(0, z - missing(x)) for x, z in cost.items()) <= err
    assert D <= sum(missing(x) for x in boundary) + err
    return "empty" if sum(u) > n - 1 else "triangle"


def finite_boundary_checks() -> None:
    ct = Counter()
    for n, k in [(2, 2), (2, 3), (2, 5), (3, 2)]:
        P = points(n)
        skew = [S for (a, b, c), S in point_pair_lines(P).items() if a * b and a != b]
        triples = [(2, 2, 3), (2, 3, 3)] if k == 5 else [(k - 1,) * 3]
        for flat in product(range(k + 1), repeat=3 * n):
            H = [flat[i * n : (i + 1) * n] for i in range(3)]
            for R in triples:
                ct[check_boundary(H, k, R, P, skew)] += 1
    print(f"Exhaustive boundary tests: {sum(ct.values())} instances passed, {dict(ct)}.")
    rng = Random(20261223)
    ct = Counter()
    for _ in range(6000):
        n = rng.randrange(1, 17)
        k = rng.choice([2, 4] + list(range(5, 24)))
        P = points(n)
        H = [[rng.randrange(k + 1) for __ in range(n)] for i in range(3)]
        R = list(rng.choice(list(transport(k))))
        rng.shuffle(R)
        ct[check_boundary(H, k, tuple(R), P)] += 1
    print(f"Randomized non-monotone boundary tests: {sum(ct.values())} instances passed, {dict(ct)}.")


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Run without -O so Python assertions are enabled.")
    check_weights(600)
    check_fractional_dual(24)
    check_staircase_construction(80, 60)
    finite_boundary_checks()
