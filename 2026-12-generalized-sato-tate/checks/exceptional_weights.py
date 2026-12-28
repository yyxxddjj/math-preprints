"""Independent finite checks of the two exceptional formal characters in rank four."""

from collections import Counter
from fractions import Fraction as F
from itertools import combinations, permutations, product
from math import prod


def add(x, y):
    return tuple(a + b for a, b in zip(x, y))


def alt(x):
    result = Counter()
    for p in permutations(range(4)):
        inv = sum(p[i] > p[j] for i, j in combinations(range(4), 2))
        for signs in product((-1, 1), repeat=4):
            wt = tuple(a * x[j] for a, j in zip(signs, p))
            result[wt] += (-1) ** inv * prod(signs)
    return result


def times(x, y):
    result = Counter()
    for u, vu in x.items():
        for v, vv in y.items():
            result[add(u, v)] += vu * vv
    return Counter({key: value for key, value in result.items() if value})


def h(x):
    a, b, c, d = x
    return tuple(
        F(y, 2) for y in (a + b + c + d, a + b - c - d, a - b + c - d, a - b - c + d)
    )


def s(x):
    return (-x[0], *x[1:])


def test():
    zero = (0, 0, 0, 0)
    small = Counter({zero: 3})
    large = Counter({zero: 1})
    e = [tuple(int(i == j) for i in range(4)) for j in range(4)]
    for i, j in combinations(range(4), 2):
        factor = Counter()
        for a, b in product((-1, 1), repeat=2):
            small[tuple(a * p + b * q for p, q in zip(e[i], e[j]))] += 1
        for w in [e[i], e[j]]:
            for a in (-1, 1):
                factor[tuple(a * p for p in w)] = 1
        large = times(large, factor)
    rho = 4, 3, 2, 1
    for highest, character in [((1, 1, 0, 0), small), ((3, 2, 1, 0), large)]:
        # Verify the full Weyl numerator identity in the integral group algebra.
        actual = times(alt(rho), character)
        expected = alt(add(highest, rho))
        assert actual == expected
        assert Counter({h(w): m for w, m in character.items()}) == character
        assert Counter({s(w): m for w, m in character.items()}) == character
        print(
            "Highest weight",
            highest,
            "dim",
            sum(character.values()),
            "weights",
            len(character),
            "Weyl numerator nonzero terms",
            len(actual),
        )
    assert h(s(h(e[0]))) not in e and sum(bool(x) for x in h(s(h(e[0])))) == 4
    # Both sides of each identity have degree at most three. Four
    # evaluations thus certify each polynomial identity exactly.
    for c in range(4):
        lhs = (c + 1) * (c + 2) * (c + 3) - 6 * (c + 1) ** 2
        assert lhs == (c + 1) * c * (c - 1)
    for b in range(4):
        factored = (6 * (b + 3) * b * (b - 1), 12 * (b + 4) * (b - 2) * (b + 1))
        for c in range(2):
            num = (b + 3) * (c + 2) * (b + c + 5) * (b + 4) * (c + 3)
            den = 60 * (c + 1) * (b + 2) * (b + c + 3)
            assert num - den == factored[c]
    print("Verified all three cubic factorizations.")
    print("H S H sends e1 to", h(s(h(e[0]))))


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Run without the -O option to enable exact checks.")
    test()
