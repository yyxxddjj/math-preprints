"""Finite examples for Diophantine Stability and Simultaneous Nonvanishing.

Python 3.9+, standard library. These tests use no number field database.
They illustrate identities in the proofs, without certifying the theorems.
"""
from collections import Counter
from itertools import product
from math import prod
import json
from random import Random


def rank(rows, p):
    """Row elimination over the field of p elements, including empty matrices."""
    a = [[x % p for x in row] for row in rows]
    r = 0
    for i in range(len(a[0]) if a else 0):
        k = next((j for j in range(r, len(a)) if a[j][i]), None)
        if k is None:
            continue
        a[k], a[r] = a[r], a[k]
        inv = pow(a[r][i], -1, p)
        pivot = [(x * inv) % p for x in a[r]]
        for j in range(r + 1, len(a)):
            t = a[j][i]
            if t:
                a[j] = [(x - t * y) % p for x, y in zip(a[j], pivot)]
        r += 1
    return r


def matmul(a, b, p):
    cols = list(zip(*b))
    return [[sum(u*v for u, v in zip(row, col)) % p for col in cols] for row in a]


def diagonal(dim, p, rng):
    """Self-adjoint for the orthogonal sum of standard symplectic planes."""
    n = 2 * dim
    j = [[(1 if a % 2 == 0 else -1) * int(b == (a ^ 1))
          for b in range(n)] for a in range(n)]
    r = [[rng.randrange(p) for _ in range(n)] for _ in range(n)]
    k = [[(r[a][b]-r[b][a]) % p for b in range(n)] for a in range(n)]
    d = matmul([[-x for x in row] for row in j], k, p)
    assert matmul(j, d, p) == matmul(list(zip(*d)), j, p)
    return d


C4 = [[0, 1, 0, 0], [1, 0, 0, 0], [0, 0, 0, -1], [0, 0, -1, 0]]
C5 = [[0, 1, 1, 0, 0], [1, 0, 0, 0, 0], [1, 0, 0, 0, 0],
      [0, 0, 0, 0, -1], [0, 0, 0, -1, 0]]
W = [1, 1, -1, -1]
U = [0, 1, -1, 0, 0]


def kept(mask, dim):
    return [i for i in range(2 * dim) if mask & (1 << (i // 2))]


def blocks():
    """Compress after choosing a diagonal. Check rank and all right sides."""
    cases = 0
    for p in (5, 7, 11, 13, 29):
        rng = Random(1900 + p)
        for dim in range(1, 5):
            for _ in range(7):
                d = diagonal(dim, p, rng)
                for mask in range(2**dim):
                    idx = kept(mask, dim)
                    for c, v in ((C4, W), (C5, U)):
                        basis = list(product(range(len(c)), idx))
                        m = [[(c[i][j] * (a == b) + d[a][b]) % p
                              for j, b in basis] for i, a in basis]
                        x = [[v[i] * (a == b) for b in idx] for i, a in basis]
                        y = [[int(c == C4 and a == b) for b in idx] for _, a in basis]
                        assert matmul(m, x, p) == y
                        assert rank(m, p) == 4 * len(idx)
                        cases += 1
    return cases


def paths():
    """Build each compressed three-group system, including reverse edges."""
    cases = 0
    for p in (5, 7, 13):
        rng = Random(p)
        d = [diagonal(2, p, rng) for _ in range(3)]
        for masks in product(range(4), repeat=3):
            basis = [(j, i, a) for j in range(3) for i in range(4)
                     for a in kept(masks[j], 2)]

            def entry(j, i, a, k, h, b):
                if j == k:
                    return (C4[i][h] * (a == b) + d[j][a][b]) % p
                return int(a == b and ((j == k+1 and h == 0) or
                                       (k == j+1 and i == 0)))

            m = [[entry(*row, *col) for col in basis] for row in basis]
            x = [[(-1)**(j+1) * W[i] * (a == b) *
                  all(a in kept(t, 2) for t in masks[:j+1])
                  for b in range(4)] for j, i, a in basis]
            y = [[(-int(j == 0 and a == b)) % p for b in range(4)]
                 for j, _, a in basis]
            assert matmul(m, x, p) == y and rank(m, p) == len(m)
            cases += 1
    return cases


def containment():
    """Enumerate kernels from the dual, including nested and mixed exponents."""
    counts = {}
    for p, exps in [(5, (1,)), (5, (2,)), (5, (2, 1)), (5, (1, 1, 1)),
                    (5, (2, 2)), (7, (2, 1)), (7, (1, 1, 1))]:
        orders = [p**a for a in exps]
        q = max(orders)
        group = list(product(*(range(n) for n in orders)))
        assert len(group) == prod(orders)
        kernels = set()
        for a in group[1:]:
            row = [x*(q//n) for x, n in zip(a, orders)]
            kernels.add(frozenset(i for i, y in enumerate(group)
                                  if sum(u*v for u, v in zip(row, y)) % q == 0))
        ks = sorted(kernels, key=lambda k: (len(k), sorted(k)))
        # A terminal coordinate survives precisely when no label lies in k.
        universe = set(range(len(group)))
        labels = [universe - k0 for k0 in ks]
        m = [[int(k.isdisjoint(path)) for k in ks] for path in labels]
        assert all(m[i][j] == (k <= k0)
                   for i, k0 in enumerate(ks) for j, k in enumerate(ks))
        assert rank(m, p) == len(ks)
        counts[" x ".join(map(str, orders))] = len(ks)
    return counts


def nonabelian_orbits():
    """Use the action of C7 semidirect C3 on the dual of (F_29)^3."""
    p, a = 29, 7
    assert pow(a, 7, p) == 1 and a != 1
    group = list(product(range(7), range(3)))

    def compose(h, k):
        i, j = h
        s, t = k
        return ((i + (2**j)*s) % 7, (j+t) % 3)

    def act(h, x):
        i, j = h
        return tuple(pow(a, i*(2**b), p)*x[(b+j) % 3] % p for b in range(3))

    def normalize(x):
        c = pow(next(v for v in x if v), -1, p)
        return tuple(v*c % p for v in x)

    axes = [(1, 0, 0), (0, 1, 0), (0, 0, 1)]
    assert any(compose(h, k) != compose(k, h) for h in group for k in group)
    assert all(act(h, act(k, x)) == act(compose(h, k), x)
               for h in group for k in group for x in axes)
    # A smaller separating set suffices for the equality test in Section 5.
    labels = axes + [tuple((u+s*v) % p for u, v in zip(axes[i], axes[j]))
                     for i in range(3) for j in range(i+1, 3) for s in range(1, p)]
    points = {normalize(x) for x in product(range(p), repeat=3) if any(x)}
    signature = {x: tuple(bool(sum(v*t for v, t in zip(x, u)) % p)
                          for u in labels) for x in points}
    assert len(set(signature.values())) == len(points) == 871
    inverses = {h: next(k for k in group if compose(k, h) == (0, 0)) for h in group}
    unseen, sizes = set(points), Counter()
    while unseen:
        x = min(unseen)
        orbit = {normalize(act(h, x)) for h in group}
        unseen.difference_update(orbit)
        sizes[len(orbit)] += 1
        stab = {h for h in group if normalize(act(h, x)) == x}
        for y in orbit:
            support = {h for h in group
                       if signature[normalize(act(inverses[h], y))] == signature[x]}
            representative = next(iter(support))
            assert support == {compose(representative, j) for j in stab}
    assert sizes == {3: 1, 7: 1, 21: 41}
    return dict(sorted(sizes.items()))


def weights_and_parity():
    weights = signs = 0
    for p in [7, 11, 13, 19, 29, 31, 43]:
        for d in range(1, p, 2):
            if (p-1) % d:
                continue
            a = next(b for b in range(1, p) if pow(b, d, p) == 1 and
                     all(pow(b, j, p) != 1 for j in range(1, d)))
            pairing = [[int((i+j) % d == 1 % d) for j in range(d)] for i in range(d)]
            assert rank(pairing, p) == d
            for i, j in product(range(d), repeat=2):
                b = pairing[i][j]
                assert (pow(a, i+j, p)*b - a*b) % p == 0
                assert sum(pow(a, h*(1-i-j), p)*b for h in range(d)) % p == d*b % p
            weights += 1
        for old_a, old_b in product(range(12), repeat=2):
            left, right = sorted([old_a, old_b])
            left += 2*((right-left)//2)
            m = [[int(abs(i-j) == right) for j in range(left+right)]
                 for i in range(left+right)]
            assert len(m) - rank(m, p) == (old_a + old_b) % 2
            assert all(not m[i][j] or ((i < right) != (j < right))
                       for i, j in product(range(len(m)), repeat=2))
            signs += 1
    return {"odd_weights": weights, "sign_pairs": signs}


def local_lifts():
    """The normalized second coefficient for local image of full order."""
    cases = 0
    for p in [5, 7, 11, 13]:
        def beta(a):
            return a*(a+1)//2 % p

        for a, b in product(range(p), repeat=2):
            assert (beta(a)+beta(b)-beta((a+b) % p)) % p == -a*b % p
            for c in range(1, p):
                # Different generators give a difference proportional to x.
                assert (beta(c*a)-c*c*beta(a)-c*(1-c)*a*pow(2, -1, p)) % p == 0
                cases += 1
    return cases


def determinant_fibers():
    """Count with matrices themselves, without first classifying eigenvalues."""
    result = {}
    for p in (5, 7, 11, 13, 17, 19, 23, 29):
        pos = neg = split = inert = 0
        for a, b, c, d in product(range(p), repeat=4):
            det = (a*d-b*c) % p
            if det == 1:
                pos += 1
                split += ((1-a)*(1-d)-b*c) % p == 0
            if det == p-1:
                neg += 1
                inert += ((1-a*a-b*c)*(1-d*d-b*c)-b*c*(a+d)**2) % p == 0
        assert pos == neg == p*(p*p-1) and split == p*p and inert == p*(p+1)
        result[p] = {"fiber": pos, "split_excluded": split, "inert_excluded": inert}
    return result


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Run with assertions enabled.")
    print(json.dumps({"compressed_blocks": blocks(), "three_group_paths": paths(),
                      "cyclic_kernels": containment(), "orbit_sizes": nonabelian_orbits(),
                      "weights_and_parity": weights_and_parity(), "local_lifts": local_lifts(),
                      "determinant_fibers": determinant_fibers()}, indent=2))
