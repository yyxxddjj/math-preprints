#!/usr/bin/env python3
"""
Independent standard-library arithmetic checks for the numerical examples
(conductors 53 and 89 on GL_3/Q, weight lambda = 0) discussed in Section 7.
"""

from fractions import Fraction
import itertools


def quad_mul(a, b, c1, c0):
    """Multiply two elements x = (x0, x1) = x0 + x1*w in Q[w]/(w^2 + c1*w + c0)."""
    a0, a1 = a
    b0, b1 = b
    # w^2 = -c1*w - c0
    r0 = a0 * b0 - c0 * a1 * b1
    r1 = a0 * b1 + a1 * b0 - c1 * a1 * b1
    return (r0, r1)


def quad_add(a, b):
    return (a[0] + b[0], a[1] + b[1])


def quad_sub(a, b):
    return (a[0] - b[0], a[1] - b[1])


def quad_scale(s, a):
    return (s * a[0], s * a[1])


def cubic_discriminant_quad(b, c, d, c1, c0):
    """Discriminant of Y^3 + b*Y^2 + c*Y + d over Q[w]/(w^2 + c1*w + c0).
    Formula: b^2 c^2 - 4 c^3 - 4 b^3 d - 27 d^2 + 18 b c d.
    """
    mul = lambda x, y: quad_mul(x, y, c1, c0)
    b2 = mul(b, b)
    b3 = mul(b2, b)
    c2 = mul(c, c)
    c3 = mul(c2, c)
    d2 = mul(d, d)
    t1 = mul(b2, c2)
    t2 = quad_scale(-4, c3)
    t3 = quad_scale(-4, mul(b3, d))
    t4 = quad_scale(-27, d2)
    t5 = quad_scale(18, mul(mul(b, c), d))
    res = quad_add(quad_add(quad_add(quad_add(t1, t2), t3), t4), t5)
    return res


def v_p(n, p):
    """p-adic valuation of a nonzero integer n."""
    assert n != 0
    v = 0
    n = abs(n)
    while n % p == 0:
        n //= p
        v += 1
    return v


def newton_slopes(vals):
    """Given valuations [v(c_0), v(c_1), ..., v(c_n)] of a degree-n polynomial
    sum c_j Y^j, return the sorted list of root valuations (slopes of lower convex hull).
    """
    n = len(vals) - 1
    hull = [0]
    while hull[-1] < n:
        i = hull[-1]
        best_j = None
        best_slope = None
        for j in range(i + 1, n + 1):
            if vals[j] is None:
                continue
            slope = Fraction(vals[j] - vals[i], j - i)
            if best_slope is None or slope <= best_slope:
                best_slope = slope
                best_j = j
        hull.append(best_j)
    slopes = []
    for k in range(len(hull) - 1):
        i, j = hull[k], hull[k + 1]
        # Root valuation = -(slope of lower convex hull of (j, v(c_j)))
        root_val = Fraction(vals[i] - vals[j], j - i)
        slopes.extend([root_val] * (j - i))
    return sorted(slopes)


def check_conductor_53():
    print("=== Checking Conductor 53, p = 3 ===")
    # Field Q(w) with w^2 - w + 3 = 0 => c1 = -1, c0 = 3.
    # Conjugate of w is 1 - w.
    c1, c0 = -1, 3
    a3 = (Fraction(-2), Fraction(2))        # 2(w - 1) = -2 + 2w
    a3_bar = (Fraction(0), Fraction(-2))    # 2((1 - w) - 1) = -2w
    norm_a3 = quad_mul(a3, a3_bar, c1, c0)
    assert norm_a3 == (Fraction(12), Fraction(0)), f"Unexpected norm: {norm_a3}"

    # Frobenius polynomial P(Y) = Y^3 - a3 Y^2 + 3 a3_bar Y - 27
    b = quad_scale(-1, a3)
    c = quad_scale(3, a3_bar)
    d = (Fraction(-27), Fraction(0))
    disc = cubic_discriminant_quad(b, c, d, c1, c0)
    assert disc == (Fraction(-7803), Fraction(0)), f"Unexpected disc: {disc}"
    assert -7803 == -(3**3) * (17**2)

    # Satake polynomial S(Z) = P(3Z) / 27 = Z^3 - (a3/3) Z^2 + (a3_bar/3) Z - 1
    e1 = quad_scale(Fraction(1, 3), a3)       # (2/3)(w - 1)
    e2 = quad_scale(Fraction(1, 3), a3_bar)   # -(2/3) w
    # Check purity relation e2 = conj(e1): conj(x0 + x1 w) = (x0 + x1) - x1 w
    e1_conj = (e1[0] + e1[1], -e1[1])
    assert e2 == e1_conj, f"Purity mismatch: e2={e2}, conj(e1)={e1_conj}"

    # Verify that the printed linear coefficient -w/3 in HT violates purity:
    printed_e2 = (Fraction(0), Fraction(-1, 3))
    assert printed_e2 != e1_conj

    # Two 3-adic embeddings of Q(w):
    # Embedding 1: v_3(w) = 1, v_3(w - 1) = 0 -> v_3(a3) = 0, v_3(a3_bar) = 1
    # Embedding 2: v_3(w) = 0, v_3(w - 1) = 1 -> v_3(a3) = 1, v_3(a3_bar) = 0
    for label, (va, vabar), expected_slopes in [
        ("Embedding 1 (v_3(w)=1, v_3(w-1)=0)", (0, 1), [Fraction(0), Fraction(3, 2), Fraction(3, 2)]),
        ("Embedding 2 (v_3(w)=0, v_3(w-1)=1)", (1, 0), [Fraction(1, 2), Fraction(1, 2), Fraction(2)]),
    ]:
        # Valuations of coeffs of Y^0, Y^1, Y^2, Y^3 in P(Y):
        vals = [3, 1 + vabar, va, 0]
        slopes = newton_slopes(vals)
        assert slopes == expected_slopes, f"{label}: got {slopes}, expected {expected_slopes}"
        # Count small-slope refinements for weight (0,0,0), s = (0,1,2):
        # i=1: v(alpha_1) < 1;  i=2: v(alpha_1) + v(alpha_2) < 2.
        small = []
        for perm in itertools.permutations([0, 1, 2]):
            v1, v2, v3 = slopes[perm[0]], slopes[perm[1]], slopes[perm[2]]
            if v1 < 1 and v1 + v2 < 2:
                small.append((v1, v2, v3))
                # Also verify non-ordinary (ordinary requires slopes (0, 1, 2))
                assert (v1, v2, v3) != (0, 1, 2)
        assert len(small) == 2, f"{label}: expected 2 small-slope refinements, got {len(small)}"
        print(f"  {label}: valuations={vals}, slopes={[str(x) for x in slopes]}, small-slope count={len(small)} (all non-ordinary)")

    print("  Conductor 53 checks PASSED (disc = -7803 = -3^3 * 17^2, corrected linear coeff = -2w/3).")


def check_conductor_89():
    print("=== Checking Conductor 89, primes p = 2..19 ===")
    # Field Q(i), i^2 + 1 = 0 => c1 = 0, c0 = 1.
    c1, c0 = 0, 1
    table = [
        (2, (-1, -2)),
        (3, (-1, -1)),
        (5, (2, 2)),
        (7, (-7, -14)),
        (11, (-3, 10)),
        (13, (-1, 4)),
        (17, (-6, -8)),
        (19, (11, 1)),
    ]
    for p, (re_a, im_a) in table:
        ap = (Fraction(re_a), Fraction(im_a))
        ap_bar = (Fraction(re_a), Fraction(-im_a))
        norm = re_a * re_a + im_a * im_a
        # P(Y) = Y^3 - ap Y^2 + p ap_bar Y - p^3
        disc = cubic_discriminant_quad(
            quad_scale(-1, ap),
            quad_scale(p, ap_bar),
            (Fraction(-(p**3)), Fraction(0)),
            c1, c0
        )
        if p == 7:
            assert disc == (Fraction(0), Fraction(0)), f"Expected zero disc at p=7, got {disc}"
            # Check Satake polynomial S(Z) = (Z + 1)(Z + i)^2 = Z^3 + (1+2i)Z^2 + (-1+2i)Z - 1
            # Indeed -a_7/7 = 1 + 2i, bar(a_7)/7 = -1 + 2i.
            assert quad_scale(Fraction(-1, 7), ap) == (Fraction(1), Fraction(2))
            assert quad_scale(Fraction(1, 7), ap_bar) == (Fraction(-1), Fraction(2))
            print(f"  p= 7: |a_p|^2={norm}, disc=0 (repeated Satake root -i; excluded)")
        else:
            assert norm % p != 0, f"Expected p-unit norm at p={p}, got {norm}"
            assert disc != (Fraction(0), Fraction(0)), f"Unexpected zero disc at p={p}"
            # Since a_p * bar(a_p) is a p-adic unit, both v_p(a_p) = 0 and v_p(bar(a_p)) = 0
            # at every prime above p in Z[i].
            vals = [3, 1, 0, 0]
            slopes = newton_slopes(vals)
            assert slopes == [Fraction(0), Fraction(1), Fraction(2)]
            small = [
                (slopes[perm[0]], slopes[perm[1]], slopes[perm[2]])
                for perm in itertools.permutations([0, 1, 2])
                if slopes[perm[0]] < 1 and slopes[perm[0]] + slopes[perm[1]] < 2
            ]
            assert small == [(Fraction(0), Fraction(1), Fraction(2))]
            print(f"  p={p:2d}: |a_p|^2={norm:3d} (p-unit), disc!=0, slopes=[0,1,2], unique ordinary small-slope refinement")

    print("  Conductor 89 checks PASSED.")


if __name__ == "__main__":
    check_conductor_53()
    check_conductor_89()
    print("ALL CHECKS PASSED.")
