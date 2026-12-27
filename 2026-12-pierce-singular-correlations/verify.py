"""Reconstruct the scalar certificates using only exact arithmetic.

Run with Python 3.9 or newer. No imports from the other checkers.
All polynomial variables are formal, with slots numbered from zero.
"""
import argparse
from contextlib import redirect_stdout
from hashlib import sha256
import sys
from collections import Counter
from fractions import Fraction as F
from functools import lru_cache
from itertools import product
import json
from math import comb, factorial, gcd, lcm, prod
from pathlib import Path

if not __debug__:
    raise SystemExit("Run without -O. The proof checks require assertions.")


def rational(x):
    if type(x) not in (int, F):
        raise TypeError("Only integers and rational numbers are allowed")
    return F(x)


ZERO = (0, 0, 0, 0)


def change(exponents, axis, new):
    return exponents[:axis] + (new,) + exponents[axis+1:]


class Poly:
    """Sparse rational polynomial with one positive common denominator."""

    def __init__(self, terms, den=1):
        assert type(den) is int and den > 0
        self.t = {e: v for e, v in terms.items() if v}
        g = gcd(den, *self.t.values())
        if g > 1:
            self.t = {e: v // g for e, v in self.t.items()}
        self.den = den // g

    @staticmethod
    def of(x):
        if isinstance(x, Poly):
            return x
        x = rational(x)
        return Poly({ZERO: x.numerator}, x.denominator)

    def __add__(self, other):
        b = Poly.of(other)
        d = lcm(self.den, b.den)
        out = {e: v * (d // self.den) for e, v in self.t.items()}
        for e, v in b.t.items():
            out[e] = out.get(e, 0) + v * (d // b.den)
        return Poly(out, d)

    __radd__ = __add__

    def __neg__(self):
        return Poly({e: -v for e, v in self.t.items()}, self.den)

    def __sub__(self, b):
        return self + (-b)

    def __rsub__(self, b):
        return (-self) + b

    def __mul__(self, other):
        b = Poly.of(other)
        out = {}
        for (i, j, k, l), u in self.t.items():
            for (a, c, d, f), v in b.t.items():
                e = (i+a, j+c, k+d, l+f)
                out[e] = out.get(e, 0) + u*v
        return Poly(out, self.den * b.den)

    __rmul__ = __mul__

    def __truediv__(self, b):
        return self * (1 / rational(b))

    def __pow__(self, k):
        assert type(k) is int and k >= 0
        return prod([self]*k, start=Poly.of(1))

    def degree(self, i):
        return max((e[i] for e in self.t), default=0)

    def diff(self, i):
        return Poly({change(e, i, e[i]-1): e[i]*v
                     for e, v in self.t.items() if e[i]}, self.den)

    def plug(self, i, x):
        # Substitute without changing the numbering of the other axes.
        x = Poly.of(x)
        value = Poly.of(0)
        for k in range(self.degree(i), -1, -1):
            part = {change(e, i, 0): v for e, v in self.t.items() if e[i] == k}
            value = x*value + Poly(part, self.den)
        return value

    def at(self, x):
        assert all(e[1:] == (0, 0, 0) for e in self.t)
        return sum(F(v, self.den)*rational(x)**e[0] for e, v in self.t.items())

    def cancel(self, i, root=0, times=1):
        """Exact division by (x_i-root)^times, including the zero remainder test."""
        assert root in (0, 1)
        rem = self.t.copy()
        quotient = {}
        for k in range(self.degree(i), 0, -1):
            for e in [e for e in rem if e[i] == k]:
                u = rem.pop(e)
                f = change(e, i, k-1)
                quotient[f] = u
                rem[f] = rem.get(f, 0) + root*u
        assert not any(rem.values())
        q = Poly(quotient, self.den)
        assert not (self - (var(i)-root)*q).t
        return q if times == 1 else q.cancel(i, root, times-1)


def var(i):
    return Poly({change(ZERO, i, 1): 1})


@lru_cache(None)
def matrix(d, a, b):
    """Row k expands (a+bT)^k (1+T)^(d-k), scaled by a common integer."""
    den = lcm(a.denominator, b.denominator)
    u, v = int(den*a), int(den*b)
    rows = []
    for k in range(d+1):
        row = [0]*(d+1)
        for j in range(k+1):
            c = comb(k, j)*u**(k-j)*v**j*den**(d-k)
            for r in range(d-k+1):
                row[j+r] += c*comb(d-k, r)
        rows.append(row)
    return rows, den**d


def positive(name, polynomial, box):
    """Prove strict positivity on a closed box and record the least
    ordinary Bernstein coefficient, after removing binomial factors."""
    p = Poly.of(polynomial)
    degrees = [p.degree(i) for i in range(4)]
    terms, scale = p.t, p.den
    for i, d in enumerate(degrees):
        if d == 0:
            continue
        a, b = map(rational, box[i])
        assert a < b
        rows, factor = matrix(d, a, b)
        scale *= factor
        out = {}
        for e, c in terms.items():
            for k, v in enumerate(rows[e[i]]):
                f = change(e, i, k)
                out[f] = out.get(f, 0) + c*v
        terms = out
    # Include zero entries even when their monomials are absent.
    digest = sha256()
    minimum = None
    for e in product(*(range(d+1) for d in degrees)):
        v = terms.get(e, 0)
        assert v > 0, (name, e, v)
        m = F(v, scale * prod(comb(d, k) for d, k in zip(degrees, e)))
        digest.update((str(m)+"\n").encode("ascii"))
        minimum = m if minimum is None else min(minimum, m)
    assert name not in signs
    signs[name] = dict(degrees=degrees, minimum=str(minimum),
                       sha256=digest.hexdigest())
    return degrees


def curve(n):
    """Return P_n as a list of coefficients in ascending order."""
    der = [1, 0]
    for j in range(2, n+1):
        der.append((j-1)*(der[j-1]+der[j-2]))
    return [F((-1)**j * comb(n, j) * der[j], (n-1)**j) for j in range(n+1)]


def homogenize(c, v, w):
    k = len(c)-1
    return sum(a*v**j*w**(k-j) for j, a in enumerate(c))


def levels(n):
    """Integer moments E[(n-X)^j] for the finite list of orders."""
    moments = [1]
    for j in range(1, n+1):
        moments.append(n**j-j*moments[-1])
    assert moments[n] > 0
    r = [F((n-1)**i*moments[n-i], moments[n]) for i in range(6)]
    y = F(1, n)
    beta = n*(1-r[1])
    B = n*(2*beta-1)
    assert 0 < B < 1 and beta < F(3, 5)
    assert F(moments[n], (n-1)**n) == sum(curve(n))

    def d(i, k):
        delta = sum((-1)**j*comb(k, j)*r[i+j] for j in range(k+1))
        return delta * prod(n-i-j for j in range(k)) * F(n-1, n-i-1)**k

    assert r[2] == 1-y
    assert d(1, 1) == (1-y)**2*(1-beta)/(1-2*y)
    assert d(2, 1) == (1-y)**2*(beta-(1+beta)*y)/(1-3*y)
    if n >= 9:
        assert F(".35") < (B-F(1, 2))/y < F(".41")
        assert d(1, 2)/2 > F(".235") and d(1, 3) > 0
        for x in (2*y/(1-y)-4*y/(1-4*y), 2*y/(1-y)):
            assert d(2, 2)/2 + d(2, 3)*x/6 > max(F(".229"), F(".25")-F(".42")*y)
    return B


def tail():
    """Uniform moment estimates. All denominators below have fixed sign."""
    assert 1000*factorial(107) < 100**100
    y = var(0)
    box = [(0, F(1, 100))]
    L = 1-y

    def w7(t):
        prev, cur = t, (2+2*y)*t-1
        for j in range(2, 7):
            prev, cur = cur, (2+(j+1)*y)*cur - j*y*prev
        return cur

    const = w7(0)
    a = w7(1)-const
    positive("tail.a", a, box)
    positive("tail.delta", F("2.2")*L*(1-4*y)+2*(1-4*y)-4*L, box)
    assert F(".32")+F("2.2")/24 < F(".42")
    assert F(".25")-F(".42")/100 > F(".229")
    for tag, endpoint in (("minus", -80640), ("plus", 80640)):
        def pos(label, p):
            positive("tail."+tag+"."+label, p, box)

        b = y*a + L*(endpoint*y**6-const)  # numerator of beta
        nu = (2*b-(1+y/2)*a).cancel(0, times=2)
        pos("nu_lower", nu-F(".35")*a)
        pos("nu_upper", F(".41")*a-nu)
        # Keep R_j over a * product_{r=1}^{j-1}(1-r*y), then synchronize.
        raw = [a, a-y*b]
        for j in range(1, 5):
            raw.append(L**2*(1-(j-1)*y)*raw[j-1] - (j-1)*y*L*raw[j])
        r = [raw[j]*prod(1-k*y for k in range(max(1, j), 5)) for j in range(6)]
        den = r[0]
        assert not (r[2]-L*den).t

        def derivative(i, k):
            diff = sum((-1)**j*comb(k, j)*r[i+j] for j in range(k+1))
            top = diff.cancel(0, times=k)*L**k*prod(1-(i+j)*y for j in range(k))
            return top, den*(1-(i+1)*y)**k

        u, v = derivative(1, 2)
        pos("first_second", u-F(".47")*v)
        u, v = derivative(1, 3)
        pos("first_third", u)
        u, v = derivative(2, 2)
        pos("second_second", (u-(F(".5")-F(".64")*y)*v).cancel(0))
        u, v = derivative(2, 3)
        pos("second_third", u)
        pos("second_third_upper", (v/4-u).cancel(0))


def floor_h(y, M):
    l = M-1
    return (740-75*l+205*l*l - y*(180+20*l+1460*l*l))/1000


def increasing(tag, N, D, box):
    # U(z)=N/D. Test the derivative of U(z)/z, with z in slot zero.
    E = var(0)*D
    positive(tag+".derivative", (N.diff(0)*E-N*E.diff(0)).cancel(0), box)


def separate(X, Y, Z, u, V):
    """A sufficient test for X > sqrt(Y) + sqrt(Z*(u+sqrt(V)))."""
    assert Y >= 0 and Z >= 0 and u > 0 and V >= 0
    D = X**2+Y-Z*u
    G = D**2-4*X**2*Y-Z**2*V
    return (X > 0 and X**2 > Y and D > 0 and G > 0
            and G**2 > 16*X**2*Y*Z**2*V)


def exclude(a, b, L, R, A):
    """Use the normalized second-derivative bound on [a,b] times [L,R]."""
    assert 0 <= a <= b < F(1, 3) and 1 <= L <= R and 0 <= A < 1
    w = (1+A*b)*b*R
    assert b*R < 1 and w < 1
    X = 1 - A/((1+A*a)*L) - w/(1-w)
    Y = (1+A*b)*(1-a*L)*w/(2*(1-w)**2)
    Z = 2*(1-3*a)*A/((1+A*a)*(1-b*R))
    V = b*(A+R-1+A*b*(R-1))/((1-b)*(1-w))
    return separate(X, Y, Z, 1/(1-b), V)


def large_kernel():
    z, y, M = map(var, range(3))
    box = [(0, 1), (0, F(1, 9)), (1, 2)]
    h = floor_h(y, M)
    positive("kernel.h_lower", h-F(".67"), box)
    positive("kernel.h_upper", F(".88")-h, box)
    assert 205-F(1460, 9) > 0
    B = F(1, 2)+F(".41")*y
    D = (1-2*y)*(1-y)**2*(1-z*y)**2
    N = B*D-(1-z)*(1+z-2*z*y-(1-y)*B)*(1-z*y)*(1-y)**2
    N -= F(".47")*(1-z)**2*(1-2*y)
    increasing("kernel", N, z*D, box)

    def cover(a, b, L, R, depth):
        z = max(floor_h(a, L), floor_h(a, R))
        B = F(".5")+F(".41")*b
        c = 1+z-2*z*b-(1-a)*B
        assert 0 < z < 1 and c > 0
        bound = (B - (1-z)*c/((1-2*a)*(1-z*a))
                 - F(".47")*(1-z)**2/((1-a)**2*(1-z*a)**2))/z
        if 2*bound < z*(L-1):
            return "R", depth
        if exclude(a, b, L, R, min(bound, B)):
            return "D", depth
        assert depth < 16, (a, b, L, R)
        if depth % 2 == 0:
            mid = (L+R)/2
            left = cover(a, b, L, mid, depth+1)
            right = cover(a, b, mid, R, depth+1)
        else:
            mid = (a+b)/2
            left = cover(a, mid, L, R, depth+1)
            right = cover(mid, b, L, R, depth+1)
        return "S"+left[0]+right[0], max(left[1], right[1])

    tree, depth = cover(F(0), F(1, 9), F(1), F(2), 0)
    counts = Counter(tree)
    assert counts["S"]+1 == counts["D"]+counts["R"]
    print("Closed cover:", dict(counts), "maximum depth", depth)
    return dict(preorder=tree, counts=dict(counts), depth=depth)


def low_kernel(n, h, K):
    z, y = var(0), F(1, n)
    d = 1-y*z
    P = sum(curve(n))
    G = homogenize(curve(n-1), 1-2*y*z, d)
    N = (2-y*z)*P*d**(n-1)-2*G
    D = y*y*z*P*d**(n-1)
    increasing(str(n), N, D, [(0, 1)])

    def U(x):
        assert 0 < x <= 1 and D.at(x) > 0
        return N.at(x)/D.at(x)

    assert U(F(1)) == levels(n)
    A = U(h)
    if n == 5:
        assert A < 0
    else:
        assert 0 < A < F(".084")
        R = (2*A+h)/(h+A*y)
        assert 1 < R < K and exclude(y, y, F(1), R, A)
    t = 1-(K-1)/(n-1)
    assert 0 < t < 1 and 0 < U(t)/t*(2-y*(K+h)) < K-1
    return str(A)


def chord(tag, y, h, box, N, E, small=False):
    """Slots 1 and 2 are M and Q. For small orders slot 2 is reused for t."""
    M, Q = var(1), var(2)
    positive(tag+".den", E, box)
    A = N.plug(2, M).cancel(1, 1)
    B = E.plug(2, M)
    C = N.plug(2, h)
    D = E.plug(2, h)
    gap = 2*M*(M-h)*B*D - (1-y)*((1-h-y*(M-h))*A*D+C*B)
    positive(tag+".gap", gap, box)
    if small:
        t = Q
        x = h+t*(M-h)
        value = ((1-t)*C*B+t*(M-1)*A*D)*E.plug(2, x) - N.plug(2, x)*D*B
        test = (-value).cancel(2).cancel(2, 1)
        positive(tag+".chord", test, [None, box[1], (0, 1)])
    else:
        # Differentiate the rational function by the quotient rule.
        r = N.diff(2)*E - N*E.diff(2)
        positive(tag+".convex", r.diff(2)*E-2*r*E.diff(2), box)


def low_chord(n, h, K):
    tag, y, k = str(n), F(1, n), n-2
    M, Q = var(1), var(2)
    box = [None, (1, K), (h, K)]
    S = y*(M+Q)
    C = 2*y*y*M*Q/(1-y)
    w, v = 1-S, 1-2*S+C
    positive(tag+".v", v, box)
    positive(tag+".w_minus_v", w-v, box)
    c = curve(k)
    Z = homogenize(c, v, w)
    R = homogenize([i*c[i] for i in range(1, k+1)], v, w)
    N = (S-y*y*(M-Q)**2/2)*sum(curve(n))*w**k - (S+C)*Z
    E = y**3*(Z+(S+C)*R)
    chord(tag, y, h, box, N, E, small=True)


def high_chord():
    y, M, Q, nu = map(var, range(4))
    L, J = 1-y, M+Q
    G = 1-y*J
    W = J*L+2*y*M*Q
    T = 2*G-J*L+2*y*M*Q
    b = 2*(1-3*y)
    a = L**2*(1-3*y+y*L*(F(1, 2)+nu*y))
    for tag, domain, tau in (
        ("left", (0, F(1, 20)), F(".25")-F(".42")*y),
        ("right", (F(1, 20), F(1, 9)), F(".229")),
    ):
        box = [domain, (1, 2), (F(".67"), 2), (F(".35"), F(".41"))]
        # Directly clear b L^3 G^2 in f and b L G in f'.
        f = b*L**4*G**2 + a*y*T*L**2*G + tau*y**2*T**2*b*L
        fp = a*L*G + 2*tau*y*T*b
        E = f + y*W*L*fp
        top = (y*J-y*y*(M-Q)**2/2)*b*L**3*G**2 - y*W*(
            b*L**3*G**2 + a*y*T*L*G + tau*y**2*T**2*b)
        N = top.cancel(0, times=3)
        chord(tag, y, floor_h(y, M), box, N, E)


def build():
    signs.clear()
    for n in range(5, 101):
        levels(n)
    tail()
    print("Reference curves: orders 5 to 100 and the full range n >= 100.")
    cover = large_kernel()
    small = {}
    for n in range(5, 9):
        h = F(18, 25)
        K = F(3, 2) if n == 5 else F(7, 4)
        small[str(n)] = low_kernel(n, h, K)
        low_chord(n, h, K)
    high_chord()
    count = sum(prod(d+1 for d in s["degrees"]) for s in signs.values())
    print(len(signs), "positive polynomials,", count, "strictly positive coefficients.")
    return dict(cover=cover, small_U=small, signs=signs)


signs = {}
if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--emit", action="store_true",
                        help="print the certificate as JSON after running the proof")
    args = parser.parse_args()
    with redirect_stdout(sys.stderr if args.emit else sys.stdout):
        cert = build()
    if args.emit:
        print(json.dumps(cert, sort_keys=True, indent=2))
    else:
        path = Path(__file__).with_name("certificate.json")
        assert cert == json.loads(path.read_text(encoding="ascii")), "Certificate mismatch"
        print("Exact scalar verification passed. Certificate reproduced.")
