"""第三族的有理平方类检验，整数和有理数运算。"""
from fractions import Fraction
from itertools import product
from math import isqrt


def powers(p, q):
    # 二次域以 Z²=d 表示，并显式验证幂表覆盖。
    squares = {x*x % p for x in range(1, p)}
    d = next(i for i in range(2, p) if i not in squares)

    def multiply(a, b):
        return ((a[0]*b[0]+d*a[1]*b[1]) % p, (a[0]*b[1]+a[1]*b[0]) % p)

    for i in range(1, p):
        g = i, int(q != p)
        x, seq = (1, 0), []
        for _ in range(q-1):
            seq.append(x)
            x = multiply(x, g)
            if x == (1, 0):
                break
        if len(seq) == q-1 and x == (1, 0):
            break
    else:
        raise ArithmeticError("生成元试取失败")

    exponent = {x: i for i, x in enumerate(seq)}
    if len(exponent) != q-1:
        raise ArithmeticError("幂表重复")
    # digits 为 1+χ(1-x)，other 为 z(1-z)^2 的原像数。
    digits, other = [], [0]*(q-1)
    for a, b in seq:
        v = ((1-a)**2-d*b*b if p != q else 1-a) % p
        digits.append(1 if v == 0 else 2 if v in squares else 0)
        if (a, b) != (1, 0):
            t = (1-a, -b)
            y = multiply(multiply((a, b), t), t)
            other[exponent[y]] += 1
    if sum(digits) != q-2 or sum(other) != q-2:
        raise ArithmeticError("列和错误")

    # 逐位非负系数卷积，保证无进位。
    width = ((q-2)**5).bit_length()//8 + 1
    span = 8*width*(q-1)
    low = (1 << span) - 1

    def packed(data):
        return int.from_bytes(b"".join(x.to_bytes(width, "little") for x in data), "little")

    def fold(x):
        return (x & low) + (x >> span)

    one = packed(digits)
    two = fold(one*one)
    four = fold(two*two)
    five = fold(four*packed(other)).to_bytes(width*(q-1), "little")
    offset = ((q-2)**5 - (q-2))//(q-1)
    sums = {}
    for r in range(2, p):
        j = exponent[(4*r*pow(27, -1, p) % p, 0)]
        sums[r] = int.from_bytes(five[j*width:(j+1)*width], "little") - offset - 1
    return sums


def candidates(p, first, second):
    # None 表示未施加条件，否则返回每种平方类的正整数代表，允许重复。
    possible = []
    for e, sign in product((1, -1, p, -p), (1, -1)):
        t = Fraction(first-e, p**2)
        s = Fraction(second-e*e, p**4)
        a = t-sign
        b = (t*t-s)/2-sign*a
        if abs(a) > 4 or b < 2*abs(a)-2 or b > 2+a*a/4:
            continue
        value = (2+b)**2-4*a*a
        if not value:
            return None
        if value < 0:
            raise ArithmeticError("负判别式")
        possible.append(value.numerator * value.denominator)
    if not possible:
        raise ArithmeticError("缺少保留行")
    return tuple(possible)


def intersect(previous, test):
    if previous is None:
        return test
    if test is None:
        return previous
    return tuple(x for x in previous if any(isqrt(x*y)**2 == x*y for y in test))


def table(p):
    a, b = powers(p, p), powers(p, p*p)
    result = {1: None}
    for r in range(2, p):
        result[r] = candidates(p, a[r], b[r])
    return result


def run():
    entries = {p: table(p) for p in (5, 7, 11, 13, 19, 23, 37, 73)}

    for disc in (1, 3):
        triples = set(product((1, -1), range(6), range(6)))
        for p in (7, 13, 19, 37):
            valid = {r*pow(n, 6, p) % p for r, test in entries[p].items()
                     if intersect((disc,), test) for n in range(1, p)}
            triples = {(sg, i, j) for sg, i, j in triples if sg*2**i*3**j % p in valid}
        print("六次检验", disc, sorted(triples))

    triples = {t: None for t in product((1, -1), range(72), range(72))}
    for p in (5, 7, 13, 19, 37, 73):
        kept = {}
        for (sg, i, j), possible in triples.items():
            r = (sg*pow(2, i, p)*pow(3, j, p)) % p
            possible = intersect(possible, entries[p][r])
            if possible is None or possible:
                kept[(sg, i, j)] = possible
        triples = kept
        print("幂格剩余", p, len(triples))
    print("模36余项", sorted({(sg, i%36, j%36) for sg, i, j in triples}))
    print("负三的负九次", intersect(*(entries[p][-pow(3, -9, p) % p] for p in (11, 23))))


if __name__ == "__main__":
    run()

