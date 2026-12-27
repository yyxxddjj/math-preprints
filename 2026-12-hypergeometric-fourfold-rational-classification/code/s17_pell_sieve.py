"""第四族的有限候选和整数四页轨道核算。与 s17_mixed_sieve.py 放在一起。"""
from itertools import product
from math import lcm, isqrt
from functools import lru_cache
from s17_mixed_sieve import table, joint, parameter_sets, numtest


primes = (5, 7, 11, 13, 17, 19, 23, 29, 31, 37)
units = {2:(3, 2), 3:(2, 1), 6:(5, 2), 12:(7, 2), 18:(17, 4)}
small = (1, 2, 3, 6)


@lru_cache(None)
def admissible(p, m, exclude_three):
    w = m * (16-m)**3 % p
    if exclude_three and p % 12 == 1 and not w:
        return ()
    r = 6912 * pow(w, -1, p) % p if w else 0
    if p == 5 and r == 1:
        return (6,)
    return table(p)[r]


def finite_four():
    for m in range(-9,26):
        if m in (0,4,16):
            continue
        choices = None
        for p in primes:
            choices = joint(choices, admissible(p, m % p, True))
        if choices != ():
            raise ArithmeticError("小整数未排除",m)
    print("四页小整数无余项")


def cycle(p, a, b, x0, y0):
    # 乘以 A+B√(ab)，作用在 x√a + y√b 上。
    A,B = units[a*b]
    start = (x0 % p, y0 % p)
    x,y = start
    seq = []
    while True:
        seq.append((x,y))
        x,y = (A*x+b*B*y) % p, (a*B*x+A*y) % p
        if (x,y) == start:
            return seq
        if len(seq) >= p*p:
            raise ArithmeticError("周期错误")


def first_test(a,b,x,y,positive):
    # 当前模数下的合格下标、每一下标的判别式候选。None 代表无限制。
    live = {0:None}
    modulus = 1
    for p in primes:
        seq = cycle(p,a,b,x,y)
        values = []
        for X,_ in seq:
            m = a*X*X if positive else 16-a*X*X
            values.append(admissible(p,m % p,True))
        period = len(seq)
        step = lcm(modulus,period)
        kept = {}
        for k,previous in live.items():
            for j in range(k,step,modulus):
                new = joint(previous,values[j % period])
                if new is None or new:
                    kept[j] = new
        live,modulus = kept,step
        if not live:
            return p,0
        if (positive and a == 1 and (x,y) == (4,0) and modulus % 6 == 0
                and all(j % 6 == 0 for j in live)):
            return p,6
    raise ArithmeticError("第一种筛未闭合")


def all_first_tests():
    for a,b in product(small, repeat=2):
        if a*b not in units:
            continue
        A,B = units[a*b]
        if A*A - a*b*B*B != 1:
            raise ArithmeticError("基本单位错误")
        for x in range(1,4*A+1):
            if a*x*x >= 16*A*A or (a*x*x-16)%b != 0:
                continue
            t = (a*x*x-16)//b
            if t<0 or isqrt(t)**2 != t:
                continue
            y = isqrt(t)
            print("第一种",a,b,x,y,*(first_test(a,b,x,y,sg) for sg in (True,False)))


def second_test(d,b):
    live = [0]
    modulus = 1
    for p in primes:
        seq = cycle(p,1,d,1,0)
        squares = {j*j % p for j in range(p)}
        valid = []
        for C,H in seq:
            m = (20+8*H if d==2 else 20-4*(C+3*H)) % p
            valid.append(b*(16-m) % p in squares and
                         bool(joint((3,),admissible(p,m,False))))
        period = len(seq)
        step = lcm(period,modulus)
        live = [j for k in live for j in range(k,step,modulus) if valid[j % period]]
        modulus = step
        if not live:
            return p,0
        if d==3 and modulus % 12 == 0 and all(j % 12 in (0,1) for j in live):
            return p,12
    raise ArithmeticError("第二种筛未闭合")


def main():
    A,B,C = parameter_sets()
    final = numtest(A|B|C, primes[:6])
    print("有限余项",sorted(final.items()))
    finite_four()
    all_first_tests()
    for d in (2,3):
        print("第二种",d,[second_test(d,b) for b in (-6,-3,-2,-1,1,2,3,6)])


if __name__ == "__main__":
    main()

