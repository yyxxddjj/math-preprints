"""Verify the non-CM conjugate counterexample to Silverman's Question 5.8.

Standard library only (Python 3.9+). Checks:
  1. Rational points P = (0, 1) on E: y^2 = x^3 - x + 1,
     Q = (2, sqrt(7)) on E(Q(sqrt(7))), and Q' = (14, 49) on the quadratic twist
     E': y^2 = x^3 - 49x + 343.
  2. Common non-integral j-invariant j = -6912/23 (confirming non-CM).
  3. Good-reduction point counts modulo 3 and 5:
     (#E(F_3), #E(F_5)) = (7, 8), (#E'(F_3), #E'(F_5)) = (7, 4),
     establishing E(Q)_tors = E'(Q)_tors = {O} and Q-non-isogeny of E and E'.
  4. Determinant identity det [[u+v, u-v], [u-v, u+v]] = 4uv.
"""
from fractions import Fraction
from math import gcd


def count_points(a: int, b: int, p: int) -> int:
    """Count projective F_p-points on y^2 = x^3 + ax + b at a good prime p."""
    assert (4 * a**3 + 27 * b**2) % p != 0
    return 1 + sum(
        (y * y - x**3 - a * x - b) % p == 0
        for x in range(p)
        for y in range(p)
    )


def main() -> None:
    # Verify point equations and quadratic twist map (x, y) -> (7x, 7*sqrt(7)*y).
    assert 1**2 == 0**3 - 0 + 1
    assert 7 == 2**3 - 2 + 1
    assert 49**2 == 14**3 - 49 * 14 + 343
    assert (7 * 2, 7 * 7) == (14, 49)

    invariants = set()
    for a, b in [(-1, 1), (-49, 343)]:
        invariants.add(Fraction(1728 * 4 * a**3, 4 * a**3 + 27 * b**2))
        n3, n5 = (count_points(a, b, p) for p in (3, 5))
        assert (n3, n5) == ((7, 8) if a == -1 else (7, 4))
        assert gcd(n3, n5) == 1 and n5 % 3 != 0 and n3 % 5 != 0
        print(f"Model (a={a}, b={b}): (#F_3, #F_5) = ({n3}, {n5})")

    assert invariants == {Fraction(-6912, 23)}
    j_val = next(iter(invariants))
    assert j_val.denominator != 1
    print(f"Common j-invariant: j = {j_val}")

    # Formal polynomial coefficients of (u^2, uv, v^2) in (u+v)^2 - (u-v)^2.
    det_coeffs = tuple(x - y for x, y in zip((1, 2, 1), (1, -2, 1)))
    assert det_coeffs == (0, 4, 0)
    print(f"Determinant coefficients (u^2, uv, v^2): {det_coeffs}")
    print("All non-CM counterexample assertions passed.")


if __name__ == "__main__":
    main()
