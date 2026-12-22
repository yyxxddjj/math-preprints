"""Independent finite-group verification of log-Gamma ranks and periodic L'(0) formulas.

Pure standard-library Python with exact integer arithmetic (no floating-point
transcendence claims; floating-point residuals at the end serve only as a
sign/index sanity check).

Checks performed for every modulus 2 <= q <= limit:
  1. Computes R(q), g(q), h(q), singleton-bad-prime counts, and the full-rank
     tests (B_{p} == 1 and A_{p,r} == 1) via two independent exact algorithms:
       - via_subgroups(q): quotient-group sizes + Mobius inclusion-exclusion
         (constructs no Dirichlet characters);
       - via_characters(q): explicit character enumeration via CRT cyclic
         discrete-log coordinates.
  2. Verifies the gcd-layer formula for 2 L'(0, 1_{m|n}) against the direct
     derivative log(m) - log(2*pi) of 2 m^{-s} zeta(s) for all divisors m | q
     (including the modulo-4 sanity check against the wrong s=1 weight).
  3. Checks the worked-example ranks at q = 2, 3, 14, 34, 55, 138, the exact
     integer inequality for gamma_1(2,5) - gamma_1(3,5) > 0, and low-precision
     sanity residuals for the explicit relations at q = 55 and q = 138.
"""
import argparse
import csv
import itertools
import math
from functools import lru_cache
from pathlib import Path


@lru_cache(None)
def prime_powers(n):
    result = []
    p = 2
    while p * p <= n:
        if n % p == 0:
            number = 1
            while n % p == 0:
                n //= p
                number *= p
            result.append((p, number))
        p += 1 if p == 2 else 2
    if n > 1:
        result.append((n, n))
    return tuple(result)


def phi(q):
    return math.prod(m - m // p for p, m in prime_powers(q))


def quotient_size(m, generators):
    """Compute |[U_m : <generators>]| by direct subgroup enumeration (no characters)."""
    if m == 1:
        return 1
    h = {1}
    for a in generators:
        assert math.gcd(a, m) == 1
        step = a % m
        cosets = set(h)
        while step not in h:
            cosets.update((step * x) % m for x in h)
            step = (step * a) % m
        h = cosets
    assert phi(m) % len(h) == 0
    return phi(m) // len(h)


def via_subgroups(q):
    """Compute good/odd-good/singleton counts via inclusion-exclusion on subgroups."""
    factors = dict(prime_powers(q))
    good, odd_good = 0, 0
    singleton = {p: 0 for p in factors}
    single_test, pair_test = True, True
    for size in range(1 + len(factors)):
        for primes in itertools.combinations(factors, size):
            m = q // math.prod(factors[p] for p in primes)
            all_chars = quotient_size(m, primes)
            even = quotient_size(m, primes + (-1,))
            odd = all_chars - even
            coefficient = (-1) ** size
            good += coefficient * all_chars
            odd_good += coefficient * odd
            for p in primes:
                singleton[p] -= coefficient * odd
            if size == 1:
                single_test &= even == 1
            if size == 2:
                pair_test &= all_chars == 1
    assert all(x >= 0 for x in singleton.values())
    r = 1 + good + sum(x > 0 for x in singleton.values())
    assert (r == phi(q)) == (single_test and pair_test)
    return r, good, odd_good, singleton, single_test, pair_test


@lru_cache(None)
def cyclic_factors(p, m):
    """Return cyclic-factor orders and discrete-log coordinates for U_m (m = p^e)."""
    if p == 2:
        if m == 2:
            return ()
        if m == 4:
            return ((2, {1: 0, 3: 1}),)
        sign, power = {}, {}
        a = 1
        for i in range(m // 4):
            for j, b in [(0, a), (1, (-a) % m)]:
                sign[b], power[b] = j, i
            a = (a * 5) % m
        assert len(power) == phi(m)
        return (2, sign), (m // 4, power)
    n = phi(m)
    for g in range(2, m):
        if g % p and all(pow(g, n // r, m) != 1 for r, _ in prime_powers(n)):
            logs = {}
            a = 1
            for i in range(n):
                logs[a] = i
                a = a * g % m
            assert len(logs) == n
            return ((n, logs),)
    raise ArithmeticError("No primitive root found")


def via_characters(q):
    """Enumerate all characters modulo q in the CRT dual basis using exact integer arithmetic."""
    factors = prime_powers(q)
    axes = [(p, m, n, coord) for p, m in factors
            for n, coord in cyclic_factors(p, m)]
    den = math.lcm(1, *(n for _, _, n, _ in axes))

    def vector(value):
        return tuple((den // n) * coord[value % m] if value % p else 0
                     for p, m, n, coord in axes)

    parity = vector(-1)
    at_prime = {p: vector(p) for p, _ in factors}
    indices = {p: [i for i, b in enumerate(axes) if b[0] == p] for p, _ in factors}

    def pairing(a, b):
        return sum(i * j for i, j in zip(a, b)) % den

    singleton = {p: 0 for p, _ in factors}
    good = odd_good = count = 0
    for char in itertools.product(*(range(n) for _, _, n, _ in axes)):
        count += 1
        is_odd = pairing(char, parity) != 0
        bad = [p for p in indices if all(char[i] == 0 for i in indices[p])
               and pairing(char, at_prime[p]) == 0]
        if not bad:
            assert any(char)
            good += 1
            odd_good += int(is_odd)
        elif is_odd and len(bad) == 1:
            singleton[bad[0]] += 1
    assert count == phi(q)
    return 1 + good + sum(x > 0 for x in singleton.values()), good, odd_good, singleton


def divisors(q):
    return sorted(math.prod(group) for group in itertools.product(*(
        [p ** j for j in range(1 + exponent(m, p))] for p, m in prime_powers(q))))


def exponent(n, p):
    power = 0
    while n % p == 0:
        n //= p
        power += 1
    return power


def check_layer_identity(q):
    """Check the gcd-layer formula for 2 L'(0, 1_{m|n}) against (2 m^{-s} zeta(s))'|_{s=0}."""
    from fractions import Fraction
    levels = divisors(q)
    primes = [p for p, _ in prime_powers(q)]

    def coefficients(value, at_one=False):
        row = [0] * (len(primes) + 1)
        for d in levels:
            # In this test F depends only on gcd(n, q), so only principal characters appear.
            c = value(q // d)
            if at_one:
                c *= Fraction(d, q)  # Intentional contrast with the erroneous s=1 weight
            if d == 1:
                row[0] -= c
                for j, p in enumerate(primes, 1):
                    row[j] += c * exponent(q, p)
            elif len(prime_powers(d)) == 1:
                p = prime_powers(d)[0][0]
                row[primes.index(p) + 1] -= c
        return row

    for m in levels:
        result = coefficients(lambda g: int(g % m == 0))
        assert result == [-1] + [exponent(m, p) for p in primes], (q, m, result)
    if q == 4:
        value = lambda g: {1: 1, 2: -1, 4: 0}[g]
        assert coefficients(value) == [0, 0]
        assert coefficients(value, True) == [0, Fraction(-1, 2)]
    return len(levels)


def residual_check():
    """Floating-point sign/index sanity check for the explicit relations at q=55 and q=138."""
    def check(q, coef):
        residual = math.fsum(coef(a) * math.lgamma(a / q)
                             for a in range(1, q) if math.gcd(a, q) == 1)
        assert abs(residual) < 1e-10
        return residual

    even55 = check(55, lambda a: 1 if a % 5 in (1, 4) else -1)
    odd55 = check(55, lambda a: (0, 1, -3, 3, -1)[a % 5])
    odd138 = check(138, lambda a: 1 if pow(a, 11, 23) == 1 else -1)
    return even55, odd55, odd138


def main():
    parser = argparse.ArgumentParser(
        description="Verify log-Gamma ranks and periodic L'(0) layer formulas by exact integer arithmetic."
    )
    parser.add_argument("--limit", type=int, default=1000)
    parser.add_argument("--csv", type=Path)
    args = parser.parse_args()
    assert args.limit >= 2
    rows = []
    checks = 0
    for q in range(2, args.limit + 1):
        checks += check_layer_identity(q)
        subgroup = via_subgroups(q)
        character = via_characters(q)
        assert subgroup[:4] == character, (q, subgroup, character)
        r, g, h, s, a, b = subgroup
        t = sum(x > 0 for x in s.values())
        w = len(s)
        rows.append((q, phi(q), g, h, t, r, 1 + h, r - 1 + int(w == 1),
                     phi(q) + w, int(a), int(b)))
    for q, r in [(2, 1), (3, 2), (14, 6), (34, 15), (55, 38), (138, 43)]:
        assert via_subgroups(q)[0] == r, (q, r, via_subgroups(q))
    print(f"Moduli 2..{args.limit}: subgroup and character algorithms agree identically.")
    print("Divisor-indicator L'(0) layer checks:", checks)
    print("Total moduli:", len(rows), "Full rank:", sum(a[1] == a[5] for a in rows))
    print("First 12 rank-dropping moduli (q, phi, R):",
          [(a[0], a[1], a[5]) for a in rows if a[1] != a[5]][:12])
    print("Moduli passing all single-prime tests but failing a pair test:",
          [a[0] for a in rows if a[-2] and not a[-1]][:15])
    assert 2 ** 1092 * 7 ** 312 * 12 ** 182 > 3 ** 728 * 8 ** 273 * 13 ** 168
    print("Exact integer inequality for gamma_1(2,5) - gamma_1(3,5) > 0: passed")
    print("Floating-point sanity residuals (q=55 even, q=55 odd, q=138 odd):", residual_check())
    if args.csv:
        with args.csv.open("w", encoding="utf-8", newline="") as handle:
            writer = csv.writer(handle, lineterminator="\n")
            writer.writerow((
                "q", "phi", "good", "good_odd", "singleton_primes", "log_gamma_rank",
                "gamma_weight_rank", "Lprime0_unit_rank", "Lprime0_all_rank",
                "single_prime_test", "prime_pair_test",
            ))
            writer.writerows(rows)


if __name__ == "__main__":
    main()
