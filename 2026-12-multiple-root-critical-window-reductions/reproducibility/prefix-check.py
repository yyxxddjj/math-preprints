"""Verify the exact first negative indices of the norm-7 order-6 integer family
u_n(K) = 14^n [K n (1 - Re(rho^n)) - Im(rho^n) / sqrt(3)], rho = (11 + 5i sqrt(3))/14.
Uses pure integer arithmetic accelerated by python-flint (tested with 0.9.0).
The angle alpha = atan(sqrt(3)/5)/pi is enclosed via alternating arctan series and
Machin's formula; continued-fraction partial quotients are certified globally via the
cylinder interval of the 2x2 convergent matrix. Output uses p_0/q_0 = 0/1 and covers
all even indices up to j = 764710 (finite certificate only; makes no claim beyond q_764710).
"""
import sys
from flint import fmpz as Z

LAST = 764710
BITS = 2680000
D = Z(1) << BITS
B = D << 36
SCALE = 10**16
PILO = 54413980927026535
PIHI = PILO + 1


def scaled_series(u, v, rate):
    """Return floor(B * atan(sqrt(u/v)) / sqrt(u/v)) from a truncated alternating series.
    Consecutive term ratio is -u(2i+1)/(v(2i+3)); remainder * B has magnitude < 1.
    """
    assert (u << rate) < v

    def split(i, j):
        if j == i + 1:
            den = Z(v) * (2 * i + 3)
            return -Z(u) * (2 * i + 1), den, den
        mid = (i + j) // 2
        a, b, c = split(i, mid)
        d, e, f = split(mid, j)
        return a * d, b * e, c * e + a * f

    _, b, c = split(0, B.bit_length() // rate + 1)
    return (B * c) // b


def enclose():
    # Machin's identity: pi = 16 atan(1/5) - 4 atan(1/239).
    x = scaled_series(1, 25, 4)
    y = scaled_series(1, 239**2, 15)
    z = scaled_series(3, 25, 3)
    w = (3 * B * B).isqrt()
    assert w * w <= 3 * B * B < (w + 1) ** 2
    # Rational lower/upper endpoints for pi with common denominator R.
    R = 5 * 239 * B
    lo = 16 * 239 * (x - 1) - 4 * 5 * (y + 2)
    hi = 16 * 239 * (x + 2) - 4 * 5 * (y - 1)
    assert lo > 0 and PILO * B * R < SCALE * w * lo < SCALE * (w + 1) * hi < PIHI * B * R
    # Certify atan(sqrt(3)/5)/pi in (A/D, (A+1)/D).
    A = D * w * (z - 1) * R // (5 * B * B * hi)
    assert D * (w + 1) * (z + 2) * R < (A + 1) * (5 * B * B * lo)
    return A


def matrix(a, b, c, d, e, f, g, h):
    return (a * e + b * g, a * f + b * h, c * e + d * g, c * f + d * h)


def quotient_product(digits, left, right):
    """Binary product of [[0,1],[1,k]] to reconstruct all required convergents exactly."""
    if right - left < 96:
        a, b, c, d = 1, 0, 0, 1
        for k in digits[left:right]:
            a, b, c, d = b, a + k * b, d, c + k * d
        return tuple(Z(t) for t in (a, b, c, d))
    m = (left + right) // 2
    return matrix(*quotient_product(digits, left, m), *quotient_product(digits, m, right))


def partial_quotients(A):
    # Guess partial quotients from high words, then certify the full open cylinder globally.
    x, y = D, A
    digits = []
    while len(digits) < LAST:
        shift = x.bit_length() - 8192
        assert shift > 0
        u, v = int(x >> shift), int(y >> shift)
        prev = len(digits)
        while v.bit_length() > 5200 and len(digits) < LAST:
            k, r = divmod(u, v)
            assert k >= 1
            digits.append(k)
            u, v = v, r
        assert len(digits) > prev
        a, b, c, d = quotient_product(digits, prev, len(digits))
        x, y = abs(a * x - c * y), abs(d * y - b * x)
        assert x > y > 0
    # For even LAST, the matrix columns give consecutive convergents a/c and p/q.
    a, p, c, q = quotient_product(digits, 0, LAST)
    assert a * q - c * p == 1 and 0 < c < q
    # Certify both endpoints A/D and (A+1)/D lie strictly inside (p/q, (a+p)/(c+q)).
    assert p * D < A * q and (A + 1) * (c + q) < (a + p) * D
    return digits


def scan(A, digits):
    state = (Z(1), Z(0), Z(0), Z(1))
    hit = 0
    last = 0
    # Prune even indices i < LAST whose upper bound (a_{i+1}+2)/(pi*sqrt(3)) <= hit + 1.
    print("K_min,K_max,index,q_binary_digits,q_mod_1000000007")
    for i in range(0, LAST + 1, 2):
        if i < LAST and (digits[i] + 2) * SCALE <= (hit + 1) * PILO:
            continue
        state = matrix(*state, *quotient_product(digits, last, i))
        last = i
        _, p, _, q = state
        if i == 0:
            threshold = 1  # tan(pi * alpha) = sqrt(3)/5, exact threshold T_0 = 5/3.
        else:
            # 0 < q*alpha - p < 1/q implies cos(pi*(q*alpha - p)) > 1 - 8/q^2.
            lo = q * (q * A - D * p)
            hi = lo + q * q
            assert 0 < lo < hi < D
            M = min(q * q, Z(10) ** 18)
            floorlo = (D * SCALE * (M - 8)) // (PIHI * hi * M)
            floorhi = (D * SCALE) // (PILO * lo)
            assert floorlo == floorhi
            threshold = int(floorlo)
        if threshold > hit:
            print(f"{hit+1},{threshold},{i},{q.bit_length()},{q%1000000007}")
            hit = threshold
        if i in (562646, 764710):
            print(
                f"cert j={i}: 1e18 * q * Delta in [{lo * 10**18 // D}, {(hi * 10**18 + D - 1) // D}]",
                file=sys.stderr,
            )
    assert hit == 2101917


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Assertions must be enabled (do not run with python -O)")
    A = enclose()
    scan(A, partial_quotients(A))
