"""Kummer surface of y^2=x^3-x and y^2=x^3+1 over F_p for 5<=p<=5000.

Run with standard Python 3.10 or later. This finite test uses the
decomposition of H^2 of the Kummer surface, the Newton slope criterion
at degree-one primes and the Tate theorem for K3 surfaces over finite
fields. It checks examples, not the limiting frequencies.
"""

from collections import Counter
from fractions import Fraction
from math import isqrt


def primes(bound):
    for p in range(5, bound + 1):
        if all(p % d for d in range(2, isqrt(p) + 1)):
            yield p


def trace_and_two_torsion(p):
    # Add the point at infinity in each count.
    roots = [0] * p
    for y in range(p):
        roots[y * y % p] += 1
    polys = ([(x**3 - x) % p for x in range(p)], [(x**3 + 1) % p for x in range(p)])
    return [(p - sum(roots[r] for r in poly), 1 + poly.count(0)) for poly in polys]


def divide(f, g):
    # Coefficients in descending order. The divisor g is monic.
    if len(f) < len(g):
        return None
    rem = list(f)
    quot = []
    for i in range(len(f) - len(g) + 1):
        z = rem[i]
        quot.append(z)
        for j, t in enumerate(g):
            rem[i + j] -= z * t
    return None if any(rem) else quot


def geometric_picard(poly):
    # All cyclotomic polynomials of degree <=4. The other 18
    # dimensions already come from geometric divisor classes.
    factors = (
        (1, -1),
        (1, 1),
        (1, 1, 1),
        (1, 0, 1),
        (1, -1, 1),
        (1, 1, 1, 1, 1),
        (1, 0, 0, 0, 1),
        (1, -1, 1, -1, 1),
        (1, 0, -1, 0, 1),
    )
    for g in factors:
        while (q := divide(poly, g)) is not None:
            poly = q
    return 22 - (len(poly) - 1)


def main():
    pattern = {
        1: (1, 18, None),
        5: (2, 18, 10),
        7: (2, 18, 18),
        11: ("infinite", 22, 10),
    }
    counts = Counter()
    for p in primes(5000):
        (a, v), (b, w) = trace_and_two_torsion(p)
        # p times the monic characteristic polynomial on the tensor
        # of the two first cohomologies normalized by p.
        poly = [p, -a * b, a * a + b * b - 2 * p, -a * b, p]
        height = next((j for j, z in enumerate(poly) if z % p), "infinite")
        pic = geometric_picard(poly)
        # Count orbits stable under Frobenius. There are p extra
        # points on each exceptional line over a rational singular point.
        plus = (p + 1 - a) * (p + 1 - b)
        minus = (p + 1 + a) * (p + 1 + b)
        assert (plus + minus) % 2 == 0
        points = (plus + minus) // 2 + p * v * w
        trace = Fraction(points - 1 - p * p, p)
        assert trace == 2 + v * w + Fraction(a * b, p)
        expected_h, expected_r, expected_t = pattern[p % 12]
        assert (height, pic) == (expected_h, expected_r), (p, a, b, poly)
        if expected_t is not None:
            assert trace == expected_t
        else:
            assert abs(trace - 18) <= 4 and trace.denominator == p
        if not counts[p % 12]:
            print(f"p={p:2}  points={points}  h={height}  rho={pic}  trace={trace}")
        counts[p % 12] += 1
    print("Counts by residue class modulo 12", dict(sorted(counts.items())))
    assert sum(counts.values()) == 667


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Run without the -O option to enable exact checks.")
    main()
