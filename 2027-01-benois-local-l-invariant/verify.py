"""Independent zero-dependency Python 3 verification script for:
  "Vanishing of Benois's Local L-Invariant and Crystalline Subquotients of
   Semistable Representations" (Kun He and Wenjie Jian).

Uses only the Python 3 standard library. Verifies:
  1. Mod-7 Tate curve logarithm congruences and high-precision 7-adic checks
     (q mod 7^9, log_7(-q/7) mod 7^8, Z = log_7(q)/7 and Lagrangian
     orthogonality mod 7^7) for both the product threefold A_* and the cubic
     Weil restriction A_0 = Res_{F/Q} E_u (including disc(x^3 - x + 7) = -1319).
  2. High-precision 7-adic Tate logarithm separation for the real quadratic
     adjoint example F = Q(sqrt(2)), u = 1 + 7*sqrt(2).
  3. Point counts on y^2 = x^7 - x + 1 over F_{3^j} and y^2 = x^7 - x^3 + 1
     over F_{5^j} (j = 1, 2, 3), Frobenius polynomials P_3, P_5, irreducibility
     of Q_3, Q_5, auxiliary prime factorizations at a = 53, 47, exact
     discriminants of P_3, P_5, and gcd(disc P_3, disc P_5) = 1.
"""

from itertools import product
from math import gcd, isqrt


# ---------------------------------------------------------------------------
# 1. Exact finite-field point counting and Sylvester resultant discriminant
# ---------------------------------------------------------------------------

def count_points(p, n, f):
    """Count projective points on y^2 = f(x) over F_{p^n} (odd degree f)."""
    tuples = list(product(range(p), repeat=n))

    def scalar(c):
        return (c % p,) + (0,) * (n - 1)

    if n > 1:
        # Find a monic irreducible polynomial x^n - sum rel[i] x^i over F_p.
        # For n = 2 or 3, having no roots in F_p is equivalent to irreducibility.
        rel = next(
            a for a in tuples
            if all((z**n - sum(c * z**i for i, c in enumerate(a))) % p
                   for z in range(p))
        )

    def mul(x, y):
        w = [0] * (2 * n - 1)
        for i, a in enumerate(x):
            for j, b in enumerate(y):
                w[i + j] += a * b
        for k in range(len(w) - 1, n - 1, -1):
            for i in range(n):
                w[k - n + i] += w[k] * rel[i]
        return tuple(v % p for v in w[:n])

    def eval_f(x):
        value = scalar(0)
        for c in reversed(f):
            value = mul(value, x)
            value = ((value[0] + c) % p,) + value[1:]
        return value

    squares = {}
    for x in tuples:
        sq = mul(x, x)
        squares[sq] = squares.get(sq, 0) + 1
    return 1 + sum(squares.get(eval_f(x), 0) for x in tuples)


def determinant(rows):
    """Exact integer determinant via fraction-free Bareiss elimination."""
    a = [r.copy() for r in rows]
    sign, last = 1, 1
    for i in range(len(a) - 1):
        k = next((h for h in range(i, len(a)) if a[h][i]), None)
        if k is None:
            return 0
        if k != i:
            a[k], a[i] = a[i], a[k]
            sign = -sign
        for r in range(i + 1, len(a)):
            for j in range(i + 1, len(a)):
                v = a[i][i] * a[r][j] - a[r][i] * a[i][j]
                a[r][j], rem = divmod(v, last)
                assert rem == 0
            a[r][i] = 0
        last = a[i][i]
    return sign * a[-1][-1]


def disc(P):
    """Discriminant of a monic polynomial P given from lowest to highest degree."""
    d = len(P) - 1
    R = P[::-1]
    assert R[0] == 1
    S = [(d - i) * c for i, c in enumerate(R[:-1])]
    A = [[0] * i + R + [0] * (d - 2 - i) for i in range(d - 1)]
    A += [[0] * i + S + [0] * (d - 1 - i) for i in range(d)]
    return (-1) ** (d * (d - 1) // 2) * determinant(A)


def check_reduction(p, f, aux, expected_N, expected_s, expected_P, expected_disc):
    assert disc(f) % p != 0
    N = [count_points(p, n, f) for n in (1, 2, 3)]
    assert N == expected_N
    s1, s2, s3 = [p**i + 1 - v for i, v in enumerate(N, 1)]
    assert [s1, s2, s3] == expected_s
    a = -s1
    b = (a * a - s2) // 2
    d = -(s3 + a * s2 + b * s1) // 3
    assert 2 * b + a * s1 + s2 == 0 and 3 * d + b * s1 + a * s2 + s3 == 0
    P = [p**3, p * p * a, p * b, d, b, a, 1]
    assert P == expected_P
    qa, qb, qc = a, b - 3 * p, d - 2 * p * a
    Q_coeffs = [qc, qb, qa, 1]
    Q = lambda x: x**3 + qa * x**2 + qb * x + qc
    assert all(Q(x) != 0 for x in range(-abs(qc), abs(qc) + 1))
    assert all(aux % i != 0 for i in range(2, isqrt(aux) + 1))
    roots = [x for x in range(aux) if Q(x) % aux == 0]
    eps = [pow(x * x - 4 * p, (aux - 1) // 2, aux) for x in roots]
    assert len(roots) == 3 and sorted(eps) == [1, 1, aux - 1]
    val = disc(P)
    # Also verify the resultant identity disc(P) = p^6 * disc(Q)^2 * Q(2*sqrt(p)) * Q(-2*sqrt(p))
    # where Q(2*sqrt(p)) * Q(-2*sqrt(p)) = (4*p*qa + qc)^2 - 4*p*(4*p + qb)^2.
    dQ = disc(Q_coeffs)
    R_val = (4 * p * qa + qc) ** 2 - 4 * p * (4 * p + qb) ** 2
    assert val == (p**6) * (dQ**2) * R_val
    assert val == expected_disc and val % aux != 0
    print(f"prime {p}: counts={N}, s={[s1, s2, s3]}, P(low..high)={P}, disc={val} (dQ={dQ}, R={R_val})")
    print(f"  aux prime {aux}: Q-roots={roots}, Legendre symbols={[1 if e == 1 else -1 for e in eps]}")
    return val


# ---------------------------------------------------------------------------
# 2. High-precision 7-adic Tate parameter and Lagrangian checks
# ---------------------------------------------------------------------------

def j_inv_from_q(q, p, prec):
    """Compute j(q)^{-1} = Delta(q) / E_4(q)^3 mod p^prec for p | q."""
    m = p**prec
    delta = q % m
    qn = q % m
    for n in range(1, prec + 1):
        delta = (delta * pow((1 - qn) % m, 24, m)) % m
        qn = (qn * q) % m
    e4 = 1
    qn = q % m
    for n in range(1, prec + 1):
        sig3 = sum(d**3 for d in range(1, n + 1) if n % d == 0)
        e4 = (e4 + 240 * sig3 * qn) % m
        qn = (qn * q) % m
    return (delta * pow(pow(e4, 3, m), -1, m)) % m


def solve_tate_q(j_inv_target, p=7, prec=9):
    """Solve j(q)^{-1} = j_inv_target mod p^prec by Hensel digit lifting."""
    q = j_inv_target % (p * p)
    for k in range(2, prec):
        mk = p ** (k + 1)
        diff = (j_inv_target - j_inv_from_q(q, p, k + 1)) % mk
        assert diff % (p**k) == 0
        q = (q + diff) % mk
    assert j_inv_from_q(q, p, prec) == j_inv_target % (p**prec)
    return q


def log_p_one_unit(v, p=7, prec=8):
    """Compute log_p(v) mod p^prec for odd prime p and v == 1 (mod p)."""
    assert p >= 3
    m = p**prec
    t = (1 - v) % m
    total = 0
    for n in range(1, prec + 10):
        vn, nn = 0, n
        while nn % p == 0:
            vn += 1
            nn //= p
        if n - vn >= prec + 2:
            break
        num = pow(t, n, m * (p**vn))
        assert num % (p**vn) == 0
        total = (total - (num // (p**vn)) * pow(nn, -1, m)) % m
    return total


def hensel_lift(f, df, r0, p=7, prec=9):
    r = r0 % p
    m = p
    target = p**prec
    while m < target:
        m = min(m * m, target)
        r = (r - f(r) * pow(df(r), -1, m)) % m
    assert f(r) % target == 0
    return r


def check_local_7adic():
    p, prec = 7, 9
    mod = p**prec
    m7 = p ** (prec - 2)

    # Check cubic polynomial x^3 - x + 7
    assert disc([7, -1, 0, 1]) == -1319
    roots0 = [0, 1, p - 1]
    assert all((u**3 - u + p) % p == 0 and (3 * u * u - 1) % p != 0 for u in roots0)
    cs = [(5 + u + 2 * u * u) % p for u in roots0]
    assert cs == [5, 1, 6]

    def verify_triple(label, us):
        Z = []
        for u in us:
            ji = (-p * u * (1 + 432 * p * u)) % mod
            q = solve_tate_q(ji, p, prec)
            assert q % p == 0 and q % (p * p) != 0
            v = (-q // p) % (mod // p)
            assert v % p == 1
            lg = log_p_one_unit(v, p, prec - 1)
            assert lg % p == 0
            Z.append((lg // p) % m7)
        assert [z % p for z in Z] == [1, 4, 2]
        b = [pow(z, -1, m7) for z in Z]
        inv_den = pow((b[1] - b[2]) % m7, -1, m7)
        w = [
            ((b[1] - b[2]) * inv_den) % m7,
            ((b[2] - b[0]) * inv_den) % m7,
            ((b[0] - b[1]) * inv_den) % m7,
        ]
        assert [x % p for x in w] == [1, 2, 4]
        a = [hensel_lift(lambda t, wi=wi: t * t - wi, lambda t: 2 * t,
                         next(r for r in range(1, p) if (r * r - wi) % p == 0), p, prec - 2)
             for wi in w]
        ata = sum(x * x for x in a) % m7
        atza = sum(x * x * z for x, z in zip(a, Z)) % m7
        atzinva = sum(x * x * bi for x, bi in zip(a, b)) % m7
        assert ata == 0 and atzinva == 0 and atza % p == 3
        print(f"{label}: Z mod 7={[z % p for z in Z]}, Z mod 7^7={Z}")
        print(f"  a mod 7^7={a}, (a^t a, a^t Z a mod 7, a^t Z^-1 a)=({ata}, {atza % p}, {atzinva})")

    verify_triple("Product A_*", [1 + p * c for c in (5, 1, 6)])

    thetas = [hensel_lift(lambda t: t**3 - t + p, lambda t: 3 * t * t - 1, r0, p, prec)
              for r0 in roots0]
    verify_triple("Cubic Res_{F/Q} E_u", [(1 + p * (5 + t + 2 * t * t)) % mod for t in thetas])

    # Real quadratic field F = Q(sqrt(2)), u = 1 + 7*sqrt(2)
    sq2 = [hensel_lift(lambda t: t * t - 2, lambda t: 2 * t, r0, p, prec) for r0 in (3, 4)]
    z_quad = []
    for s in sq2:
        u = (1 + p * s) % mod
        ji = (-p * u * (1 + 432 * p * u)) % mod
        q = solve_tate_q(ji, p, prec)
        v = (-q // p) % (mod // p)
        lg = log_p_one_unit(v, p, prec - 1)
        z_quad.append((lg // p) % m7)
    assert [z % p for z in z_quad] == [6, 0]
    print(f"Q(sqrt(2)) Ad^0 example: Z mod 7={[z % p for z in z_quad]}, Z mod 7^7={z_quad}")


if __name__ == "__main__":
    check_local_7adic()
    d3 = check_reduction(
        3, [1, -1, 0, 0, 0, 0, 0, 1], 53,
        [7, 13, 37], [-3, -3, -9], [27, 27, 18, 12, 6, 3, 1],
        -2**3 * 3**14 * 31**2,
    )
    d5 = check_reduction(
        5, [1, 0, 0, -1, 0, 0, 0, 1], 47,
        [11, 31, 143], [-5, -5, -17], [125, 125, 75, 39, 15, 5, 1],
        -5**6 * 7**2 * 11**2 * 29**2 * 79,
    )
    assert gcd(d3, d5) == 1
    print("All finite and 7-adic checks passed.")
