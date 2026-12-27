"""Exact checks of the mixed differences and the order of the packet product.

Run with Python 3.10+ in ordinary mode (assertions enabled).  No Artin zeros or
section complexes are computed.  Matrices and endpoint masses are formal data.
"""
from functools import lru_cache
from itertools import combinations, permutations, product
from math import prod
from random import Random

from check_matrices import det


def transpose(a):
    return tuple(zip(*a))


def multiply(a, b):
    return tuple(tuple(sum(x*y for x, y in zip(row, col))
                       for col in transpose(b)) for row in a)


def plus(a, b):
    return tuple(tuple(x+y for x, y in zip(row, other))
                 for row, other in zip(a, b))


def inner(a, b):
    return sum(x*y for row, other in zip(a, b) for x, y in zip(row, other))


def check_order():
    # In the permutation representation, the inverse is the transpose.
    group = list(permutations(range(3)))

    def invert(g):
        return tuple(tuple(int(j == g[i]) for j in range(3)) for i in range(3))

    failures = 0
    for g, h in product(group, repeat=2):
        gh = tuple(g[h[i]] for i in range(3))
        assert invert(gh) == multiply(invert(h), invert(g))
        failures += invert(gh) != multiply(invert(g), invert(h))
    assert failures > 0
    print(f"All 36 ordered pairs in S3 passed. The opposite order fails on {failures}.")


def by_minor(width, blocks):
    # One conjugate pair of multiplicity one, with real two-by-two blocks.
    n = len(width)
    total = 0
    for x in product(range(2), repeat=n):
        total += det([[width[j] if i == j else -2*blocks[i, j][x[j]][x[i]]
                       for i in range(n)] for j in range(n)])
    assert total % (2**n) == 0
    return total // (2**n)


def by_cover(width, blocks):
    # Pick the unique block containing the least unused vertex.
    @lru_cache(None)
    def collect(vertices):
        if not vertices:
            return 1
        i, *rest = vertices
        total = width[i]*collect(tuple(rest))
        for size in range(1, len(rest)+1):
            for path in permutations(rest, size):
                if size > 1 and path[0] > path[-1]:
                    continue
                value = blocks[i, path[0]]
                for j, k in zip(path, path[1:]):
                    value = multiply(blocks[j, k], value)
                weight = -inner(value, blocks[i, path[-1]])
                total += (1 if size == 1 else 2)*weight*collect(
                    tuple(j for j in rest if j not in path))
        return total
    return collect(tuple(range(len(width))))


def check_tree(n, h, rng):
    # The path is 0 -> ... -> h. All other vertices point to a smaller one.
    tree = [(i, i+1) for i in range(h)]
    tree += [(i, rng.randrange(i)) for i in range(h+1, n)]
    chosen = tree + [(0, h)]
    # For n = 2 the two increments act on the same edge.
    def matrix():
        return tuple(tuple(rng.randrange(-2, 3) for _ in range(2)) for _ in range(2))

    width = [rng.randrange(-5, 6) for _ in range(n)]
    blocks = {}
    for i, j in combinations(range(n), 2):
        blocks[i, j] = matrix()
        blocks[j, i] = transpose(blocks[i, j])
    assert by_minor(width, blocks) == by_cover(width, blocks)
    inc = [matrix() for _ in chosen]
    mu = [rng.randrange(1, 5) for _ in chosen]
    nu = [rng.randrange(1, 5) for _ in chosen]
    pin = 3
    mixed = marked = 0
    for bits in product(range(2), repeat=n):
        w = width[:]
        a = blocks.copy()
        for k, (i, j) in enumerate(chosen):
            if bits[k]:
                a[i, j] = plus(a[i, j], inc[k])
                a[j, i] = transpose(a[i, j])
                w[i] += mu[k]
                w[j] += nu[k]
            if k == n-2:
                # Replace the final increment by the pin before closing.
                pinned = w[:]
                pinned[h] += pin*bits[-1]
                marked += (-1)**(n-sum(bits))*by_minor(pinned, a)
        mixed += (-1)**(n-sum(bits))*by_minor(w, a)
    forward, backward = inc[0], inc[0]
    for a in inc[1:h]:
        forward = multiply(a, forward)
        backward = multiply(backward, a)
    mass = prod(mu[:h])*nu[-1] + prod(nu[:h])*mu[-1]
    assert mixed == prod(mu[h:-1])*(mass - 2*inner(forward, inc[-1]))
    assert marked == pin*prod(mu[:-1])
    return inner(forward, inc[-1]) != inner(backward, inc[-1])


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Run Python without -O.")
    check_order()
    rng = Random(61227)
    count = distinguish = 0
    for n in range(2, 7):
        for h in range(1 if n == 2 else 2, n):
            for _ in range(4):
                distinguish += check_tree(n, h, rng)
                count += 1
    print(f"{count} dense bases passed the cover, marked-tree and closing-edge identities.")
    print(f"Changing the path product order changes the predicted difference in {distinguish} cases.")
