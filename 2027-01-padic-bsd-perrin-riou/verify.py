#!/usr/bin/env python3
"""Exact finite and algebraic verification checks for:
'Cyclotomic Bockstein Regulators, p-Adic Heights, and Leading-Term Formulas for Elliptic Curves'
by Kun He and Wenjie Jian.

Uses only the Python 3 standard library.
"""

import cmath
import math


def count_weierstrass_points(p: int, a4: int, a6: int) -> int:
    """Count F_p-rational points on y^2 = x^3 + a4*x + a6 (including infinity)."""
    count = 1
    for x in range(p):
        rhs = (x * x * x + a4 * x + a6) % p
        for y in range(p):
            if (y * y) % p == rhs:
                count += 1
    return count


def check_split_multiplicative_scaling() -> None:
    """Verify E: y^2 = x^3 - x + 1 at p = 23 has split multiplicative reduction,
    a nontorsion rational point (0,1), and Tate-vs-Neron differential ratio c_omega != +-1."""
    a4, a6 = -1, 1
    c4 = -48 * a4
    c6 = -864 * a6
    delta = (c4 ** 3 - c6 ** 2) // 1728
    assert c4 == 48 and c6 == -864 and delta == -368
    assert delta == -(2 ** 4) * 23

    # Minimal model mod 23: node at (13, 0), tangent cone y^2 = 16(x - 13)^2 (split)
    x0 = 13
    assert (x0 ** 3 - x0 + 1) % 23 == 0
    assert (3 * x0 ** 2 - 1) % 23 == 0
    slope_sq = (3 * x0) % 23
    assert slope_sq == 16 and (4 * 4) % 23 == slope_sq

    # Rational point (0, 1) is nontorsion via good reductions at 3 and 5
    assert 1 ** 2 == 0 ** 3 - 0 + 1
    n3 = count_weierstrass_points(3, a4, a6)
    n5 = count_weierstrass_points(5, a4, a6)
    assert n3 == 7 and n5 == 8 and math.gcd(n3, n5) == 1

    # c_omega^4 = c4(E_q)/c4(E) = 1/48 = 1/2 = 12 (mod 23) != 1
    c_omega_4_mod_23 = pow(c4, -1, 23)
    assert c_omega_4_mod_23 == 12 and c_omega_4_mod_23 != 1
    print("[PASS] Check 1: Split multiplicative scaling counterexample (E: y^2 = x^3 - x + 1, p = 23)")


def check_irreducibility_rank1_example() -> None:
    """Verify E_21: y^2 = x^3 - 441x has irreducible mod-11 Galois representation via q = 23."""
    n23 = count_weierstrass_points(23, -441, 0)
    a23 = 23 + 1 - n23
    assert n23 == 24 and a23 == 0
    disc_mod_11 = (-4 * 23) % 11
    assert disc_mod_11 == 7
    squares_mod_11 = {(x * x) % 11 for x in range(11)}
    assert disc_mod_11 not in squares_mod_11
    print("[PASS] Check 2: Irreducibility of E_21: y^2 = x^3 - 441x mod 11 (via a_23 = 0)")


def check_supersingular_trace_example() -> None:
    """Verify E: y^2 = x^3 - x at p = 3: a_3 = 0, Q_3(alpha) = Q_3(mu_3),
    and the missing-coset sum over a == 1 (mod 3) vanishes for m = 2, 3, 4."""
    n3 = count_weierstrass_points(3, -1, 0)
    a3 = 3 + 1 - n3
    assert n3 == 4 and a3 == 0

    for m in (2, 3, 4):
        modulus = 3 ** m
        order_gamma = 3 ** (m - 1)
        chi = {}
        val = 1
        for k in range(order_gamma):
            c = cmath.exp(2j * math.pi * k / order_gamma)
            chi[val % modulus] = c
            chi[(-val) % modulus] = c
            val = (val * 4) % modulus
        h = 1 + 3 ** (m - 1)
        assert abs(chi[h] ** 3 - 1) < 1e-12 and abs(chi[h] - 1) > 0.5
        coset_sum = sum(chi[a] * cmath.exp(2j * math.pi * a / modulus) for a in range(1, modulus, 3))
        full_sum = sum(chi[a] * cmath.exp(2j * math.pi * a / modulus) for a in range(modulus) if a % 3 != 0)
        assert abs(coset_sum) < 1e-10
        assert abs(abs(full_sum) - math.sqrt(modulus)) < 1e-10
    print("[PASS] Check 3: Supersingular field-trace vs tensor-trace test (E: y^2 = x^3 - x, p = 3)")


def check_sprung_zero_value_matrix() -> None:
    """Verify Sprung's M(0) identity and detect the sign misprint in the 2015 printed matrix."""
    for p, ap in [(3, 0), (3, 3), (3, -3), (5, 0), (7, 0), (11, 0)]:
        disc = cmath.sqrt(ap * ap - 4 * p)
        al = (ap + disc) / 2
        be = (ap - disc) / 2
        m0 = [[-1 / (al ** 2), -1 / (be ** 2)], [be / (al ** 2), al / (be ** 2)]]
        v = [-ap ** 2 + 2 * ap + p - 1, 2 - ap]
        prod = [v[0] * m0[0][0] + v[1] * m0[1][0], v[0] * m0[0][1] + v[1] * m0[1][1]]
        target = [(1 - 1 / al) ** 2, (1 - 1 / be) ** 2]
        assert abs(prod[0] - target[0]) < 1e-11 and abs(prod[1] - target[1]) < 1e-11
        if ap == 0:
            # Printed matrix in arXiv:1512.09362v1 Theorem 2.3 gives opposite sign
            m0_bad = [[-1 / p, -1 / p], [be / p, al / p]]
            bad0 = v[0] * m0_bad[0][0] + v[1] * m0_bad[1][0]
            assert abs(bad0 + target[0]) < 1e-11
    print("[PASS] Check 4: Sprung M(0) identity verified across (p, a_p) pairs")


def poly_mul(p_poly, q_poly, mod_poly):
    d = len(mod_poly) - 1
    res = [0] * (len(p_poly) + len(q_poly) - 1)
    for i, a in enumerate(p_poly):
        if a:
            for j, b in enumerate(q_poly):
                res[i + j] += a * b
    for k in range(len(res) - 1, d - 1, -1):
        c = res[k]
        if c:
            for j in range(d + 1):
                res[k - d + j] -= c * mod_poly[j]
    return res[:d]


def poly_add(p_poly, q_poly):
    return [a + b for a, b in zip(p_poly, q_poly)]


def poly_scale(c: int, p_poly):
    return [c * x for x in p_poly]


def phi_poly(p: int, i: int, mod_poly):
    d = len(mod_poly) - 1
    res = [0] * d
    for k in range(p):
        exp = k * (p ** (i - 1))
        term = [1] + [0] * (d - 1)
        base = [0, 1] + [0] * (d - 2) if d > 1 else [-mod_poly[0]]
        e = exp
        while e > 0:
            if e & 1:
                term = poly_mul(term, base, mod_poly)
            base = poly_mul(base, base, mod_poly)
            e >>= 1
        res = poly_add(res, term)
    return res


def check_chromatic_matrices() -> None:
    """Verify H_n = Ytilde * A_1 * ... * A_n in Z[X]/Phi_{p^n}(X) for 33 (p, a_p, n) triples:
    second column vanishes, first column equals (-P_{2,n}, b_1 P_{3,n})^t, and zero pattern matches theory."""
    cases = (
        [(3, ap, n) for ap in (0, 3, -3) for n in range(1, 9)]
        + [(5, 0, n) for n in range(1, 6)]
        + [(7, 0, n) for n in range(1, 5)]
    )
    assert len(cases) == 33
    for p, ap, n in cases:
        deg = (p - 1) * (p ** (n - 1))
        mod_poly = [0] * (deg + 1)
        for k in range(p):
            mod_poly[k * (p ** (n - 1))] = 1
        one = [1] + [0] * (deg - 1)
        zero = [0] * deg
        mat = [[zero, one], [poly_scale(-1, one), poly_scale(-ap, one)]]
        bs = [None]
        for i in range(1, n + 1):
            bi = phi_poly(p, i, mod_poly)
            bs.append(bi)
            new_mat = [[None, None], [None, None]]
            for r in range(2):
                new_mat[r][0] = poly_add(poly_scale(ap, mat[r][0]), poly_scale(-1, mat[r][1]))
                new_mat[r][1] = poly_mul(mat[r][0], bi, mod_poly)
            mat = new_mat

        assert mat[0][1] == zero and mat[1][1] == zero

        if n == 1:
            assert mat[0][0] == poly_scale(-1, one) and mat[1][0] == zero
        else:
            # Matching-polynomial recursion P_{j,k}
            memo = {}

            def p_match(j: int, k: int):
                if j > k:
                    return one
                if j == k:
                    return poly_scale(ap, one)
                if (j, k) not in memo:
                    memo[(j, k)] = poly_add(
                        poly_scale(ap, p_match(j, k - 1)),
                        poly_scale(-1, poly_mul(bs[k - 1], p_match(j, k - 2), mod_poly)),
                    )
                return memo[(j, k)]

            assert mat[0][0] == poly_scale(-1, p_match(2, n))
            assert mat[1][0] == poly_mul(bs[1], p_match(3, n), mod_poly)
            if ap == 0:
                if n % 2 == 1:
                    assert mat[0][0] != zero and mat[1][0] == zero
                else:
                    assert mat[0][0] == zero and mat[1][0] != zero
            else:
                assert mat[0][0] != zero and mat[1][0] != zero
    print("[PASS] Check 5: All 33 Sprung chromatic matrix identities verified in Z[X]/Phi_{p^n}(X)")


def main() -> None:
    check_split_multiplicative_scaling()
    check_irreducibility_rank1_example()
    check_supersingular_trace_example()
    check_sprung_zero_value_matrix()
    check_chromatic_matrices()
    print("ALL VERIFICATION CHECKS PASSED.")


if __name__ == "__main__":
    main()
