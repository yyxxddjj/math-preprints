"""Verify the explicit CM rank-2 elliptic curve witness and residue degrees.

Standard library only (Python 3.9+). Checks:
  1. Rational points P = (-16, 120) and Q = (-2, 48) on the CM curve
     E: y^2 = x^3 - 34^2 x.
  2. Good-reduction point counts (#E(F_3), #E(F_7)) = (4, 8), certifying
     E(Q)_tors = E(Q)[2] of order 4.
  3. 2-descent square-class map delta: E(Q) -> (Q^x / Q^{x2})^3 proving that
     P and Q are Z-linearly independent modulo torsion.
  4. Formal s-degrees D(AC) = 2 and D(AC - B^2) = 1 along the rank-one
     residue shift (A + s u^2, B + s u v, C + s v^2).
"""
from itertools import product
from math import gcd

D = 34
ROOTS = (0, D, -D)
POINTS = ((-16, 120), (-2, 48))


def count_points(p: int) -> int:
    """Count projective F_p-points on y^2 = x^3 - D^2 x at a good prime p."""
    assert (2 * D) % p != 0
    return 1 + sum(
        (y * y - x * x * x + D * D * x) % p == 0
        for x, y in product(range(p), repeat=2)
    )


def squarefree_part(n: int) -> int:
    """Return the unique squarefree integer in the square class of n != 0."""
    assert n != 0
    p = 2
    while p * p <= abs(n):
        while n % (p * p) == 0:
            n //= p * p
        p += 1
    return n


def delta(x: int) -> tuple[int, int, int]:
    """Evaluate the 2-descent homomorphism delta at an affine point with abscissa x."""
    return tuple(
        squarefree_part(x - a if x != a else 3 * x * x - D * D)
        for a in ROOTS
    )


def multiply_classes(v: tuple[int, ...], w: tuple[int, ...]) -> tuple[int, ...]:
    """Multiply two elements of (Q^x / Q^{x2})^3."""
    return tuple(squarefree_part(a * b) for a, b in zip(v, w))


def poly_add(
    left: dict[tuple[int, ...], int],
    right: dict[tuple[int, ...], int],
    factor: int = 1,
) -> dict[tuple[int, ...], int]:
    result = dict(left)
    for monomial, coeff in right.items():
        result[monomial] = result.get(monomial, 0) + factor * coeff
    return {m: c for m, c in result.items() if c != 0}


def poly_mul(
    left: dict[tuple[int, ...], int],
    right: dict[tuple[int, ...], int],
) -> dict[tuple[int, ...], int]:
    result: dict[tuple[int, ...], int] = {}
    for v, a in left.items():
        for w, b in right.items():
            exponents = tuple(i + j for i, j in zip(v, w))
            result[exponents] = result.get(exponents, 0) + a * b
    return {m: c for m, c in result.items() if c != 0}


def monomial(*powers: int) -> dict[tuple[int, ...], int]:
    return {powers: 1}


def main() -> None:
    for x, y in POINTS:
        assert y * y == x * x * x - D * D * x

    n3, n7 = count_points(3), count_points(7)
    assert (n3, n7) == (4, 8) and gcd(n3, n7) == 4 and n7 % 3 != 0 and n3 % 7 != 0
    print(f"Good-reduction counts: #E(F_3) = {n3}, #E(F_7) = {n7}")

    torsion_classes = {(1, 1, 1), *(delta(e) for e in ROOTS)}
    u, v = (delta(x) for x, _ in POINTS)
    assert (u, v) == ((-1, -2, 2), (-2, -1, 2))
    uv = multiply_classes(u, v)
    assert uv == (2, 2, 1)
    distinct = {u, v, uv}
    assert len(distinct) == 3 and not (torsion_classes & distinct)
    print(f"Torsion square classes: {sorted(torsion_classes)}")
    print(f"Point square classes delta(P), delta(Q), delta(P+Q): {u}, {v}, {uv}")

    # Monomial exponent tuples correspond to (A, B, C, s, u, v).
    a_poly = poly_add(monomial(1, 0, 0, 0, 0, 0), monomial(0, 0, 0, 1, 2, 0))
    b_poly = poly_add(monomial(0, 1, 0, 0, 0, 0), monomial(0, 0, 0, 1, 1, 1))
    c_poly = poly_add(monomial(0, 0, 1, 0, 0, 0), monomial(0, 0, 0, 1, 0, 2))
    ac_poly = poly_mul(a_poly, c_poly)
    det_poly = poly_add(ac_poly, poly_mul(b_poly, b_poly), factor=-1)
    assert len(det_poly) == 5

    s_degrees = tuple(max(exp[3] for exp in p) for p in (ac_poly, det_poly))
    assert s_degrees == (2, 1)
    print(f"Residue s-degrees (D(AC), D(AC - B^2)): {s_degrees}")
    print("All CM denominator-degree assertions passed.")


if __name__ == "__main__":
    main()
