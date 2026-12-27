"""Shape bounds and exact prefix coverage. All returned split bounds are squared."""
from collections import Counter
from fractions import Fraction as Q
from functools import lru_cache
from math import comb, factorial, isqrt, prod

if not __debug__:
    raise SystemExit("The checker requires assertions. Run without -O or -OO.")

cache = lru_cache(maxsize=None)
fac = cache(factorial)
BASE, DECAY, INV_E = Q(97, 20), Q(49, 20), Q(46, 125)
X0 = Q(19, 100)
SQUARE = tuple(range(13, 0, -2))
TRACE = {(11, 7, 5, 3, 1), (11, 9, 7, 5, 3), (11, 9, 7, 5, 3, 1)}
QUARTER = {(21, 5), (29, 5, 3, 1), (31, 5, 3, 1)}
CORNERS = {(5, 3), (9, 7, 5, 3)}


def gap(n):
    return Q((n - 1) // 2, n * (n - 1))


def delta(n):
    return gap(n) / 17 if n < 212 else Q(1, 10**7 * n**2)


def multiplier2(n):
    return 1 if n < 26 else 2**max(n - 26, 2)


def ceiling(n):
    return delta(n)**2 / multiplier2(n)


def hook_lists(size, cap):
    """The next odd part must be strictly smaller than cap."""
    if size == 0:
        yield ()
    for t in range(1, min(size + 1, cap), 2):
        for rest in hook_lists(size - t, t):
            yield (t,) + rest


def dimension(h):
    num, den = fac(sum(h)), 1
    for i, t in enumerate(h):
        den *= t * fac(t // 2)**2
        for u in h[i + 1:]:
            num *= (t - u)**2
            den *= (t + u)**2
    value, rem = divmod(num, den)
    assert not rem and value > 0
    return value


def cross(t, tail):
    return Q(prod(t - u for u in tail), prod(t + u for u in tail))**2


@cache
def matching(n, b):
    m = n // 2
    assert 0 <= b <= m
    return Q(fac(m), fac(m - b) * m**b)


@cache
def spectral(k):
    return min(Q(1), Q(58 * k**k, 5 * (k + 1)**(k + 1)))


@cache
def word(n, b, e, r):
    k, w = n - e - 2*b, 2*b - r
    assert k >= w >= 1
    z = Q(w + e, 2*b + 2*w + e)
    assert 0 < z <= Q(1, 2)
    prefactor = (BASE**(2*n) * spectral(k)**2 * matching(n, b)
                 * matching(n, b - r) / 4**k)
    density = (Q(n - 2, n - 1) * 4*z*(1-z))**w * (1-z)**(2*b) * z**e
    return prefactor * density * ((2*b + e) * INV_E / (2*DECAY))**(2*b + e)


def direct(h):
    e = int(h[-1] == 1)
    w = word(sum(h), len(h)-e, e, int(3 in h))
    return w / (dimension(h)**2 * prod(h))


@cache
def hook(t):
    m = t // 2
    assert t == 2*m + 1 and m >= 1
    numerator = t * (m+1) * 4**m
    denominator = (2**(m+1) - 1) * comb(2*m, m)**2
    return Q(numerator, denominator) * Q(1000, 1139)**m


@cache
def full(h):
    if h in [(), (1,)]:
        return Q(1)
    t, rest = h[0], h[1:]
    # Positivity and ordinary dominance suffice for the cap of one.
    return min(Q(1), direct(h), hook(t)*full(rest)/cross(t, rest)**2)


def local(h, x, multiplier_squared):
    """Fourth-power test up to Q_F^2 = V_n(x). Use the exact shape."""
    n, f = sum(h), dimension(h)
    e = int(h[-1] == 1)
    j, b = n-e, len(h)-e
    v = 2*x/(1-x) + (n-1)*x*x*(3+8*x)/(3*(1-x)**2*(3-8*x))
    assert Q(1, 4) < v and 0 < x <= Q(1, 4) and j >= 3
    factor = Q(fac(n)*n**e, f*f) * (v/j)**j * multiplier_squared
    assert factor**2 * Q(2)**(2*b-j) < delta(n)**4, (h, x)


def census(limit):
    """Column t counts subsets of positive odd integers strictly below t."""
    table = {}
    coeff = [1] + [0]*limit
    for t in range(1, limit+1, 2):
        table[t] = coeff[:]
        for i in range(limit, t-1, -1):
            coeff[i] += coeff[i-t]
    # Independent check by the side of the square and a partition on one wing.
    wing = [1] + [0]*limit
    alternate = [1] + [0]*limit
    for d in range(1, isqrt(limit)+1):
        for i in range(d, limit+1):
            wing[i] += wing[i-d]
        for n in range(d*d, limit+1, 2):
            alternate[n] += wing[(n-d*d)//2]
    assert alternate == coeff
    return table, coeff


def small_orders(counts):
    maximum = {0: Q(1), 1: Q(1)}
    certificates = set()
    subcases, quarters, traces = Counter(), set(), set()
    for n in range(3, 91):
        values = {h: full(h) for h in hook_lists(n, n+1)}
        assert len(values) == counts[n]
        maximum[n] = max(values.values())
        if n < 64:
            assert all(1681*n*dimension(h)**2 >= 100*4**n for h in values)
        if n >= 26:
            assert maximum[n] <= Q(2)**(26-n)
        for h, bound in values.items():
            m2 = multiplier2(n)
            if n <= 7:
                subcases["through 7"] += 1
            elif n <= 25:
                if len(h) == 1:
                    subcases["small hooks"] += 1
                elif h in CORNERS:
                    subcases["corners"] += 1
                elif bound < (gap(n)*X0)**2:
                    local(h, X0, 1)
                    subcases["small scalar"] += 1
                else:
                    certificates.add(h)
            else:
                if bound*m2 < (gap(n)*X0)**2:
                    local(h, X0, m2)
                    subcases["standard"] += 1
                elif bound*m2 < (gap(n)/4)**2:
                    local(h, Q(1, 4), m2)
                    quarters.add(h)
                else:
                    local(h, X0, m2)
                    traces.add(h)
    assert quarters == QUARTER and traces == TRACE
    assert all(h+(1,) in certificates for h in CORNERS)
    assert sum(counts[26:91]) == subcases["standard"] + len(quarters) + len(traces)
    local(SQUARE, X0, 300000**2)
    print("Orders 3-90:", dict(subcases), "certificates", len(certificates))
    print("Extra comparisons:", len(quarters), "at 1/4 and", len(traces), "by trace")
    return maximum, certificates


@cache
def tail_dimension(m):
    return 1 if m == 0 else max(1, isqrt(100*4**m // (1681*m)))


def lower_cross(t, m, u):
    """A chord of atanh, or superadditivity if the entire tail fits."""
    if not m:
        return Q(1)
    assert t > u >= 1
    if m < t:
        return Q(t-m, t+m)**2
    return Q(t-u, t+u)**((2*m+u-1)//u)


def prefix_bounds(p, m):
    n = sum(p)+m
    num, den = fac(n)*tail_dimension(m), fac(m)
    first = None
    for i, t in enumerate(p):
        c = cross(t, p[i+1:]) * lower_cross(t, m, p[-1]-2)
        if i == 0:
            first = c
        num *= c.numerator
        den *= c.denominator * t * fac(t//2)**2
    return num//den, first


def prefixes(maximum, table, counts):
    summary, mass = Counter(), Counter()
    for n in range(91, 640):
        limit = ceiling(n)
        a = isqrt(n)
        # The coarse word estimate with the integer endpoint.
        v = 4*Q(97, 40)**(2*n) * (Q(21, 50)**2*a)**a
        cutoff = isqrt(v // limit)
        factorial_n = fac(n)

        def visit(p, m):
            size = table[p[-1]][m]
            if size == 0:
                return 0
            t = p[0]
            width = t + 1
            if len(p) == 1 and factorial_n*(4*width)**n > cutoff*(width**2+4*n)**n:
                method = "mean"
            elif not m:
                assert full(p) < limit, (n, p)
                method = "leaf"
            else:
                degree, q = prefix_bounds(p, m)
                if degree > cutoff:
                    method = "dimension"
                elif hook(t)*maximum[n-t] < limit*q*q:
                    method = "hook"
                else:
                    total = sum(visit(p+(u,), m-u)
                                for u in range(1, min(p[-1], m+1), 2)
                                if table[u][m-u])
                    assert total == size
                    return total
            summary[method, len(p)] += 1
            mass[method] += size
            return size

        total = sum(visit((t,), n-t) for t in range(1, n+1, 2))
        assert total == counts[n] > 0
        maximum[n] = limit
    assert sum(mass.values()) == sum(counts[91:640])
    print("Prefix counts by rule and depth:", sorted(summary.items()))
    print("Complete shapes covered:", dict(mass))
    print("Orders 26-639:", sum(counts[26:640]))


def run():
    table, counts = census(639)
    maximum, needed = small_orders(counts)
    prefixes(maximum, table, counts)
    return needed


if __name__ == "__main__":
    run()
