"""Finite checks for the paper. Run with Python 3.9 or later, without -O.

These tests illustrate the sign computations and the S_3 example.  The proofs
of the general identities and the arithmetic comparisons are in the paper.
"""

from fractions import Fraction
from itertools import permutations, product
from math import isqrt


def swaps(before, after, sizes):
    """Sign exponent for permuting blocks of the given sizes."""
    assert sorted(before) == sorted(after) and len(set(before)) == len(before)
    return sum(
        sizes[x] * sizes[y]
        for i, x in enumerate(before) for y in before[i + 1:]
        if after.index(x) > after.index(y)
    ) % 2


def volume_checks():
    count = 0
    for i, u, t in product(range(6), repeat=3):
        # H and K are the two finite copies. A is I, N its infinite image.
        sizes = dict(H=t, K=t, A=i, N=i, B=u, D=u)
        order = swaps("HKANBD", "AHNBDK", sizes)
        pivot = swaps("AHNBDK", "ANHBDK", sizes) + i
        assert (order + pivot + i) % 2 == 0
        count += 1
    for m, r, t in product(range(9), repeat=3):
        # H and J are cohomology, MN and TD are differential pairs.
        sizes = dict(H=r, M=m, N=m, J=r, T=t, D=t)
        compact = swaps("HMTJND", "HMNTDJ", sizes) + t
        old = swaps("NJT", "TJN", sizes) + t
        assert compact % 2 == old % 2 == (m * (t + r) + t * r + t) % 2
        count += 1
    return count


def quotient_checks():
    count = 0
    for p in (2, 3, 5, 7, 11, 13, 17, 19):
        # On C_{2p}, separate the trivial, even nontrivial and odd entries.
        for odd, even, trivial in product((-1, 1), repeat=3):
            coefficients = [Fraction(trivial - even, 2 * p)] * (2 * p)
            coefficients[0] += Fraction(even + odd, 2)
            coefficients[p] += Fraction(even - odd, 2)
            integral = all(x.denominator % p != 0 for x in coefficients)
            assert integral == (trivial == even)
            if integral:
                assert sum(abs(x) for x in coefficients) == 1
            count += 1
    return count


def place_checks():
    def f(x):
        return x**3 - 4 * x + 1

    assert all(f(x) != 0 for x in (-1, 1))
    disc = -4 * (-4)**3 - 27
    assert disc == 229 and all(disc % n for n in range(2, isqrt(disc) + 1))
    assert [x for x in range(37) if f(x) % 37 == 0] == [8, 13, 16]
    assert [x for x in range(disc) if f(x) % disc == (3*x*x-4) % disc == 0] == [29]

    # Build the three G-sets. Edges identify all translates of the chosen
    # representatives. The number of connected components gives the rank
    # of the quotient of the permutation module by the place differences.
    group = list(permutations(range(3)))
    orbits = [{g: (0, g) for g in group},
              {g: (1, g[2]) for g in group},
              {g: (2, g) for g in group}]
    vertices = {v for orbit in orbits for v in orbit.values()}
    graph = {v: set() for v in vertices}
    for g in group:
        for orbit in orbits[1:]:
            x, y = orbits[0][g], orbit[g]
            graph[x].add(y)
            graph[y].add(x)
    components = 0
    remaining = vertices.copy()
    while remaining:
        stack = [remaining.pop()]
        components += 1
        while stack:
            unseen = graph[stack.pop()] & remaining
            remaining -= unseen
            stack.extend(unseen)
    ranks = len(vertices) - 1, len(vertices) - components, components - 1
    assert ranks == (14, 12, 2)
    return ranks


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Run without -O to enable the checks.")
    print("Graded volume tests:", volume_checks())
    print("Cyclic quotient tests:", quotient_checks())
    print("Ranks of X, the span of the differences, and its cokernel:", place_checks())
