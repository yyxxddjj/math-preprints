"""Exact finite examples for the paper. Run with Python 3.9 or later.

The tests use rational matrices, not computed periods or L-values.
They check identities in the indicated examples only.
"""

from fractions import Fraction as Q
from itertools import product
from math import gcd
from random import Random

rng = Random(387)


def random_matrix(n, m):
    return [[Q(rng.randint(-3, 3)) for _ in range(m)] for _ in range(n)]


def identity(n):
    return [[Q(i == j) for j in range(n)] for i in range(n)]


def times(a, b):
    cols = list(zip(*b))
    return [[sum(x * y for x, y in zip(row, col)) for col in cols] for row in a]


def add(a, b, factor=1):
    return [[x + factor * y for x, y in zip(row, col)] for row, col in zip(a, b)]


def repeated(a, n):
    h = len(a)
    return [[a[i % h][j % h] if i // h == j // h else Q(0)
             for j in range(n * h)] for i in range(n * h)]


def border(a, b, c, d):
    return [x + y for x, y in zip(a, b)] + [x + y for x, y in zip(c, d)]


def eliminate(a):
    """Return determinant and inverse, with None for a singular matrix."""
    size = len(a)
    rows = [x[:] + y for x, y in zip(a, identity(size))]
    det = Q(1)
    for i in range(size):
        pivot = next((j for j in range(i, size) if rows[j][i]), None)
        if pivot is None:
            return Q(0), None
        if pivot != i:
            rows[i], rows[pivot] = rows[pivot], rows[i]
            det = -det
        lead = rows[i][i]
        det *= lead
        rows[i] = [x / lead for x in rows[i]]
        for j in range(size):
            if j != i and rows[j][i]:
                q = rows[j][i]
                rows[j] = [x - q * y for x, y in zip(rows[j], rows[i])]
    return det, [row[size:] for row in rows]


def det(a):
    return eliminate(a)[0]


def positive_matrix(n):
    a = random_matrix(n, n)
    return add(identity(n), times(a, list(zip(*a))))


def projector(n, h, shear):
    """(E11 + shear E12) tensor I_h, with image the first h coordinates."""
    a = [[Q(0)] * (n * h) for _ in range(n * h)]
    for i in range(h):
        a[i][i], a[i][h + i] = Q(1), shear
    return a


def corner(a, e, rows, cols):
    return [row[:cols] for row in times(e, a)[:rows]]


def test_schur():
    cases = wrong = rank_zero = 0
    for n, g, r, shear, _ in product((2, 3, 4), (1, 2), (0, 1, 2),
                                     (Q(0), Q(1), Q(-1, 2)), range(4)):
        pi0, r0 = positive_matrix(g), positive_matrix(r)
        pi, reg = repeated(pi0, n), repeated(r0, n)
        ep, er = projector(n, g, shear), projector(n, r, shear)
        assert times(ep, ep) == ep and times(er, er) == er
        assert corner(pi, ep, g, g) == pi0
        cases += 1
        if r == 0:
            assert det(pi) == det(pi0) ** n
            rank_zero += 1
            continue
        u, q = random_matrix(n * g, n * r), random_matrix(n * r, n * g)
        inv = eliminate(pi)[1]
        m = add(reg, times(q, times(inv, u)))
        c = times(inv, add(times(ep, u), times(u, er), -1))
        me = corner(add(m, times(q, c)), er, r, r)
        ue, qe = corner(u, ep, g, r), corner(q, er, r, g)
        assert add(me, times(qe, times(eliminate(pi0)[1], ue)), -1) == r0
        small = det(border(me, qe, ue, pi0))
        assert small == det(pi0) * det(r0)
        assert det(border(m, q, u, pi)) == small ** n
        wrong += det(border(corner(m, er, r, r), qe, ue, pi0)) != small
    # Example 3.2 has no random choices.
    u, q = [[0, 0], [1, 0]], [[0, 1], [0, 0]]
    m = add(identity(2), times(q, u))
    c = add([[0, 0], [0, 0]], u, -1)
    assert m[0][0] == 2 and add(m, times(q, c))[0][0] == 1
    print(f"Schur tests passed: {cases} ({rank_zero} of rank zero)")
    print(f"Different determinants without the correction: {wrong}")


def test_rank_one():
    count = 0
    for d, h, _ in product((1, 2, 3, 4), (1, 2, 3), range(5)):
        a = positive_matrix(h)
        v = [[Q(i + 1)] for i in range(h)]
        vt = list(zip(*v))
        gamma = times(vt, times(eliminate(a)[1], v))[0][0]
        assert gamma > 0
        for s in (Q(-2), Q(0), Q(1, 3), -1 / gamma, Q(2)):
            moved = add(a, times(v, vt), s)
            expected = det(a) * (1 + s * gamma)
            assert det(moved) == expected
            assert det(repeated(moved, d)) == expected ** d
            count += 1
    print(f"Rank-one tests passed, including singular parameters: {count}")


def test_quaternion():
    # Character table columns are 1, -1, and the three noncentral pairs.
    sizes = (1, 1, 2, 2, 2)
    tau = (2, -2, 0, 0, 0)
    reg = (8, 0, 0, 0, 0)
    quotient_reg = (4, 4, 0, 0, 0)
    assert sum(n * t * t for n, t in zip(sizes, tau)) == 8
    assert all(x - y == 2 * z for x, y, z in zip(reg, quotient_reg, tau))
    assert (tau[0] + tau[0] + 6 * tau[1]) // 8 == -1  # Frobenius-Schur
    print("Quaternion character, regular difference and indicator passed")


def test_exponents():
    # Saturation of a row in Z^2 via minors versus primitive multiples.
    box = list(product(range(-4, 5), repeat=2))
    checked = 0
    for a, b in box:
        d = gcd(a, b)
        if not d:
            continue
        primitive = a // d, b // d
        saturation = {(x, y) for x, y in box if a * y == b * x}
        multiples = {(j * primitive[0], j * primitive[1]) for j in range(-4, 5)}
        assert saturation == multiples.intersection(box)
        effective = {p for p in saturation if min(p) >= 0}
        assert (effective == {(0, 0)}) == (a * b < 0)
        for m in range(1, 9):
            first = next(l for l in range(1, m + 1)
                         if l * a % m == 0 and l * b % m == 0)
            assert first == m // gcd(m, a, b)
            checked += 1
    # Rank-zero contributions have weight but no height exponent.
    assert 3 + 1 == 2 * 2 and 2 - 2 * 1 == 0
    rows = [(1, -2, 0), (1, -2, 1)]
    assert tuple(y - x for x, y in zip(*rows)) == (0, 0, 1)
    print(f"Saturated rows and radical orders passed: {checked} row/modulus pairs")


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Run without -O so that all assertions are enabled.")
    test_schur()
    test_rank_one()
    test_quaternion()
    test_exponents()
