"""Exact eight-vertex witness. Gaussian integers are pairs of Python integers."""
from functools import lru_cache
from itertools import combinations, permutations
from math import factorial

if not __debug__:
    raise SystemExit("Assertions must be enabled.")

ZERO, ONE = (0, 0), (1, 0)
SCALE = 10000
LABELS = tuple(range(8))


def times(x, y):
    a, b = x
    c, d = y
    return (a*c-b*d, a*d+b*c)


def plus(x, y):
    return (x[0]+y[0], x[1]+y[1])


def scale(z, n):
    return (n*z[0], n*z[1])


def real(z):
    assert z[1] == 0
    return z[0]


def parity(order):
    return (-1)**sum(a > b for i, a in enumerate(order) for b in order[i+1:])


def matrix():
    def q(i, j):
        if i == j:
            return 0
        return 1 if (j-i) % 7 in (1, 2, 4) else -1
    for i in range(7):
        assert sum(q(i, j) for j in range(7)) == 0
        for j in range(7):
            assert q(i, j) == -q(j, i)
            assert sum(q(a, i)*q(a, j) for a in range(7)) == 7*(i == j)-1
    assert 8526**2 - 7*3222**2 == 23688
    assert (8526+7*198)*3350 - 7*(1624**2+1451**2) == 5761
    rows = [[(8526*(i == j)+198, 3222*q(i, j)) for j in range(7)]
            + [(-1624, -1451)] for i in range(7)]
    return rows + [[(-1624, 1451)]*7 + [(3350, 0)]]


def permanent(a):
    @lru_cache(None)
    def expand(cols):
        if not cols:
            return ONE
        row = a[len(a)-len(cols)]
        s = ZERO
        for j in cols:
            s = plus(s, times(row[j], expand(cols-{j})))
        return s
    return expand(frozenset(range(len(a))))


def coefficients(g):
    # Choose the path containing the least remaining label first.
    @lru_cache(None)
    def path(vertices):
        total = ZERO
        for p in permutations(vertices):
            term = (parity(p), 0)
            for i, j in zip(p, p[1:]):
                term = times(term, g[i][j])
            total = plus(total, term)
        return total

    @lru_cache(None)
    def covers(vertices, j):
        if not j:
            return ZERO if vertices else ONE
        ans = ZERO
        for d in range(2, len(vertices)-2*j+3, 2):
            for rest in combinations(vertices[1:], d-1):
                block = (vertices[0],)+rest
                left = tuple(i for i in vertices if i not in block)
                term = times(path(block), covers(left, j-1))
                ans = plus(ans, scale(term, parity(block+left)))
        return ans

    L = [SCALE**j*real(covers(LABELS, j)) for j in range(5)]
    # A partial bijection may skip the current row or choose an unused column.
    counts = {frozenset(): ONE}
    for row in g:
        new = counts.copy()
        for used, value in counts.items():
            for j in LABELS:
                if j not in used:
                    ix = used | {j}
                    new[ix] = plus(new.get(ix, ZERO), times(value, row[j]))
        counts = new
    K = [ZERO]*9
    for used, value in counts.items():
        j = 8-len(used)
        K[j] = plus(K[j], scale(value, SCALE**j))
    return list(map(real, K)), L


def interpolate(g, K, L):
    # Independent check of both factorial-weighted polynomials at nine points.
    for t in range(9):
        m = [[plus(x, (SCALE*t, 0)) for x in row] for row in g]
        assert real(permanent(m)) == sum(factorial(j)*k*t**j for j, k in enumerate(K))

        @lru_cache(None)
        def walk(i, rest):
            if not rest:
                return ONE
            val = ZERO
            for pos, j in enumerate(rest):
                sub = walk(j, rest[:pos]+rest[pos+1:])
                val = plus(val, scale(times(m[i][j], sub), (-1)**pos))
            return val

        total = ZERO
        for j in LABELS:
            total = plus(total, scale(walk(j, LABELS[:j]+LABELS[j+1:]), (-1)**j))
        assert SCALE*t*real(total) == sum(factorial(j)*l*t**j for j, l in enumerate(L))


def run():
    g = matrix()
    K, L = coefficients(g)
    interpolate(g, K, L)
    a, s = sum(K), sum(j*v for j, v in enumerate(K))
    assert min(K) > 0
    assert a == 8801928660232380972255647015139840
    assert s == 33336365758735982750264327936000000
    c = 0
    for j in range(8):
        c += a*(j+1)*K[j+1]-s*K[j]
        assert c > 0
    assert c == s*K[8]
    assert 36**8 * abs(sum(L)) > 25**8 * a
    print("Scaled K coefficients:", K)
    print("Scaled L coefficients:", L)
    print("Witness: rho > 25/36")


if __name__ == "__main__":
    run()
