"""Replay the small-order rational certificates by two computations of each swap."""
from collections import Counter, defaultdict
from functools import lru_cache
from fractions import Fraction as Q
from itertools import combinations, permutations
from math import comb, factorial, prod
from pathlib import Path
import json

from bounds import dimension

if not __debug__:
    raise SystemExit("Assertions must be enabled.")
cache = lru_cache(maxsize=None)


@cache
def transpose(p):
    return tuple(sum(x >= j for x in p) for j in range(1, p[0]+1)) if p else ()


def partition(data, n=None):
    p = tuple(data)
    assert all(type(x) is int and x > 0 for x in p)
    assert p == tuple(sorted(p, reverse=True))
    assert n is None or sum(p) == n
    return p


def shape(h):
    assert tuple(sorted(set(h), reverse=True)) == h
    assert all(type(t) is int and t > 0 and t % 2 for t in h)
    top = tuple(i+1+t//2 for i, t in enumerate(h))
    p = partition(top + transpose(top)[len(h):], sum(h))
    assert p == transpose(p) and degree(p) == dimension(h)
    return p


@cache
def degree(p):
    dual = transpose(p)
    hooks = (x-j+dual[j]-i-1 for i, x in enumerate(p) for j in range(x))
    f, r = divmod(factorial(sum(p)), prod(hooks))
    assert r == 0 and f > 0
    return f


def children(p):
    for i, x in enumerate(p+(0,)):
        if i == 0 or p[i-1] > x:
            yield p[:i]+(x+1,)+p[i+1:], x-i


def remove(p, c):
    choices = [p[:i]+((x-1,) if x > 1 else ())+p[i+1:] for i, x in enumerate(p)
               if x-i-1 == c and (i+1 == len(p) or x > p[i+1])]
    assert len(choices) == 1
    return choices[0]


def strip(small, large):
    """Contents and column indices of a horizontal strip, in content order."""
    a, b = small+(0,), large+(0,)
    assert len(small) <= len(large) <= len(small)+1
    assert all(b[i] >= a[i] >= b[i+1] for i in range(len(large)))
    return tuple(sorted((j-i, j) for i in range(len(large)) for j in range(a[i], b[i])))


def additions(p, q):
    # All increments below the top row are bounded by consecutive differences.
    def fill(i, left, tail):
        if i > len(p):
            yield (p[0]+left,) + tuple(x for x in tail if x)
            return
        old = p[i] if i < len(p) else 0
        for t in range(min(left, p[i-1]-old)+1):
            yield from fill(i+1, left-t, tail+(old+t,))
    yield from fill(1, q, ())


def closed(J, X):
    """Peng--Wu, Lemma 3.A, without the output degree."""
    weights = {}
    for c, j in J:
        weights[c] = (0 if any(b == j for a, b in X) else
                      prod(1 + Q(1, a-c) for a, b in X))
    ans = Q(0)
    for s in range(len(J)+1):
        for I in combinations(weights, s):
            w = prod(1 + Q(1, a-b) for a in I for b in weights if b not in I)
            ans += (-1)**(len(J)-s) * w * prod(weights[c] for c in I)
    return ans / comb(len(X), len(J))


@cache
def initial_sets(x, k):
    # Enumerate the orders of the second strip. Illegal orders have weight zero.
    if k == len(x):
        return [(x, Q(1))]
    weights = defaultdict(Q)
    for line in permutations(x):
        w = prod(1 + Q(1, a-b) for i, a in enumerate(line) for b in line[:i])
        if w:
            assert w > 0
            weights[tuple(sorted(line[:k]))] += w
    assert sum(weights.values()) == factorial(len(x))
    return [(p, w/factorial(len(x))) for p, w in weights.items()]


@cache
def block(old, new):
    """Compute the matrix coefficient in rational Young coordinates."""
    k = len(old)
    assert k == len(new)
    steps = [i for a in range(k) for i in reversed(range(a, a+k))]

    @cache
    def evaluate(step, line):
        if step == k*k:
            return Q(all(flag == 0 for flag, c in line[:k]))
        i = steps[step]
        d = line[i+1][1] - line[i][1]
        assert d != 0
        w = evaluate(step+1, line)/d
        if abs(d) > 1:
            swapped = line[:i] + (line[i+1], line[i]) + line[i+2:]
            w += Q(d-1, d)*evaluate(step+1, swapped)
        return w

    result = evaluate(0, tuple((0, c) for c in old)+tuple((1, c) for c in new))
    evaluate.cache_clear()
    return result


@cache
def horizontal(beta, xi, q):
    J = strip(xi, beta)
    k = len(J)
    assert 0 < k <= q
    out = {}
    for nu in additions(beta, q):
        X = strip(beta, nu)
        value = closed(J, X)
        old = tuple(c for c, j in J)
        fresh = tuple(c for c, j in X)
        test = sum(w*block(old, y) for y, w in initial_sets(fresh, k))
        assert value == test, (beta, xi, q, nu, value, test)
        if value:
            out[nu] = value
    return out


def marked(beta, xi, q):
    row = horizontal(beta, xi, abs(q))
    if q > 0:
        return row
    return {transpose(nu): (-1)**(sum(beta)-sum(xi))*x for nu, x in row.items()}


def single(beta, c):
    remove(beta, c)
    return {nu: Q(1, v-c) for nu, v in children(beta)}


def combine(a, b, weight):
    row = defaultdict(Q, a)
    for nu, x in b.items():
        row[nu] += weight*x
    return row


def rule(lam, op):
    name, *args = op
    if name == "p":
        q, b, d = args
        assert type(q) is int and 0 < abs(q) < sum(lam)
        return marked(partition(b, sum(lam)-abs(q)), partition(d), q), 0
    if name == "b":
        data, = args
        p = partition(data, sum(lam))
        assert len(p) > 1 and p[-1] == 1
        top = (p[0]+1,)+p[1:-1]
        return {p: -Q(1, degree(p)), top: Q(1, degree(top))}, 0
    if name == "d":
        c, = args
        assert type(c) is int and c > 0
        return single(remove(lam, 0), c), Q(1, c)
    if name == "c":
        c, u = args
        assert type(c) is int and c > 0 and type(u) is str
        u = Q(u)
        beta = remove(lam, -c)
        assert u > 0 and remove(beta, c) == remove(transpose(beta), -c)
        return combine(single(beta, c), single(transpose(beta), -c),
                       u*u/(1-Q(1, 4*c*c))), 2*u
    if name == "many":
        j, side, value = args
        d = len(lam)
        assert lam == (d,)*d and type(j) is int and 2 <= j < d
        assert type(side) is int and side == 0 and type(value) is str
        t = Q(value)
        beta = (d,)*(d-j)+(d-1,)*j
        xi = (d,)*(d-j-1)+(d-1,)*j+(d-j,)
        assert t > 0 and len(strip(xi, beta)) == len(strip(transpose(xi), beta)) == j
        assert len(strip(transpose(beta), lam)) == j
        assert sum(max(x, y) for x, y in zip(beta, transpose(beta))) == d*d-1
        return combine(marked(beta, xi, j), marked(beta, transpose(xi), -j), t*t), 2*t
    raise ValueError(name)


def run(required):
    path = Path(__file__).with_name("exchanges.json")
    data = json.loads(path.read_text(encoding="ascii"))
    counts, seen = Counter(), set()
    for labels, terms in data:
        h = tuple(labels)
        assert h in required and h not in seen
        seen.add(h)
        lam = shape(h)
        residual = defaultdict(Q, {lam: Q(1)})
        paid = Q(0)
        for op, mult in terms:
            assert type(mult) is str and Q(mult) > 0
            row, price = rule(lam, op)
            assert all(sum(nu) == sum(h) for nu in row)
            assert sum(x*degree(nu) for nu, x in row.items()) == 0
            for nu, x in row.items():
                residual[nu] += Q(mult)*x
            paid += Q(mult)*price
            counts[op[0]] += 1
        assert paid >= 1 and min(residual.values()) >= 0
        assert sum(x*degree(nu) for nu, x in residual.items()) == degree(lam)
    assert seen == required, (seen-required, required-seen)
    print("Exchange certificates:", len(seen), "rows:", sum(counts.values()), dict(counts))
