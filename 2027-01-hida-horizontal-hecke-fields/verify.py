"""Standalone finite arithmetic verification for the classical counterexamples.

Uses only the Python 3 standard library. Checks finite identities (discriminants,
point counts mod l, modular form eta-quotient q-expansions, Hecke T_2 matrix,
eigenvector coordinates, quadratic twists, and Ramanujan Delta mod 11).
Does not replace modularity, solvable base change, or Hida control theorems.
"""
from math import comb


def elliptic_point_counts(p: int) -> list[int]:
    """Return affine solution counts y^2 = x^3 + 25x + 25 mod p for each x in F_p."""
    return [
        sum((y * y - x**3 - 25 * x - 25) % p == 0 for y in range(p))
        for x in range(p)
    ]


def eta_quotient(i: int, cutoff: int) -> list[int]:
    """Return q-expansion coefficients of A_i = eta(z)^(4-i) eta(5z)^4 eta(25z)^i up to q^cutoff."""
    a = [0] * (cutoff + 1)
    a[i + 1] = 1
    for d, mult in [(1, 4 - i), (5, 4), (25, i)]:
        for n in range(d, cutoff + 1, d):
            for r in range(cutoff, n - 1, -1):
                a[r] += sum(
                    (-1) ** j * comb(mult, j) * a[r - j * n]
                    for j in range(1, min(r // n, mult) + 1)
                )
    return a


def delta_coefficients(cutoff: int) -> list[int]:
    """Return q-expansion coefficients of Ramanujan's Delta = q * prod(1 - q^n)^24 up to q^cutoff."""
    a = [0] * (cutoff + 1)
    a[1] = 1
    for n in range(1, cutoff + 1):
        for r in range(cutoff, n - 1, -1):
            a[r] += sum(
                (-1) ** j * comb(24, j) * a[r - j * n]
                for j in range(1, min(r // n, 24) + 1)
            )
    return a


def linear_combination(vec: list[int], cols: list[list[int]]) -> list[int]:
    return [sum(x * y for x, y in zip(vec, row)) for row in zip(*cols)]


def hecke_weight4(q: int, coeff: list[int], cut: int) -> list[int]:
    """Apply T_q in weight 4 (trivial character) up to q^cut."""
    return [0] + [
        coeff[q * m] + (q**3 * coeff[m // q] if m % q == 0 else 0)
        for m in range(1, cut + 1)
    ]


def coordinates_in_basis(c: list[int], basis: list[list[int]]) -> list[int]:
    """Express c in the triangular basis A_0, ..., A_4 and verify all coefficients through cut."""
    vals = c.copy()
    vec = []
    for i, col in enumerate(basis):
        assert col[i + 1] == 1 and not any(col[: i + 1])
        v = vals[i + 1]
        vec.append(v)
        vals = [x - v * y for x, y in zip(vals, col)]
    # Sturm bound for S_4(Gamma_0(25)) is 10; we verify through q^50.
    assert not any(vals)
    return vec


def main() -> None:
    # 1. Elliptic curve E: y^2 = x^3 + 25x + 25
    disc_E = -16 * (4 * 25**3 + 27 * 25**2)
    assert disc_E == -16 * (5**4) * 127
    counts_11 = elliptic_point_counts(11)
    assert sum(counts_11) + 1 == 8
    a11_E = 11 - sum(counts_11)
    assert a11_E == 4
    assert pow(5, 2, 11) == 3 and all((x * x + x + 1) % 11 for x in range(11))
    assert (127**2 - 1) % 11 != 0
    print(f"E: Delta = {disc_E}, #E(F_11) = {sum(counts_11) + 1}, a_11(E) = {a11_E}")
    print(f"E affine counts mod 11: {counts_11}")

    # Check special fiber Y^2 = X^3 + 1 over F_25 = F_5[t]/(t^2 - 2)
    # Elements represented as (a, b) for a + b*t mod 5.
    def mul25(u, v):
        return ((u[0] * v[0] + 2 * u[1] * v[1]) % 5, (u[0] * v[1] + u[1] * v[0]) % 5)

    def add25(u, v):
        return ((u[0] + v[0]) % 5, (u[1] + v[1]) % 5)

    f25 = [(a, b) for a in range(5) for b in range(5)]
    pts_f25 = 1  # point at infinity
    for x in f25:
        rhs = add25(mul25(mul25(x, x), x), (1, 0))
        for y in f25:
            if mul25(y, y) == rhs:
                pts_f25 += 1
    assert pts_f25 == 36
    assert 25 + 1 - pts_f25 == -10
    print(f"Special fiber Y^2 = X^3 + 1 over F_25: #pts = {pts_f25}, trace = {25 + 1 - pts_f25}")

    # 2. Cubic polynomials defining F, F_0 and the split-11 variant
    for b, c, disc, expected_roots in [
        (-10, 5, 25 * 7 * 19, []),
        (-30, 30, 83700, [2, 3, 6]),
    ]:
        assert -4 * b**3 - 27 * c**2 == disc
        assert b % 5 == 0 and c % 5 == 0 and c % 25 != 0 and disc % 11 != 0
        vals_mod_11 = [(x**3 + b * x + c) % 11 for x in range(11)]
        actual_roots = [x for x, v in enumerate(vals_mod_11) if v == 0]
        assert actual_roots == expected_roots
        print(
            f"X^3 + ({b})X + {c}: disc = {disc}, values mod 11 = {vals_mod_11}, "
            f"roots mod 11 = {actual_roots}"
        )

    # 3. Weight-4 cusp forms on Gamma_0(25) via eta-quotients
    A = [eta_quotient(i, 550) for i in range(5)]
    T2_cols = [coordinates_in_basis(hecke_weight4(2, a, 50), A) for a in A]
    expected_T2_cols = [
        [-4, 0, 0, 0, 0],
        [1, 4, 10, 25, 0],
        [0, -2, -4, -10, 0],
        [0, 1, 2, 4, 5],
        [0, 0, 0, 0, -4],
    ]
    assert T2_cols == expected_T2_cols
    print("T_2 columns in basis (A_0, ..., A_4):")
    for col in T2_cols:
        print(" ", col)

    # Verify normalized Hecke eigenforms
    eigen_vecs = {
        "A_0 (old, level 5)": [1, 0, 0, 0, 0],
        "f_- (new, a_2 = -1)": [1, 3, 0, -15, -25],
        "f_+ (new, a_2 = +1)": [1, 5, 20, 25, 25],
        "f_0 (new, a_2 = +4)": [1, 8, 20, 40, 25],
    }
    forms = {}
    for name, vec in eigen_vecs.items():
        f = linear_combination(vec, A)
        forms[name] = f
        for q in [2, 3, 11]:
            assert hecke_weight4(q, f, 50) == [f[q] * x for x in f[:51]]
        print(f"{name}: coords = {vec}, a_1..a_11 = {f[1:12]}")

    f_minus = forms["f_- (new, a_2 = -1)"]
    f_plus = forms["f_+ (new, a_2 = +1)"]
    # Verify f_- == A_0 - A_4 (mod 3)
    for n in range(len(f_minus)):
        assert (f_minus[n] - (A[0][n] - A[4][n])) % 3 == 0
    # Verify f_+ = f_- twisted by (./5)
    legendre_5 = {0: 0, 1: 1, 2: -1, 3: -1, 4: 1}
    for n, val in enumerate(f_minus):
        assert f_plus[n] == legendre_5[n % 5] * val
    assert f_minus[11] == -43 and (-43) % 11 == 1 and pow(5, 5, 11) == 1
    print("Verified f_- == A_0 - A_4 (mod 3) and f_+ = f_- x (./5) through q^550.")

    # 4. Ramanujan's Delta through q^11 (tame bad prime U_5 = 0 example)
    delta = delta_coefficients(11)
    assert delta[1:12] == [
        1, -24, 252, -1472, 4830, -6048, -16744, 84480, -113643, -115920, 534612
    ]
    assert delta[11] % 11 == 1
    print(f"Ramanujan Delta a_1..a_11 = {delta[1:12]}, a_11 mod 11 = {delta[11] % 11}")

    # 5. Frobenius traces at q | 5 after ramification annihilation
    for k in [2, 4]:
        t_deg1 = 0
        det_val = 5 ** (k - 1)
        t_deg2 = t_deg1**2 - 2 * det_val
        print(f"Weight {k}: residue degree 1 trace = {t_deg1}, residue degree 2 trace = {t_deg2}")

    print("ALL FINITE ARITHMETIC CHECKS PASSED.")


if __name__ == "__main__":
    main()
