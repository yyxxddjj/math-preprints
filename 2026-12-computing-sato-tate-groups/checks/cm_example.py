"""Check the two directions in the CM example over Q using exact point counts.

On y^2=x^3-x let J be multiplication by i. At p = 1 mod 4, Frobenius on
the 2-adic Tate module commutes with J and is a + bJ. Here 2a is its
trace and a^2+b^2 its determinant. For p=17 and 41 both possible signs
of b give the same class of (Frob_p-1)/4 modulo two. Squared Frobenius
at 5 gives a further check. The other tests check the trace moments and the
three-factor example over Q(t). These are finite arithmetic checks. Run with Python 3.10 or later.
"""

from collections import Counter
from itertools import product
from math import comb, isqrt


def trace(p):
    affine = sum((y * y - x**3 + x) % p == 0 for x, y in product(range(p), repeat=2))
    return p - affine


def power(x, n):
    a, b = 1, 0
    for _ in range(n):
        a, b = a * x[0] - b * x[1], a * x[1] + b * x[0]
    return a, b


def reduced_direction(p, exponent):
    t = trace(p)
    assert t % 2 == 0
    a = t // 2
    b = isqrt(p - a * a)
    assert a * a + b * b == p
    out = set()
    for sign in (1, -1):
        u, v = power((a, sign * b), exponent)
        assert (u - 1) % 4 == 0 and v % 4 == 0 and u * u + v * v == p**exponent
        out.add((((u - 1) // 4) % 2, (v // 4) % 2))
    assert len(out) == 1
    pair = out.pop()
    print(f"p={p:2}  #E={p + 1 - t:2}  trace={t:3}  power={exponent}  direction={pair}")
    return pair


def check_moments():
    # On the torus, the first cohomology has weights 1 and -1.
    # Integrate over that component by retaining the constant term.
    # Every positive power of the trace vanishes on the other component.
    coeff = Counter({0: 1})
    for n in range(1, 21):
        nxt = Counter()
        for j, v in coeff.items():
            nxt[j + 1] += v
            nxt[j - 1] += v
        coeff = nxt
        assert coeff[0] == (0 if n % 2 else comb(n, n // 2))
    print("Constant terms in trace powers through degree 20 verified.")


def three_factors():
    # Conjugation swaps each of the first two pairs independently.
    # The twist has the same connected action as the first pair.
    rows = [(a, 1 - a, b, 1 - b, a, 1 - a) for a, b in product(range(2), repeat=2)]
    # All rows have u1=u5, u2=u6, u1+u2=u3+u4.
    assert all(
        x[0] == x[4] and x[1] == x[5] and sum(x[:2]) == sum(x[2:4]) for x in rows
    )
    # The minor on rows (0,1,2) and columns (0,1,2) has determinant 1.
    (a, b, c), (d, e, f), (g, h, i) = (row[:3] for row in rows[:3])
    assert abs(a * (e * i - f * h) - b * (d * i - f * g) + c * (d * h - e * g)) == 1
    assert power((1, 1), 2) == (0, 2)
    assert 4 % 3 == 1  # (zeta^2)^2 = zeta
    # Each character changes one coordinate of the component label.
    masks = (4, 2, 1)
    for omit in (*masks, 0):
        seen = {0}
        for m in masks:
            if m != omit:
                seen |= {s ^ m for s in seen}
        assert len(seen) == (4 if omit else 8)
    print("Family: cocharacter rank 3 and component counts 8, 4, 4, 4 verified.")


def main():
    u = reduced_direction(17, 1)
    v = reduced_direction(41, 1)
    assert u == (0, 1) and v == (1, 1)
    assert reduced_direction(5, 2) == v
    span = {
        tuple((a * c + b * d) % 2 for c, d in zip(u, v))
        for a, b in product([0, 1], repeat=2)
    }
    assert len(span) == 4
    print(f"Span over F_2 = {sorted(span)}")
    check_moments()
    three_factors()


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Run without the -O option to enable exact checks.")
    main()
