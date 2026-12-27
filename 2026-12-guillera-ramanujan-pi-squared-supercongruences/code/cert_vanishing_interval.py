"""Certificate 1: Outward-rounded integer interval arithmetic verification of
the vanishing-sphere cofactor vector h' and second-order period reading at
u_* = -1/48.

Every interval [lo, hi] represents the exact rational closed interval
[lo / SCALE, hi / SCALE] with SCALE = 10^75. Uses only Python's standard
library.
"""
from fractions import Fraction as F
from math import isqrt, comb, factorial
from itertools import permutations
from functools import lru_cache, reduce
from operator import mul

SCALE = 10**75


class I:
    def __init__(self, lo, hi):
        if not isinstance(lo, int) or not isinstance(hi, int) or hi < lo:
            raise ArithmeticError("Invalid interval endpoints")
        self.lo, self.hi = lo, hi

    def __add__(self, y):
        y = iv(y)
        return I(self.lo + y.lo, self.hi + y.hi)

    __radd__ = __add__

    def __neg__(self):
        return I(-self.hi, -self.lo)

    def __sub__(self, y):
        return self + (-iv(y))

    def __rsub__(self, y):
        return iv(y) + (-self)

    def __mul__(self, y):
        y = iv(y)
        ends = [a * b for a in (self.lo, self.hi) for b in (y.lo, y.hi)]
        return I(min(ends) // SCALE, -((-max(ends)) // SCALE))

    __rmul__ = __mul__

    def __truediv__(self, y):
        y = iv(y)
        if y.hi < 0:
            return (-self) / (-y)
        if y.lo <= 0:
            raise ArithmeticError("Division by interval containing zero")
        return self * I(SCALE**2 // y.hi, -((-SCALE**2) // y.lo))

    def sqrt(self):
        if self.lo <= 0:
            raise ArithmeticError("Square root of non-positive interval")
        return I(isqrt(self.lo * SCALE), isqrt(self.hi * SCALE) + 1)

    def __repr__(self):
        return f"[{self.lo}, {self.hi}]"


def iv(x):
    if isinstance(x, I):
        return x
    y = F(x) * SCALE
    return I(y.numerator // y.denominator, -((-y.numerator) // y.denominator))


def err(r):
    return I(-iv(r).hi, iv(r).hi)


def series(a, sign):
    return sum(F(sign**j, (2 * j + 1) * a ** (2 * j + 1)) for j in range(100))


pi = iv(16 * series(5, -1) - 4 * series(239, -1)) + err(F(1, 10**80))
log24 = iv(8 * series(3, 1) + 2 * series(5, 1)) + err(F(1, 10**80))


@lru_cache(None)
def zeta(k):
    s = F(0)
    for j in range(215):
        s += sum(F((-1) ** t * comb(j, t), (t + 1) ** k) for t in range(j + 1)) / 2 ** (j + 1)
    return iv(s / (1 - F(1, 2 ** (k - 1)))) + err(F(1, 2**214))


@lru_cache(None)
def H(n, k):
    return sum((F(1, j**k) for j in range(1, n + 1)), F(0))


def periods(j):
    out = [iv(0) for _ in range(5)]
    for n in range(40):
        factor = F(
            12 * (-1) ** n * factorial(3 * n) * factorial(4 * n),
            (48 * 6912) ** n * factorial(n) ** 7,
        )

        def correction(k):
            return 7 * H(n, k) - 3**k * H(3 * n, k) - 4**k * H(4 * n, k)

        x = 4 * log24 + correction(1)
        y = -(2 * j + 1) * pi
        a, b, c = [
            (zeta(k) * ((-1) ** k * (7 - 3**k - 4**k)) + correction(k)) / k
            for k in (2, 3, 4)
        ]
        r2 = x * x - y * y
        i2 = 2 * x * y
        r3 = x * r2 - y * i2
        i3 = x * i2 + y * r2
        r4 = r2 * r2 - i2 * i2
        i4 = 2 * r2 * i2
        A2 = a + r2 / 2
        A3 = b + x * a + r3 / 6
        B3 = y * a + i3 / 6
        A4 = c + x * b + a * a / 2 + r2 * a / 2 + r4 / 24
        B4 = y * b + i2 * a / 2 + i4 / 24
        terms = (A4, B4, n * A4 - A3, n * B4 - B3, n * n * A4 - 2 * n * A3 + A2)
        for k in range(5):
            out[k] += terms[k] * factor
    return [x + err(F(1, 10**47)) for x in out]


def det(M):
    n = len(M)
    ans = 0
    for p in permutations(range(n)):
        parity = sum(p[i] > p[j] for i in range(n) for j in range(i + 1, n))
        ans += (-1) ** parity * reduce(mul, (M[i][p[i]] for i in range(n)))
    return ans


def main():
    rows = list(zip(*(periods(j) for j in range(5))))
    cof = [(-1) ** j * det([r[:j] + r[j + 1 :] for r in rows[:4]]) for j in range(5)]
    if cof[0].hi < 0:
        cof = [-a for a in cof]
    if cof[0].lo <= 0:
        raise ArithmeticError("Leading cofactor not certified strictly positive")
    G = (2, 7, 28, 83, 202)
    norm = sum(cof[i] * cof[j] * G[abs(i - j)] for i in range(5) for j in range(5))
    h = [v / norm.sqrt() for v in cof]
    target = (215, -482, 552, -302, 65)
    print("Leading cofactor w_0 * 10^75:", cof[0])
    print("Squared G-norm w^t G w * 10^75:", norm)
    for i, v in enumerate(h):
        diff = v * 1296 - 6 * target[i]
        print(f"Scaled error (1296*h'_{i} - 6*a0_{i}) * 10^75:", diff)
        if max(abs(diff.lo), abs(diff.hi)) * 10**16 >= SCALE:
            raise ArithmeticError("Coordinate error exceeds bound")
    second = sum(v * w for v, w in zip(h, rows[4])) / (pi * pi)
    print("Re(P_2 . h') / pi^2 * 10^75:", second)
    if second.lo <= 13 * SCALE or second.hi >= 14 * SCALE:
        raise ArithmeticError("Second-order reading outside (13, 14)")
    print("CERTIFICATE 1 PASSED.")


if __name__ == "__main__":
    main()
