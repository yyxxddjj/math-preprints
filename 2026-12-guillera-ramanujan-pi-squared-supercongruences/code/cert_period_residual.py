"""Certificate 2: Outward-rounded integer interval arithmetic verification of
the two-row real period linear system residual at u_* = -1/48.

Every interval [lo, hi] represents the exact rational closed interval
[lo / SCALE, hi / SCALE] with SCALE = 10^250. Uses only Python's standard
library.
"""
from fractions import Fraction as F
from math import isqrt, lcm, factorial
from functools import lru_cache

SCALE = 10**250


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
    return sum(F(sign**j, (2 * j + 1) * a ** (2 * j + 1)) for j in range(300))


pi = iv(16 * series(5, -1) - 4 * series(239, -1)) + err(F(1, 10**260))
log24 = iv(8 * series(3, 1) + 2 * series(5, 1)) + err(F(1, 10**260))


@lru_cache(None)
def zeta(k):
    n = 820
    m = lcm(*range(1, n + 1))
    v = [(m // j) ** k for j in range(1, n + 1)]
    total = 0
    for j in range(n):
        total = 2 * total + v[0]
        v = [a - b for a, b in zip(v, v[1:])]
    s = F(total, m**k * 2**n)
    return iv(s / (1 - F(1, 2 ** (k - 1)))) + err(F(1, 2 ** (n - 1)))


@lru_cache(None)
def H(n, k):
    return sum((F(1, j**k) for j in range(1, n + 1)), F(0))


def periods(j):
    out = [iv(0) for _ in range(5)]
    for n in range(135):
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
    return [x + err(F(1, 10**200)) for x in out]


def main():
    rows = [periods(j) for j in range(2)]
    det = rows[0][0] * rows[1][2] - rows[1][0] * rows[0][2]
    if not (-40_000_000 * SCALE < det.lo <= det.hi < -39_000_000 * SCALE):
        raise ArithmeticError("Determinant outside (-4e7, -3.9e7)")
    for j, (x, _, y, _, z) in enumerate(rows):
        r = 5 * x + 63 * y + 252 * z - 16 * pi * pi * (576, 1344)[j]
        if max(map(abs, (x.lo, x.hi, y.lo, y.hi))) >= 30_000 * SCALE:
            raise ArithmeticError("Coefficient exceeds 30000")
        if max(abs(r.lo), abs(r.hi)) * 10**197 >= SCALE:
            raise ArithmeticError("Residual exceeds 10^-197")
        print(f"Row {j} residual * 10^250:", r)
    print("Determinant certified in (-4e7, -3.9e7).")
    print("CERTIFICATE 2 PASSED.")


if __name__ == "__main__":
    main()
