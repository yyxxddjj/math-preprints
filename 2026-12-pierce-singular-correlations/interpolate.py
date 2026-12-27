"""Recompute the twelve chord and gap tests from the defining functions.

No polynomial operations or common imports from verify.py. Interpolate in
affine coordinates, recover the actual degrees, and change to the ordinary
Bernstein basis. The manifest is read only after all sign tests.
"""
from fractions import Fraction as F
from functools import lru_cache
from hashlib import sha256
from itertools import product
import json
from math import factorial as fac, prod, comb, lcm
from pathlib import Path

if not __debug__:
    raise SystemExit("Assertions must be enabled.")

results = {}
nodes = 0


def indices(degrees):
    return product(*(range(d+1) for d in degrees))


@lru_cache(None)
def lagrange(d):
    # Row i is d! times the i-th Lagrange polynomial in the power basis.
    rows = []
    for i in range(d+1):
        v = [(-1)**(d-i) * comb(d, i)]
        for j in range(d+1):
            if j != i:
                v = [(d+2)*a - (j+1)*b for a, b in zip([0]+v, v+[0])]
        for j in range(d+1):
            u = F(j+1, d+2)
            assert sum(c*u**k for k, c in enumerate(v)) == (i == j)*fac(d)
        rows.append(v)
    return rows


def apply(values, degrees, axis, matrix):
    # In lexicographic order a fiber of one coordinate has this stride.
    stride = prod(d+1 for d in degrees[axis+1:])
    size = degrees[axis]+1
    assert len(matrix) == size and all(len(r) == size for r in matrix)
    new = [0]*len(values)
    for offset in range(0, len(values), stride*size):
        for k in range(offset, offset+stride):
            for i, row in enumerate(matrix):
                v = values[k+i*stride]
                if v:
                    for j, w in enumerate(row):
                        new[k+j*stride] += w*v
    return new


def reconstruct(name, function, box, bound, axes):
    global nodes
    assert len(bound) == len(box) == len(axes)

    def direct(t):
        v = function(*(a+(b-a)*x for x, (a, b) in zip(t, box)))
        assert isinstance(v, F) and v > 0
        return v

    data = [direct(tuple(F(i+1, d+2) for i, d in zip(e, bound))) for e in indices(bound)]
    nodes += len(data)
    den = lcm(*(x.denominator for x in data))
    v = [x.numerator*(den//x.denominator) for x in data]
    for j, d in enumerate(bound):
        v = apply(v, bound, j, lagrange(d))
        den *= fac(d)
    powers = {e: a for e, a in zip(indices(bound), v) if a}
    # Check additional points that did not participate in the interpolation.
    for r in (3, 5):
        t = [F(1, d+r) for d in bound]
        pred = sum(a*prod(x**k for x, k in zip(t, e)) for e, a in powers.items())
        assert pred/den == direct(t)
    degrees = [max(e[j] for e in powers) for j in range(len(bound))]
    v = [powers.get(e, 0) for e in indices(degrees)]
    for j, d in enumerate(degrees):
        # d! * binom(i,k)/binom(d,k) converts the k-th power to coefficient i.
        rows = [[comb(i, k)*fac(k)*fac(d-k) for i in range(d+1)] for k in range(d+1)]
        v = apply(v, degrees, j, rows)
        den *= fac(d)
    assert min(v) > 0, name
    full = [0]*4
    for j, d in zip(axes, degrees):
        full[j] = d
    serialized = "".join(str(F(x, den))+"\n" for x in v).encode("ascii")
    results[name] = dict(degrees=full, minimum=str(F(min(v), den)),
                         sha256=sha256(serialized).hexdigest())
    print(name, len(data), "nodes,", len(v), "positive coefficients", flush=True)


class Series:
    """Truncate after the quadratic term in epsilon."""

    def __init__(self, x, y=0, z=0):
        self.a, self.b, self.c = F(x), F(y), F(z)

    @staticmethod
    def cast(x):
        return x if isinstance(x, Series) else Series(x)

    def __add__(self, other):
        x = Series.cast(other)
        return Series(self.a+x.a, self.b+x.b, self.c+x.c)

    __radd__ = __add__

    def __neg__(self):
        return Series(-self.a, -self.b, -self.c)

    def __sub__(self, x):
        return self+(-x)

    def __rsub__(self, x):
        return -self+x

    def __mul__(self, other):
        x = Series.cast(other)
        return Series(self.a*x.a, self.a*x.b+self.b*x.a,
                      self.a*x.c+self.b*x.b+self.c*x.a)

    __rmul__ = __mul__

    def __truediv__(self, other):
        x = Series.cast(other)
        p = self.a/x.a
        q = (self.b-p*x.b)/x.a
        return Series(p, q, (self.c-p*x.c-q*x.b)/x.a)

    def __rtruediv__(self, other):
        return Series.cast(other)/self


@lru_cache(None)
def coefficients(n):
    # Rank-one expansion of (1+t/(n-1)) I - t J/(n-1).
    return tuple(sum(F(fac(n)*(-1)**j*comb(n-j, i-j), fac(n-j)*(n-1)**i)
                     for j in range(i+1)) for i in range(n+1))


def P(n, t, order=0):
    value = F(0)
    for i in range(n, order-1, -1):
        value = value*t + coefficients(n)[i]*prod(range(i-order+1, i+1))
    return value


def finite_levels():
    for n in range(5, 101):
        y = F(1, n)
        value = P(n, F(1))
        beta = P(n, F(1), 1)/value
        assert F(1, 2) < beta < F(3, 5) and n*(2*beta-1) < 1
        t = 1-F(2, n-1)
        assert P(n-2, t) == (1-y)*value
        if n >= 9:
            assert F(35, 100) < n*(n*(2*beta-1)-F(1, 2)) < F(41, 100)
            s = 1-F(1, n-1)
            assert P(n-1, s, 2) > F(47, 100)*value and P(n-1, s, 3) > 0
            tau = max(F(229, 1000), F(1, 4)-F(21, 50)*y)
            for x in (1, 1-F(4, n-4)):
                assert 3*P(n-2, t, 2)+(x-t)*P(n-2, t, 3) > 6*tau*value


def gap(y, M, h, func):
    hm, em = func(M)
    hh, eh = func(h)
    weight = (1-h)/(M-h)
    deficit = 2*M*(M-1)/(1-y) - (weight-y)*hm - (1-weight)*hh
    return deficit*(M-h)*(1-y)*em*eh/(M-1)


def small(n):
    y, k = F(1, n), n-2
    h = F(18, 25)
    interval = (1, F(3, 2) if n == 5 else F(7, 4))

    def pair(M, Q):
        p, q = y*M, y*Q
        s, c = p+q, 2*p*q/(1-y)
        z = 1-(s-c)/(1-s)
        assert 0 < z < 1
        val = P(k, z)
        slope = val+(s+c)*P(k, z, 1)/(1-s)
        upper = ((s-(p-q)**2/2)*P(n, F(1))-(s+c)*val)/(y**3*slope)
        return upper, y**3*(1-s)**k*slope

    def chord(M, t):
        left, x = pair(M, h)
        right, z = pair(M, M)
        mid, w = pair(M, (1-t)*h+t*M)
        return ((1-t)*left+t*right-mid)*x*z*w/(t*(1-t))

    def strict(M):
        return gap(y, M, h, lambda Q: pair(M, Q))

    reconstruct(str(n)+".chord", chord, [interval, (0, 1)], (5*k+3, k+2), (1, 2))
    reconstruct(str(n)+".gap", strict, [interval], (4*k+4,), (1,))


def pair_large(y, M, Q, nu):
    # Start with the recurrence for R_3 rather than the simplified slope.
    beta = F(1, 2)+y/4+nu*y*y/2
    r1, r2 = 1-y*beta, 1-y
    r3 = ((1-y)**2*r1-y*(1-y)*r2)/(1-2*y)
    t2 = 1-2*y/(1-y)
    d = (1/y-2)*(r2-r3)/t2
    tau = max(F(229, 1000), F(1, 4)-F(21, 50)*y)
    p, q = y*M, y*Q
    s, c = p+q, 2*p*q/(1-y)
    delta = 1-(s-c)/(1-s)-t2
    f = r2+d*delta+tau*delta*delta
    slope = f+(s+c)*(d+2*tau*delta)/(1-s)
    H = (s-(p-q)*(p-q)/2-(s+c)*f)/(y**3*slope)
    E = 2*(1-3*y)*(1-y)**3*(1-s)*(1-s)*slope
    return H, E


def convex(y, M, Q, nu):
    H, E = pair_large(y, M, Series(Q, 1), nu)
    return 2*H.c*E.a**3


def strict_large(y, M, nu):
    l = M-1
    h = F(37, 50)-3*l/40+41*l*l/200-y*(9+l+73*l*l)/50
    return gap(y, M, h, lambda Q: pair_large(y, M, Q, nu))


def main():
    finite_levels()
    for n in range(5, 9):
        small(n)
    nu = (F(7, 20), F(41, 100))
    for tag, interval in [("left", (0, F(1, 20))), ("right", (F(1, 20), F(1, 9)))]:
        reconstruct(tag+".convex", convex, [interval, (1, 2), (F(67, 100), 2), nu],
                    (28, 8, 6, 3), (0, 1, 2, 3))
        reconstruct(tag+".gap", strict_large, [interval, (1, 2), nu],
                    (25, 16, 2), (0, 1, 3))
    assert nodes == 18180 and len(results) == 12
    print("All interpolation tests passed at", nodes, "nodes plus off-grid checks.")
    signs = json.loads(Path(__file__).with_name("certificate.json").read_text("ascii"))["signs"]
    for key in results:
        assert signs[key] == results[key], key
    print("Coefficient digests, degrees and minima agree with the direct expansion.")


if __name__ == "__main__":
    main()
