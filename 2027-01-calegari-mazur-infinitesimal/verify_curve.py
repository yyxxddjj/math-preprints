#!/usr/bin/env python3
"""
Independent finite verification script for the explicit elliptic curve
    E : y^2 + x y = x^3 + (1 + 5i)    over K = Q(i),  p = 5
used in Section 3 of:
    "Infinitesimally Classical Nearly Ordinary Deformations:
     Non-Geometric Counterexamples and Geometric Rigidity for
     Calegari--Mazur Conjecture 1.3"
    by Kun He and Wenjie Jian.

Uses only the Python 3 standard library.
"""

from fractions import Fraction
import math


def zi_add(u, v):
    return (u[0] + v[0], u[1] + v[1])


def zi_mul(u, v):
    return (u[0] * v[0] - u[1] * v[1], u[0] * v[1] + u[1] * v[0])


def zi_norm(u):
    return u[0] ** 2 + u[1] ** 2


def factor_int(n):
    res = {}
    d = 2
    while d * d <= n:
        while n % d == 0:
            res[d] = res.get(d, 0) + 1
            n //= d
        d += 1
    if n > 1:
        res[n] = res.get(n, 0) + 1
    return res


def count_points(q, i_mod_q):
    """Count F_q-points on y^2 + x y = x^3 + (1 + 5i) at a split prime above q."""
    assert (i_mod_q * i_mod_q + 1) % q == 0
    a_mod = (1 + 5 * i_mod_q) % q
    delta_mod = (-a_mod * (1 + 432 * a_mod)) % q
    assert delta_mod != 0, f"Bad reduction at q={q}, i={i_mod_q}"
    fibers = []
    total = 1  # point at infinity
    for x in range(q):
        cnt = sum(
            1 for y in range(q) if (y * y + x * y - (x * x * x + a_mod)) % q == 0
        )
        fibers.append(cnt)
        total += cnt
    trace = q + 1 - total
    return a_mod, fibers, total, trace


def main():
    # 1. Weierstrass invariants over Z[i]
    # a1 = 1, a2 = 0, a3 = 0, a4 = 0, a6 = a = 1 + 5i
    a = (1, 5)
    c4 = (1, 0)
    c6 = zi_add((-1, 0), zi_mul((-864, 0), a))
    one_plus_432a = zi_add((1, 0), zi_mul((432, 0), a))
    Delta = zi_mul((-a[0], -a[1]), one_plus_432a)

    # Check c4^3 - c6^2 = 1728 * Delta
    lhs = zi_add((1, 0), (-zi_mul(c6, c6)[0], -zi_mul(c6, c6)[1]))
    rhs = zi_mul((1728, 0), Delta)
    assert lhs == rhs
    assert c6 == (-865, -4320)
    assert Delta == (10367, -4325)

    # Exact norms and prime factorizations
    n_a = zi_norm(a)
    n_f = zi_norm(one_plus_432a)
    assert n_a == 26
    assert n_f == 4853089
    assert factor_int(n_a) == {2: 1, 13: 1}
    assert factor_int(n_f) == {4853089: 1}
    assert math.gcd(n_a, n_f) == 1
    assert zi_norm(Delta) == 2 * 13 * 4853089

    print("[OK] Weierstrass invariants: c4 = 1, c6 = -865 - 4320i, Delta = 10367 - 4325i.")
    print("[OK] Exact norm factorization: N(Delta) = 2 * 13 * 4853089 (squarefree; semistable everywhere).")

    # 2. Valuation at w_13 = (3 + 2i), where i == 5 (mod 13)
    assert (3 + 2 * 5) % 13 == 0
    assert (1 + 5 * 5) % 13 == 0
    assert (1 + 5 * 8) % 13 != 0
    print("[OK] Split multiplicative bad prime w_13 = (3 + 2i): i = 5 (mod w_13), v_{w_13}(Delta) = 1.")

    # 3. Point counts and exact affine fiber sizes at v_1, v_2 | 5 and w_17, w'_17 | 17
    expected = [
        (5, 2, 1, 10, -4, 1, None, [2, 2, 1, 2, 2]),
        (5, 3, 1, 10, -4, 1, None, [2, 2, 1, 2, 2]),
        (17, 4, 4, 24, -6, 3, 3, [2, 2, 2, 0, 2, 0, 2, 2, 0, 2, 2, 2, 1, 0, 2, 0, 2]),
        (17, 13, 15, 13, 5, 2, 0, [2, 0, 0, 0, 2, 0, 2, 2, 2, 0, 0, 0, 0, 0, 0, 2, 0]),
    ]
    for q, imod, exp_a, exp_pts, exp_tr, exp_disc5, exp_proj5, exp_fibers in expected:
        a_mod, fibers, total, tr = count_points(q, imod)
        disc5 = (tr * tr - 4 * q) % 5
        proj5 = (tr * tr * pow(q, -1, 5)) % 5 if q != 5 else None
        assert a_mod == exp_a
        assert fibers == exp_fibers
        assert total == exp_pts
        assert tr == exp_tr
        assert disc5 == exp_disc5
        assert proj5 == exp_proj5
        print(
            f"[OK] q={q:2d}, i={imod:2d}: a={a_mod:2d}, #E={total:2d}, "
            f"a_v={tr:3d}, disc(mod 5)={disc5}, tr^2/det(mod 5)={proj5}"
        )

    # 4. Short Weierstrass transformation and non-canonical-lift congruence at 5
    # X = x + 1/12, Y = y + x/2  =>  Y^2 = X^3 - X/48 + (a + 1/864)
    assert Fraction(1, 1728) - Fraction(1, 576) + Fraction(1, 864) == 0
    assert (1 + pow(864, -1, 5)) % 5 == 0
    assert c6 != (0, 0)
    print("[OK] Short Weierstrass form verified; a + 1/864 == 0 (mod 5) and j(E) != 1728.")

    # 5. Exhaustive verification that any two non-commuting order-5 unipotents generate SL_2(F_5)
    def mat_mul(A, B):
        return (
            ((A[0][0] * B[0][0] + A[0][1] * B[1][0]) % 5, (A[0][0] * B[0][1] + A[0][1] * B[1][1]) % 5),
            ((A[1][0] * B[0][0] + A[1][1] * B[1][0]) % 5, (A[1][0] * B[0][1] + A[1][1] * B[1][1]) % 5),
        )

    id2 = ((1, 0), (0, 1))
    sl2 = [
        ((a0, b0), (c0, d0))
        for a0 in range(5)
        for b0 in range(5)
        for c0 in range(5)
        for d0 in range(5)
        if (a0 * d0 - b0 * c0) % 5 == 1
    ]
    assert len(sl2) == 120

    def mat_pow(M, k):
        res = id2
        for _ in range(k):
            res = mat_mul(res, M)
        return res

    unips = [M for M in sl2 if M != id2 and mat_pow(M, 5) == id2]
    assert len(unips) == 24
    checked_pairs = 0
    for u1 in unips:
        for u2 in unips:
            if mat_mul(u1, u2) == mat_mul(u2, u1):
                continue
            grp = {id2, u1, u2}
            frontier = [u1, u2]
            while frontier:
                x = frontier.pop()
                for y in (u1, u2):
                    z = mat_mul(x, y)
                    if z not in grp:
                        grp.add(z)
                        frontier.append(z)
            assert len(grp) == 120
            checked_pairs += 1
    assert checked_pairs == 24 * 20
    print(f"[OK] Verified all {checked_pairs} non-commuting pairs of order-5 elements generate SL_2(F_5).")


if __name__ == "__main__":
    main()
