"""Exact finite checks for the cubic example. Python 3, no dependencies."""
from fractions import Fraction
from itertools import product
import json

if not __debug__:
    raise SystemExit("Run this verification without -O.")

# Triples in the power basis of Z[t], t^3 = t + 1.
ONE, T, T2 = (1, 0, 0), (0, 1, 0), (0, 0, 1)


def add(*xs):
    return tuple(sum(row) for row in zip(*xs))


def scale(n, u):
    return tuple(n*x for x in u)


def mul(u, v):
    x, b, c = u
    y, e, f = v
    return (x*y+b*f+c*e, x*e+b*y+b*f+c*e+c*f, x*f+b*e+c*y+c*f)


def dot(u, v):
    return sum(x*y for x, y in zip(u, v))


def cross(u, v):
    x, y, z = u
    a, b, c = v
    return y*c-z*b, z*a-x*c, x*b-y*a


def norm(u):
    return dot(u, cross(mul(u, T), mul(u, T2)))


def trace(u):
    return dot(u, (3, 0, 2))


def candidates(bounds):
    """Invert the trace matrix and discard nonintegral answers."""
    for x in product(*(range(-b, b+1) for b in bounds)):
        num = [dot(x, row) for row in ((5, -6, 4), (-6, -2, 9), (4, 9, -6))]
        if all(a % 23 == 0 for a in num):
            v = tuple(a//23 for a in num)
            assert tuple(trace(mul(v, t)) for t in (ONE, T, T2)) == x
            yield v


def cubic(x):
    return x**3-x-1


lo, hi = Fraction(13247, 10000), Fraction(13248, 10000)
assert cubic(lo) < 0 < cubic(hi)


def real_bounds(v):
    x, b, c = v
    lin, quad = (b*lo, b*hi), (c*lo**2, c*hi**2)
    return x+min(lin)+min(quad), x+max(lin)+max(quad)


def roots_mod(p):
    return [a for a in range(p) if cubic(a) % p == 0]


delta = add(mul(T2, T2), scale(-4, ONE))
assert delta == (-4, 1, 1) and norm(delta) == -19
assert roots_mod(2) == roots_mod(3) == []
assert roots_mod(19) == roots_mod(11) == [6]
assert (6**4-4) % 19 == 0
assert (6**4-4) % 11 == 5 and pow(5, 5, 11) == 1
assert next(j for j in range(1, 19) if pow(6, j, 19) == 1) == 9

box1 = list(candidates((3, 3, 4)))
box2 = list(candidates((6, 7, 7)))
assert (len(box1), len(box2)) == (19, 125)
base = [v for v in box1 if norm(v) == 1
        and real_bounds(v)[1] >= 1 and real_bounds(v)[0] <= hi]
relative = [v for v in box2 if norm(add(mul(v, v), scale(-4, ONE))) == -19]
assert set(base) == {ONE, T}
s2 = add(mul(T2, T2), scale(-2, ONE))
assert set(relative) == {T2, s2, scale(-1, T2), scale(-1, s2)}

# Relative norm of x + z*y for y + y^(-1) = t^2.
x, z = (-2, 0, 2), (0, 1, -1)
assert add(mul(x, x), mul(z, z), mul(T2, mul(x, z))) == T
S = [scale(2, ONE), T2]
for j in range(2, 21):
    S.append(add(mul(T2, S[-1]), scale(-1, S[-2])))
assert S[5] == (-2, -5, 4)
assert S[10] == (-38, -4, 25)
assert S[20] == (1242, 729, -1259)


# Compute a field norm of a polynomial coefficient by coefficient.
# The determinant is trilinear in the columns of the multiplication matrix.
def polynomial_norm(coeff):
    out = [0]*(3*(len(coeff)-1)+1)
    for i, j, k in product(range(len(coeff)), repeat=3):
        out[i+j+k] += dot(coeff[i], cross(mul(T, coeff[j]), mul(T2, coeff[k])))
    return out


# s_i = S[5](t_i). For the pair excluding s_i, the sum is 2-s_i and
# the product is 31-s_i*(2-s_i) by the elementary symmetric functions.
s = S[5]
assert polynomial_norm([scale(-1, s), ONE]) == [59, 31, -2, 1]
u = add(scale(2, ONE), scale(-1, s))
v = add(scale(31, ONE), scale(-1, mul(s, u)))
mid = add(mul(u, u), scale(-2, v), scale(-2, ONE))
coeff = polynomial_norm([ONE, scale(-1, v), mid, scale(-1, v), ONE])
left = [1, -31, -240, -1472, -9061, -70473, -110711]
assert coeff == left + left[-2::-1]


def evaluate(x):
    return sum(a*x**j for j, a in enumerate(coeff))


lower = Fraction("0.0260185153577771348155")
upper = Fraction("0.0260185153577771348156")
assert evaluate(lower) > 0 > evaluate(upper)


# Verify the rational extraction formula over k[Z] modulo the two
# quartics involving the chosen t. Coefficients are in ascending order.
ZERO = (0, 0, 0)


def plus(*polys):
    return [add(*(q[i] for q in polys if i < len(q)))
            for i in range(max(map(len, polys)))]


def minus(poly):
    return [scale(-1, c) for c in poly]


def times(f, g):
    h = [ZERO]*(len(f)+len(g)-1)
    for i, fi in enumerate(f):
        for j, gj in enumerate(g):
            h[i+j] = add(h[i+j], mul(fi, gj))
    return h


def remainder(f, g):
    assert g[-1] == ONE
    h = f[:]
    while len(h) >= len(g):
        h = plus(h, minus([ZERO]*(len(h)-len(g))+times(g, [h[-1]])))
        assert h.pop() == ZERO
    return h


# For s' = s_2 or s_3, its quartic is A + B*s'.
b, d = u, v
A = [ONE, ZERO, add(mul(s, s), scale(-2, ONE), scale(-1, d)), ZERO, ONE]
B = [ZERO, scale(-1, s), b, scale(-1, s)]
F = plus(times(A, A), times([b], times(A, B)), times([d], times(B, B)))
assert len(F) == 9 and F[-1] == ONE
assert not any(c != ZERO for c in remainder([scale(i, ONE) for i in coeff], F))

# U = M/D with s' = -A/B. The proof gives D(V) nonzero.
M = minus(plus([ZERO]+A, [ZERO, ZERO]+times([s], B)))
D = times([ONE, ZERO, scale(-1, ONE)], B)
assert any(c != ZERO for c in remainder(D, F))
for j in (1, 2, 4):
    # Trace relation for U, U^2 and U^4.
    test = plus(times(M, M), minus(times([S[5*j]], times(M, D))), times(D, D))
    assert all(c == ZERO for c in remainder(test, F))
    M, D = remainder(times(M, M), F), remainder(times(D, D), F)



# Coordinates on q in the ordered basis (19,t-6,t^2+2).
def field(v):
    x, b, c = v
    return 19*x-6*b+2*c, b, c


a0, b0 = (114, -47, 22), (-38, 15, -7)
alpha, beta = (0, 7, 15), (0, 22, 47)
gamma = cross(a0, b0)
h = (-3, 2, 4)
assert field(gamma) == scale(-19, h)
assert dot(h, (1, 6, 36)) % 19 == 1
assert tuple(x % 11 for x in h) == tuple(4*x % 11 for x in (2, 6, 1))
assert dot(h, (1, 6, 36)) % 11 != 0
t9 = ONE
for _ in range(9):
    t9 = mul(t9, T)
matrix = ((20, -5, 4), (76, -19, 15), (57, -14, 11))
for e in (ONE, T, T2):
    w = tuple(dot(row, e) for row in matrix)
    assert field(w) == mul(t9, field(e)) and dot(a0, w) == dot(b0, e)
assert [(dot(a0, e), dot(b0, e)) for e in (alpha, beta, gamma)] == [
    (1, 0), (0, 1), (0, 0)]
assert dot(cross(alpha, beta), gamma) == 1
assert -57 + 57*hi - 38/hi < 0 < -190 + 209*lo - 114/lo
print(json.dumps({
    "integral_trace_box_counts": [len(box1), len(box2)],
    "positive_unit_candidates": base,
    "relative_trace_candidates": relative,
    "power_traces": {j: S[j] for j in (5, 10, 20)},
    "squared_modulus_polynomial_low_to_high": coeff,
    "rational_isolation_interval": [str(lower), str(upper)],
    "rational_extraction_traces_verified": [5, 10, 20],
    "lattice_columns": [alpha, beta, gamma]
}, indent=2))
