"""Exact finite checks for the quaternion example. Run with Python 3.9+."""

from fractions import Fraction
from itertools import product


def check(statement, label):
    if not statement:
        raise ArithmeticError(label)


# Basis 1, a, b, ab with a^2 = 2, b^2 = 3. A set bit marks a radical.
one = (1, 0, 0, 0)
a = (0, 1, 0, 0)
ab = (0, 0, 0, 1)


def mul(x, y):
    z = [0] * 4
    for i, j in product(range(4), repeat=2):
        common = i & j
        z[i ^ j] += x[i] * y[j] * (1, 2, 3, 6)[common]
    return tuple(z)


def conjugate(mask, x):
    return tuple(c * (-1) ** bin(mask & i).count("1") for i, c in enumerate(x))


def compose(left, right):
    # A lift (mask, r) sends sqrt(u) to r sqrt(u).
    mask, r = left
    other, s = right
    return mask ^ other, mul(r, conjugate(mask, s))


def quaternion_extension():
    u = mul((2, 1, 0, 0), (3, 0, 1, 0))
    r = (-1, 1, 0, 0)
    s = (0, Fraction(-1, 2), 0, Fraction(1, 2))
    check(mul(r, (2, 1, 0, 0)) == a, "first multiplier")
    check(mul(s, (3, 0, 1, 0)) == ab, "second multiplier")
    i, j = (1, r), (2, s)
    minus_one = (0, (-1, 0, 0, 0))
    check(compose(i, i) == compose(j, j) == minus_one, "squares")
    check(compose(i, j) == compose(minus_one, compose(j, i)), "commutator")
    group = {(0, one)}
    for _ in range(8):
        group |= {compose(g, h) for g in group for h in (i, j)}
    check(len(group) == 8, "degree")
    for mask, t in group:
        check(mul(mul(t, t), u) == conjugate(mask, u), "lift equation")
    for g, h in product(group, repeat=2):
        check(compose(g, h) in group, "closure")
    return len(group)


def reductions():
    for p, expected in [(5, (8, -16, True)), (7, (12, -12, False))]:
        check((-16 * 23) % p != 0, "good reduction")
        count = 1 + sum((y*y - x**3 + x - 1) % p == 0
                        for x, y in product(range(p), repeat=2))
        trace = p + 1 - count
        disc = trace**2 - 4*p
        splits = disc % 17 in {x*x % 17 for x in range(17)}
        check(disc % 17 and (count, disc, splits) == expected, "Frobenius")
        check(trace**2 % p != 0, "nonintegral trace quotient")
        print(f"p={p}: points={count}, discriminant={disc}, split at 17={splits}")


def hamilton(x, y):
    # Multiply signed basis vectors i^a j^b in the Hamilton algebra.
    sign, u = x
    other, v = y
    a1, b1 = u % 2, u // 2
    a2, b2 = v % 2, v // 2
    return sign * other * (-1)**(b1*a2 + a1*a2 + b1*b2), u ^ v


def commuting_actions():
    basis = [(1, i) for i in range(4)]
    for x, y, z in product(basis, repeat=3):
        check(hamilton(hamilton(x, y), z) == hamilton(x, hamilton(y, z)),
              "left and right multiplication")
    return len(basis)**3


if __name__ == "__main__":
    print("Number of lifts:", quaternion_extension())
    reductions()
    print("Commuting basis triples:", commuting_actions())
