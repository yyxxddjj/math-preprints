"""Exact finite computations for Mordell-Weil Rank Growth and Central Nonvanishing.

Python 3.9+; no downloads or third-party packages.  Run without -O.
These checks do not address exceptional conductors or any limit assertion.
"""
from fractions import Fraction
from itertools import permutations, product
from math import gcd, isqrt

if not __debug__:
    raise SystemExit("Please run with assertions enabled.")


def invariants(model):
    a1, a2, a3, a4, a6 = model
    b2 = a1*a1 + 4*a2
    b4 = 2*a4 + a1*a3
    b6 = a3*a3 + 4*a6
    c4 = b2*b2 - 24*b4
    c6 = -b2**3 + 36*b2*b4 - 216*b6
    assert (c4**3 - c6*c6) % 1728 == 0
    return c4, c6, (c4**3 - c6*c6)//1728


def trace(model, p):
    a1, a2, a3, a4, a6 = model
    return p - sum((y*y+a1*x*y+a3*y-x**3-a2*x*x-a4*x-a6) % p == 0
                   for x, y in product(range(p), repeat=2))


def split(d, p):
    if p == 2:
        return d % 8 == 1
    return pow(d, (p-1)//2, p) == 1


def curves():
    e = 0, 0, 0, -1, 1
    c4, _, disc = invariants(e)
    assert (c4, disc, Fraction(c4**3, disc)) == (48, -368, Fraction(-6912, 23))
    assert (trace(e, 3), trace(e, 7)) == (-3, -4)
    for D in (-143, -47):
        assert split(D, 2) and split(D, 3)
        assert split(D, 23) == (D == -143)
    e2 = 1, 1, 1, -10, -10
    assert invariants(e2) == (481, 4879, 50625) and trace(e2, 2) == -1
    assert not split(-4879, 3) and split(-4879, 5)
    assert not split(-3, 5) and not split(2, 3)
    e3 = 0, -1, 1, -10, -20
    assert invariants(e3) == (496, 20008, -11**5) and trace(e3, 23) == -1
    assert 4*4**3-27 == 229 and split(-7, 11) and split(-7*229, 11)
    print("Curve invariants, traces and splitting tests passed.")


def inert():
    # Coordinates in Z[w], w^2 = w - 3.
    def mul(a, b):
        x, y = a
        u, v = b
        return x*u-3*y*v, x*v+y*u+y*v

    def power(a, n):
        v = (1, 0)
        for _ in range(n):
            v = mul(v, a)
        return v

    def bar(a):
        return a[0]+a[1], -a[1]

    def div49(a, b):
        n, z = mul(b, bar(b))
        assert z == 0
        return tuple(x*pow(n, -1, 49) % 49 for x in mul(a, bar(b)))

    X = -160035723, 25741068
    Y = -1787736820924, 1307031886092
    D = 10549, -2100
    for a in (X, Y):
        cols = a, D, mul(a, (0, 1)), mul(D, (0, 1))
        assert gcd(*(i*l-j*k for (i,j), (k,l) in product(cols, repeat=2))) == 1
    for i in range(2):
        assert (power(Y, 2)[i] + mul(Y, power(D, 3))[i] ==
                power(X, 3)[i] + power(mul(X, D), 2)[i] - 2*mul(X, power(D, 4))[i])
    assert all(x % 7 == 0 for x in D) and any(x % 49 != 0 for x in D)
    assert not split(-11, 7) and split(-11, 389)
    assert trace((0, 1, 1, -2, 0), 7) == -5
    z = div49((-X[0], -X[1]), Y)
    assert z == (0, 8)
    x, y = (i % 49 for i in power(div49(z, bar(z)), 8))
    assert (x, y) == (29, 42)
    assert div49((x-1, y), (-8, 16)) == (21, 0)
    print("Inert half-height residue: 21 modulo 49.")


def jacobian():
    # Truncate the eta product and apply the Hecke operator twice.
    g = [0]*97
    g[2] = 1
    for a in (1, 23):
        for n in range(a, len(g), a):
            old = g[:]
            for j in range(n, len(g)):
                g[j] -= 2*old[j-n]
                if j >= 2*n:
                    g[j] += old[j-2*n]

    def hecke(v):
        return [v[2*n] + (0 if n % 2 else 2*v[n//2]) for n in range((len(v)+1)//2)]

    h = hecke(g)
    assert g[1:3] == [0, 1] and h[1:3] == [1, -1]
    assert all(x == g[i]-h[i] for i, x in enumerate(hecke(h)))
    a = {p: (h[p]+g[p], g[p]) for p in (2, 3, 7, 11)}
    assert a == {2: (0,1), 3: (-1,-2), 7: (2,2), 11: (-4,-2)}
    for p, expected in ((2, 41), (7, 464)):
        x, y = a[p]
        r, s = x*x+y*y-4*p, 2*x*y-y*y
        assert r*r-r*s-s*s == expected
    assert not split(5, 3) and not split(5, 23) and split(5, 11)
    assert all(split(-11, p) for p in (3, 5, 23))
    print("J_0(23) coefficients in the basis (1, alpha):", a)


def units():
    # Compute in (Z/529)[t]/(t^2-435), with exact pair arithmetic.
    def mul(a, b):
        x, y = a
        u, v = b
        return (x*u+435*y*v) % 529, (x*v+y*u) % 529

    def sub(a, b):
        return tuple((x-y) % 529 for x, y in zip(a, b))

    def power(a, n):
        t = (1, 0)
        while n:
            if n & 1:
                t = mul(t, a)
            a, n = mul(a, a), n//2
        return t

    roots = [(448,0), (305,265), (305,-265)]
    assert not split(435, 23)
    assert len({(x % 23, y % 23) for x, y in roots}) == 3
    for x in roots:
        assert sub(mul((4,0), x), power(x, 3)) == (1,0)
    rows = []
    for x, y, z in list(permutations(roots))[:5]:
        d = mul(mul(sub(x,y), sub(x,z)), sub(y,z))
        assert mul(d,d) == (229,0)
        us = x, y, sub(x,(2,0)), sub(y,(2,0)), mul((265,0), (d[0]+15, d[1]))
        row = []
        for u in us:
            m, n = sub(power(u, 528), (1,0))
            assert m % 23 == n % 23 == 0
            row.append((m//23, n//23))
        rows.append(row)
    total = [0, 0]
    for perm in permutations(range(5)):
        term = (1, 0)
        for i, j in enumerate(perm):
            term = mul(term, rows[i][j])
        sign = (-1)**sum(perm[i] > perm[j] for i in range(5) for j in range(i+1, 5))
        for i in range(2):
            total[i] += sign*term[i]
    assert [x % 23 for x in total] == [0, 6]
    print("Unit determinant modulo 23: 6t.")


def directions():
    m0 = 8*3*7*23
    qs = [q for q in range(m0+1, 90000, m0)
          if all(q % j for j in range(2, isqrt(q)+1))]
    assert qs == [11593, 73417, 85009, 88873]
    fields = [-143]
    for q in qs:
        fields += [D*q for D in fields]
    assert all(split(D, p) for D in fields for p in (2, 3, 7, 23))
    # The extra leading bit represents the imaginary quadratic character.
    for m in range(5):
        d = 1 << m
        kernels = [sum(1 << x for x in range(2*d) if bin(x & (d+i)).count("1") % 2 == 0)
                   for i in range(d)]
        all_elements = (1 << (2*d))-1
        intersections = [all_elements]
        for ker in kernels:
            intersections += [x & ker for x in intersections]
        signs = [(-1)**(d//bin(x).count("1")) for x in intersections[1:]]
        assert signs.count(-1) == d
        print("m =", m, "nonempty supports =", len(signs), "negative =", signs.count(-1))


def regular_planes():
    # Three order-two permutations, two eigenvalues each.
    group = list(permutations(range(3)))
    planes = []
    counts = {}
    for t in group:
        if sum(i == j for i, j in enumerate(t)) != 1:
            continue
        translation = [group.index(tuple(t[j] for j in s)) for s in group]
        pairs = [(i, j) for i, j in enumerate(translation) if i < j]
        assert len(pairs) == 3
        for sign in (1, -1):
            plane = set()
            for triple in product(range(23), repeat=3):
                if not any(triple):
                    continue
                row = [0]*6
                for (i,j), x in zip(pairs, triple):
                    row[i], row[j] = x, sign*x % 23
                point = tuple(row)
                counts[point] = counts.get(point, 0) + 1
                plane.add(point)
            for old_sign, old_plane in planes:
                assert len(old_plane & plane) == (22 if old_sign == sign else 0)
            planes.append((sign, plane))
    assert set(counts.values()) == {1, 3}
    assert len(counts) == 6*(23**3-1)-4*(23-1)
    assert sum(v == 3 for v in counts.values()) == 44
    print("S3 planes: 72864 single and 44 triple nonzero incidences.")


def gauss(p, n, degree):
    """Ratio as an exponent of i. Work in Z[i][X]/Phi_{p^n}(X)."""
    m = p**n
    q = p**degree
    d = next(a for a in range(2, p) if not split(a, p))
    # Write a pair as x + y*w, w^2=d. For degree 1 use y=0.
    def times(a, b):
        x, y = a
        u, v = b
        return (x*u+d*y*v) % m, (x*v+y*u) % m

    def trace_pair(a):
        return degree*a[0]

    def log_unit(z):
        u = 1, 0
        for _ in range(q-1):
            u = times(u, z)
        assert (u[0]-1) % p == u[1] % p == 0
        v = ((u[0]-1)//p, u[1]//p)
        term, result = (1, 0), (0, 0)
        # Expand log(1+p*v). Above 2n, j - ord_p(j) >= n.
        for j in range(1, 2*n+1):
            term = times(term, v)
            k, power = j, j
            while k % p == 0:
                power -= 1
                k //= p
            coeff = (-1)**(j+1)*p**power*pow(k*(q-1), -1, m)
            result = tuple((x+coeff*y) % m for x, y in zip(result, term))
        return result

    a = (2, 0) if degree == 1 else (0, 1)
    # Local phase on p is i in degree 1 and -1 in degree 2.
    def character(z):
        x, y = z
        if degree == 1:
            return [1, 2, 4, 3].index(x % 5)
        return 0 if split(x*x-d*y*y, p) else 2

    # Use the rational integer p^n as the Gauss sum scale and compare
    # the two raw sums after removing the predicted unit factor.
    base = [0]*m
    diff = [[0]*m for _ in range(2)]
    for z in product(range(m), range(m if degree == 2 else 1)):
        if not (z[0] % p or z[1] % p):
            continue
        index = (trace_pair(z)-trace_pair(times(a, log_unit(z)))) % m
        base[index] += 1
        phase = (character(a)-character(z)) % 4
        diff[phase % 2][index] += 1 if phase < 2 else -1
        diff[0][index] -= 1
    # Phi_{p^n} = 1+X^{m/p}+...+X^{(p-1)m/p}.
    def vanishes(v):
        return all(c == v[i % (m//p)] for i, c in enumerate(v))

    assert not vanishes(base) and all(vanishes(col) for col in diff)
    return (n*degree-character(a)) % 4


def local_signs():
    cases = [(5, j, 1) for j in (4,5,6)] + [(3, j, 2) for j in (3,4,5)] + [(5,3,2)]
    values = [gauss(*case) for case in cases]
    assert values == [3, 0, 1, 2, 0, 2, 0]
    print("Gauss sum ratios:", ", ".join(["1","i","-1","-i"][j] for j in values))


if __name__ == "__main__":
    curves()
    inert()
    jacobian()
    units()
    regular_planes()
    local_signs()
    directions()
