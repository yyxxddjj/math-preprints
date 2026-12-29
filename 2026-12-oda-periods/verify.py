"""Finite illustrations for Oda's Period Ratios for Modular Elliptic Curves.

Run with Python 3.9 or later. No external packages or network access are used.
Nothing here tests the non-effective threshold in simultaneous nonvanishing.
"""
from fractions import Fraction
from itertools import product
from math import isqrt, prod


def prime(n):
    return n >= 2 and all(n % d for d in range(2, isqrt(n) + 1))


def norm_examples():
    """Find primes of even residue degree, using a direct order calculation."""
    tests = []
    for ell in filter(prime, range(2, 1000)):
        for p in range(10003, 50000, 4):
            if prime(p) and pow(ell, (p - 1) // 2, p) == p - 1:
                break
        else:
            raise ArithmeticError(ell)
        value, degree = ell % p, 1
        while value != 1:
            degree += 1
            value = (value * ell) % p
        assert p != ell and p % 4 == 3 and degree % 2 == 0
        tests.append((ell, p, degree))
    assert len(tests) == 168
    print("Norm criterion:", len(tests), "examples. First (ell,p,f):", tests[:3])


def root_numbers():
    """Check the sign swap at one ramified place."""
    count = 0
    for t in range(1, 7):
        for epsilon in product((1, -1), repeat=t):
            for base in (-1, 1):
                initial = base * prod(epsilon)
                for k in (2, 4, 6, 8):
                    for choice in product((1, -1), repeat=k):
                        other = tuple(-x for x in choice)
                        a, b = initial * prod(choice), initial * prod(other)
                        assert a == b
                        if a == -1:
                            left = (other[0],) + choice[1:]
                            right = (choice[0],) + other[1:]
                            a, b = initial * prod(left), initial * prod(right)
                        assert a == b == 1
                        count += 1
    assert count == 85680
    print("Pairs of root numbers:", count, "choices")


def local_factors():
    """Recompute the three rows of Table 2 using rational arithmetic."""
    counts = [0, 0, 0]
    for q in filter(prime, range(2, 200)):
        u = Fraction(1, q)
        for trace in range(-isqrt(4 * q), isqrt(4 * q) + 1):
            x = u * trace
            # Unramified base change replaces the trace by trace^2 - 2q.
            inverse_bc = 1 - (trace * trace - 2 * q) * u**2 + u**2
            adjoint_quotient = (1 + u) / ((1 + u)**2 - x**2)
            assert adjoint_quotient * inverse_bc / (1 + u) == 1
            counts[0] += 1
            for b in (-1, 1):
                phi1 = Fraction(trace, q + 1)
                inverse_local = 1 + u - b * x
                ramified = 1 + b * phi1
                assert adjoint_quotient * ramified * inverse_local == 1
                counts[1] += 1
                generating_function = (1 + b * (phi1 - x)) / (1 - b * x + u)
                split = 2 * generating_function - 1
                assert split * adjoint_quotient * inverse_local**2 / (1 - u) == 1
                counts[2] += 1
    assert counts == [1626, 3252, 3252]
    print("Local identities (inert, ramified, split):", counts)


def curve_509():
    """Use c4 and c6 over Z[w] and two independent point counts at 29."""
    def mul(a, b):
        x, y = a
        z, t = b
        return x*z + 127*y*t, x*t + y*z + y*t

    def linear(*terms):
        return tuple(sum(k * a[i] for k, a in terms) for i in (0, 1))

    def norm(v):
        a, b = v
        return a*a + a*b - 127*b*b

    assert prime(509) and 509 % 4 == 1
    a1, a2, a3, a4, a6 = (-1, 0), (2, 2), (0, -1), (162, 3), (71, 34)
    b2 = linear((1, mul(a1, a1)), (4, a2))
    b4 = linear((1, mul(a1, a3)), (2, a4))
    b6 = linear((1, mul(a3, a3)), (4, a6))
    c4 = linear((1, mul(b2, b2)), (-24, b4))
    c6 = linear((-1, mul(b2, mul(b2, b2))), (36, mul(b2, b4)), (-216, b6))
    scaled = linear((1, mul(mul(c4, c4), c4)), (-1, mul(c6, c6)))
    assert all(a % 1728 == 0 for a in scaled)
    delta = tuple(a // 1728 for a in scaled)
    assert delta == (442, 41) and norm(delta) == -1
    assert [norm(v) for v in [(11, 1), (54, 5)]] == [5, 11]
    roots = {p: [x for x in range(p) if (x*x - x - 127) % p == 0]
             for p in (2, 3, 5, 7, 11, 29)}
    assert [p for p in roots if roots[p]] == [5, 11, 29]
    assert roots[29] == [13, 17]
    p = 29
    traces = []
    for u in roots[p]:
        affine, total = 0, 0
        for x in range(p):
            rhs = x**3 + (2 + 2*u)*x*x + (162 + 3*u)*x + 71 + 34*u
            affine += sum((y*y - (x+u)*y - rhs) % p == 0 for y in range(p))
            residue = pow((x+u)**2 + 4*rhs, (p-1)//2, p)
            total += -1 if residue == p-1 else residue
        assert p - affine == -total
        traces.append(-total)
    assert traces == [10, 0]
    print("Discriminant (basis 1,w):", delta, "Norm:", norm(delta))
    print("Traces above 29 (w = 13,17):", traces)


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Run without -O to enable assertions.")
    norm_examples()
    root_numbers()
    local_factors()
    curve_509()
