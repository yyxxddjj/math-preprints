"""Independent high-precision & exact p-adic verification of:
1. Guillera's 1/pi^2 formula: sum b_n (252n^2+63n+5)/(-24^4)^n = 48/pi^2;
2. Prime-power supercongruences v_p(S(m p^r) - p^2 S(m p^{r-1})) >= 5r + 5 v_p(m) + v_p(b_m)
   and v_p(S(p^r)) = 2r across primes 5 <= p <= 101 and higher powers r <= 3;
3. Direct endpoint values J_p(N) = -(S(pN) - p^2 S(N)) / (N^5 b_N (-24^4)^{-N}) in p^5 Z_p.

Uses only Python's standard library (fractions, math, decimal).
"""
from decimal import Decimal, getcontext
from fractions import Fraction as F
from math import factorial


def v_p(x, p):
    """Exact p-adic valuation of an integer or Fraction."""
    if x == 0:
        return float("inf")
    if isinstance(x, F):
        return v_p(x.numerator, p) - v_p(x.denominator, p)
    x = abs(x)
    v = 0
    while x % p == 0:
        x //= p
        v += 1
    return v


def b_n(n):
    return factorial(3 * n) * factorial(4 * n) // (factorial(n) ** 7)


def H(n):
    return 252 * n * n + 63 * n + 5


def decimal_pi(prec_digits=120):
    """Compute pi to prec_digits decimal digits via Machin's formula."""
    getcontext().prec = prec_digits + 20

    def arctan_inv(a):
        a_dec = Decimal(a)
        a2 = a_dec * a_dec
        term = Decimal(1) / a_dec
        total = term
        k = 1
        while True:
            term = -term / a2
            add = term / Decimal(2 * k + 1)
            if add == 0:
                break
            total += add
            k += 1
        return total

    return Decimal(16) * arctan_inv(5) - Decimal(4) * arctan_inv(239)


def compute_S_list(N_max, p, prec):
    """Compute S(N) mod p^prec for N = 0, 1, ..., N_max using exact p-adic arithmetic."""
    mod = p**prec
    inv_base = pow(-(24**4) % mod, -1, mod)  # valid for p >= 5
    S = [0] * (N_max + 1)
    # Incremental recurrence for b_n:
    # b_{n+1} / b_n = (3n+1)(3n+2)(3n+3)(4n+1)(4n+2)(4n+3)(4n+4) / (n+1)^7
    #               = 24 * (3n+1)(3n+2)(4n+1)(2n+1)(4n+3) / (n+1)^5
    # Track (v_p(b_n), unit part of b_n mod p^prec) to avoid dividing by p.
    val_b = 0
    unit_b = 1
    pow_base = 1
    acc = 0
    for n in range(N_max):
        if val_b < prec:
            term = (unit_b * pow(p, val_b, mod) * pow_base * H(n)) % mod
            acc = (acc + term) % mod
        S[n + 1] = acc
        num = 24 * (3 * n + 1) * (3 * n + 2) * (4 * n + 1) * (2 * n + 1) * (4 * n + 3)
        den = (n + 1) ** 5
        vn = 0
        while num % p == 0:
            num //= p
            vn += 1
        vd = 0
        while den % p == 0:
            den //= p
            vd += 1
        val_b += vn - vd
        unit_b = (unit_b * (num % mod) * pow(den % mod, -1, mod)) % mod
        pow_base = (pow_base * inv_base) % mod
    return S


def main():
    print("=== 1. HIGH-PRECISION CHECK OF GUILLERA'S 1/pi^2 FORMULA (100+ digits) ===")
    pi_dec = decimal_pi(120)
    base = Decimal(-(24**4))
    total = Decimal(0)
    pow_b = Decimal(1)
    for n in range(60):
        total += Decimal(b_n(n) * H(n)) / pow_b
        pow_b *= base
    target = Decimal(48) / (pi_dec * pi_dec)
    diff = abs(total - target)
    print(f"Partial sum (60 terms) diff from 48/pi^2: {diff:.10e}")
    assert diff < Decimal("1e-95")
    print("Guillera's 1/pi^2 formula agrees to > 95 decimal digits.")

    print("\n=== 2. DIRECT SUPERCONGRUENCE VERIFICATION: S(m*p^r) - p^2 S(m*p^{r-1}) ===")
    primes_r1 = [
        5, 7, 11, 13, 17, 19, 23, 29, 31, 37, 41, 43,
        47, 53, 59, 61, 67, 71, 73, 79, 83, 89, 97, 101,
    ]
    print("\n[A] Checking r=1, m=1..6 for primes 5..101 (comparing v_p(S(mp)-p^2 S(m)) vs 5 + 5v_p(m) + v_p(b_m)):")
    for p in primes_r1:
        prec = 14
        mod = p**prec
        S = compute_S_list(6 * p, p, prec)
        min_excess = 999
        v_Sp = v_p(S[p], p)
        assert v_Sp == (3 if p == 5 else 2), f"Unexpected v_p(S(p))={v_Sp} for p={p}"
        for m in range(1, 7):
            diff_mod = (S[m * p] - (p * p * S[m]) % mod) % mod
            v_diff = prec if diff_mod == 0 else v_p(diff_mod, p)
            req = 5 + 5 * v_p(m, p) + v_p(b_n(m), p)
            excess = v_diff - req
            if excess < min_excess:
                min_excess = excess
        assert min_excess >= 0
        print(f"  p={p:3d}: v_p(S(p))={v_Sp}, min_excess over m=1..6 is {min_excess:+d} -> PASS")

    print("\n[B] Checking higher powers r=2, 3 (including p | m and p not| m):")
    tests_higher = [
        (5, 3, 5),
        (7, 3, 4),
        (11, 3, 3),
        (13, 2, 15),
        (17, 2, 18),
        (19, 2, 5),
        (23, 2, 4),
        (29, 2, 3),
        (31, 2, 3),
        (37, 2, 2),
    ]
    for p, max_r, max_m in tests_higher:
        N_max = max_m * (p**max_r)
        prec = 5 * max_r + 12
        mod = p**prec
        S = compute_S_list(N_max, p, prec)
        for r in range(1, max_r + 1):
            v_pr = v_p(S[p**r], p) if S[p**r] != 0 else prec
            expected_val = 2 * r + 1 if p == 5 else 2 * r
            assert v_pr == expected_val, f"p={p}, r={r}: v_p(S(p^r))={v_pr} != {expected_val}"
            for m in range(1, max_m + 1):
                N1 = m * (p**r)
                N0 = m * (p ** (r - 1))
                diff_mod = (S[N1] - (p * p * S[N0]) % mod) % mod
                v_diff = prec if diff_mod == 0 else v_p(diff_mod, p)
                req = 5 * r + 5 * v_p(m, p) + v_p(b_n(m), p)
                assert v_diff >= req, f"FAIL(p={p}, m={m}, r={r}: {v_diff} < {req})"
        print(
            f"  p={p:2d}, r<= {max_r}, m<= {max_m:2d} (N_max={N_max:4d}): ALL PASS "
            f"| v_p(S(p^{max_r}))={v_p(S[p**max_r], p)}"
        )

    print("\n[C] Checking exact endpoint function J_p(N) = -(S(pN) - p^2 S(N)) / (N^5 b_N (-24^4)^{-N}) mod p^k:")
    for p in [5, 7, 11, 13, 17]:
        prec = 14
        mod = p**prec
        N_max = (2 * p + 3) * p
        S = compute_S_list(N_max, p, prec)
        Jp = {}
        for N in range(1, 2 * p + 3):
            diff_mod = (S[p * N] - (p * p * S[N]) % mod) % mod
            bn = b_n(N)
            v_denom = 5 * v_p(N, p) + v_p(bn, p)
            v_num = prec if diff_mod == 0 else v_p(diff_mod, p)
            assert v_num >= v_denom + 5, f"p={p}, N={N}: v_num={v_num} < {v_denom+5}"
            denom_int = (N**5) * bn
            unit_den = (denom_int // (p**v_denom)) % mod
            val_j = (
                (-diff_mod // (p**v_denom))
                * pow(unit_den, -1, mod)
                * pow(-(24**4) % mod, N, mod)
            ) % (p ** (prec - v_denom))
            Jp[N] = (val_j, prec - v_denom)
        diffs_p = []
        for N in range(1, p + 3):
            if N + p in Jp:
                m_prec = min(Jp[N][1], Jp[N + p][1])
                d = (Jp[N + p][0] - Jp[N][0]) % (p**m_prec)
                diffs_p.append(m_prec if d == 0 else v_p(d, p))
        j1_over_p5 = (Jp[1][0] // (p**5)) % p
        print(
            f"  p={p:2d}: J_p(N) in p^5 Z_p for all N<= {2*p+2}; "
            f"min v_p(J_p(N+p)-J_p(N)) = {min(diffs_p)}; J_p(1)/p^5 mod p = {j1_over_p5}"
        )


if __name__ == "__main__":
    main()
