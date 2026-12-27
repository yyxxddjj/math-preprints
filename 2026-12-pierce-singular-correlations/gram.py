"""Finite diagnostics for the complex polynomial identities, independent of
the scalar proof. Gaussian integers are pairs. A common norm is kept outside
all products. The nonreal examples are not assumed to be stationary."""
from functools import lru_cache
from fractions import Fraction as F
from itertools import permutations
from math import factorial, prod, isqrt

if not __debug__:
    raise SystemExit("Assertions must be enabled.")

zero, one = (0, 0), (1, 0)


def add(a, b):
    return a[0]+b[0], a[1]+b[1]


def scale(t, a):
    return t*a[0], t*a[1]


def mul(a, b):
    return a[0]*b[0]-a[1]*b[1], a[1]*b[0]+a[0]*b[1]


def bar(a):
    return a[0], -a[1]


def total(values):
    s = zero
    for a in values:
        s = add(s, a)
    return s


def times(values):
    s = one
    for a in values:
        s = mul(s, a)
    return s


def combine(terms):
    out = {}
    for a, f in terms:
        for k, v in f.items():
            out[k] = add(out.get(k, zero), mul(a, v))
    return {k: v for k, v in out.items() if v != zero}


def ip(f, g):
    return total(scale(prod(map(factorial, k)), mul(bar(f[k]), g[k]))
                 for k in f.keys() & g.keys())


def sq(f):
    x, y = ip(f, f)
    assert y == 0 and x >= 0
    return x


def example(n, regular):
    if regular:
        return [[(n*(i == j)-1, 0) for j in range(n)] for i in range(n)], [1]*n
    # Start with e_0, (3i e_{j-1} + 4 e_j)/5, then normalize the negative
    # weighted sum. All pairwise real parts in this initial list vanish.
    c = [1, 1, 1, 1] if n == 5 else [3, 2, 1, 1, 1]
    d = isqrt(sum(x*x for x in c))
    assert d*d == sum(x*x for x in c)
    rows = [[(5, 0)] + [zero]*(n-2)]
    for i in range(1, n-1):
        rows.append([(4*(i == j), 3*(i == j+1)) for j in range(n-1)])
    last = [total(scale(-a, v) for a, v in zip(c, col)) for col in zip(*rows)]
    return [[scale(d, x) for x in row] for row in rows]+[last], c+[d]


def run(n, regular):
    rows, u = example(n, regular)
    assert all(total(scale(a, v) for a, v in zip(u, col)) == zero for col in zip(*rows))
    A = [[total(mul(bar(x), y) for x, y in zip(v, w)) for w in rows] for v in rows]
    r = A[0][0][0]
    assert all(A[i][i] == (r, 0) for i in range(n))
    assert regular or (len(set(u)) > 1 and any(z[1] for row in A for z in row))

    def perm(S, T):
        left = [j for j in range(n) if j not in S]
        right = [j for j in range(n) if j not in T]
        return total(times(A[i][j] for i, j in zip(left, permuted))
                     for permuted in permutations(right))

    def act(i, f, differential=False):
        out = {}
        for k, a in f.items():
            for j, b in enumerate(rows[i]):
                if b == zero or (differential and not k[j]):
                    continue
                h = list(k)
                h[j] += -1 if differential else 1
                h = tuple(h)
                coeff = scale(k[j], bar(b)) if differential else b
                out[h] = add(out.get(h, zero), mul(a, coeff))
        return {h: v for h, v in out.items() if v != zero}

    def D(i, f):
        return act(i, f, True)

    @lru_cache(None)
    def product(*skip):
        f = {(0,)*len(rows[0]): one}
        for i in range(n):
            if i not in skip:
                f = act(i, f)
        return f

    # A is r times the true Gram matrix, P is r^n times its permanent.
    # The derivative D above is r times the adjoint for the monomial
    # weights alpha! / r^degree. Thus an inner product at degree l with
    # j and k derivatives is normalized by multiplying by r^(n-l-j-k)/P.
    P = sq(product())
    assert perm([], []) == (P, 0) and P > 0
    if regular:
        beta = n*(1-F(r*sq(product(0)), P))
    for i in range(n):
        fi = product(i)
        g = D(i, fi)
        H = D(i, g)
        assert sq(g)+r*sq(fi) == P
        neighbors = [j for j in range(n) if j != i]
        X = {j: D(i, product(i, j)) for j in neighbors}
        assert H == combine((A[i][j], X[j]) for j in neighbors)
        pieces = [((u[i], 0), H)]
        for j in neighbors:
            fj, f = product(j), product(i, j)
            a, x, y = A[i][j], X[j], D(j, f)
            z = D(j, x)
            assert ip(fi, fj) == perm([i], [j])
            assert sq(x) == sq(fj)-r*sq(f)
            assert ip(x, y) == add(ip(fi, fj), scale(-sq(f), bar(a)))
            assert g == combine([(a, f), (one, act(j, x))])
            decomposition = [((r, 0), x), (a, y), (one, act(j, z))]
            assert D(j, g) == combine(decomposition)
            pieces.extend((scale(u[j], b), h) for b, h in decomposition)
            val = total(mul(A[i][k], ip(fj, product(k))) for k in neighbors)
            assert ip(x, H) == add(val, scale(-r, ip(fj, fi)))
            if regular:
                p, t, s = F(1, n), F(a[0], r), F(r*r*sq(f), P)
                delta, d = 2*beta*p-(1-s), F(sq(z), P)
                assert ip(x, H) == (P*(t+2*beta*p), 0)
                assert d == delta+t*t*s+2*beta*p*t
                assert (1-s-beta*p)**2-(beta*p+t*s)**2 == (2*s-1)*delta-s*d
                assert x == y
        assert not combine(pieces)
        if regular:
            assert F(sq(H), r*P) == F(1, n-1)-2*beta/n
    print("Passed order", n, "simplex" if regular else "nonreal, heterogeneous kernel")


if __name__ == "__main__":
    for order in (5, 6):
        for kind in (False, True):
            run(order, kind)
