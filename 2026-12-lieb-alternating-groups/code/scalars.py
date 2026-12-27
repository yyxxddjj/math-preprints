"""Rational enclosures for the trace intervals and analytic constants."""
from fractions import Fraction as Q
from functools import lru_cache
from math import factorial, isqrt, prod

from bounds import BASE, DECAY, INV_E, SQUARE, TRACE, X0, delta, direct, gap, multiplier2, spectral

if not __debug__:
    raise SystemExit("Assertions must be enabled.")


def series(x):
    assert 1 <= x <= 2
    t = (x-1)/(x+1)
    value = sum(2*t**j/j for j in range(1, 50, 2))
    return value, value + 2*t**51/(51*(1-t*t))


@lru_cache(None)
def logs(x):
    """Enclose log(x) using powers of two and 25 odd terms."""
    y = Q(x)
    assert y > 0
    shift = y.numerator.bit_length() - y.denominator.bit_length()
    y /= Q(2)**shift
    if y < 1:
        y *= 2
        shift -= 1
    l, u = series(y)
    a, b = series(Q(2))
    return l+min(shift*a, shift*b), u+max(shift*a, shift*b)


def lo(x):
    return logs(x)[0]


def hi(x):
    return logs(x)[1]


def sqrt_up(x):
    x = Q(x)
    scale = 10**12
    return Q(isqrt(x.numerator*scale**2 // x.denominator)+1, scale)


# Each entry specifies H, x, d and 100p. Intervals share their endpoints.
# Zero denotes no upper endpoint, no local deletion test or no tangent.
BANDS = {
    27: [(6, ".60", ".10", 0), (0, ".19", 0, 52)],
    35: [(7, ".46", ".07", 0), (0, ".19", 0, 51)],
    36: [("2.7", "2.90", ".15", 0), ("3.3", "2.50", ".14", 71),
         ("3.7", "2.30", ".13", 68), ("4.1", "2.08", ".13", 66),
         ("4.75", "1.80", ".12", 64), ("5.75", "1.37", ".10", 61),
         (8, ".82", ".09", 57), (0, ".19", 0, 50)],
    49: [("8.5", "1.40", ".08", 53), (10, "1.05", ".075", 53),
         (11, ".48", ".05", 53), (0, ".19", 0, 53)]
}


def trace_test(n, x, d, upper):
    assert 0 < d < Q(3, 13) and n*d > x
    y = 5*d/(3*(1-d))
    for k in range(1+x//d):
        m, z = n-k, x-k*d
        assert m >= 5 and z >= 0 and y < Q(1, 2)
        tau = (1+2*y)/(1-2*y)*(4*z+(m-5)*d)/(3*(1-d))
        bound = (2+tau+sqrt_up(tau*(tau+4)))/2
        assert m*m/(m+n*(1+sqrt_up(z*bound/(1-d)))) > upper, (n, k, upper)


def log_factor(h, lower, point):
    if not point:
        return Q(0)
    e = int(h[-1] == 1)
    w = 2*len(h)-e
    k = sum(h)-w
    p = Q(point, 100)
    a = sum((1-i)*p**i/(i+1) for i in range(26))
    c = sum(i*p**(i-1)/(i+1) for i in range(1, 26))
    assert a >= 0 and 0 < 2*c < k
    v = Q(k+4, k+5)
    z = k/v+a+2*c*v
    return (2*(k*hi(v) + a*(v-lower)+c*v**2+z*(1-v)-1-lo(z*spectral(k)))
            + w*hi(DECAY/c))


def square():
    """The low-trace eighths of the U range for the seven-by-seven square."""
    assert direct(SQUARE)*300000**2 < Q(1, 4)
    for j in range(8):
        u = j+1
        # Coefficient of exp((8-u)z)*(1-z)^(-u).
        h = sum(Q(prod(range(u, u+i))*(8-u)**(7-i), factorial(i)*factorial(7-i))
                for i in range(8))
        price = max(8, DECAY*j, 6+Q(5, 4)*j)
        ratio = 2*BASE**49*(h*factorial(7)**2/7**7)**7/factorial(49)
        assert hi(ratio) < price, j


def trace_bands():
    square()
    for h in sorted(TRACE | {SQUARE}, key=sum):
        n = sum(h)
        m2 = 300000**2 if n == 49 else multiplier2(n)
        lower = Q(8 if n == 49 else 0)
        bands = BANDS[n]
        for index, (upper, x, d, point) in enumerate(bands):
            upper, x, d = map(Q, (upper, x, d))
            if upper:
                assert upper > lower
                trace_test(n, x, d, upper)
            else:
                assert index == len(bands)-1 and x == X0 and d == 0
            budget = lo((gap(n)*x)**2/(m2*direct(h)))
            assert budget-log_factor(h, lower, point) > Q(18, 1000), (h, lower)
            lower = upper
        assert lower == 0
    print("Trace comparisons: 16 bands and 8 low-trace intervals")


def constants():
    assert lo(Q("2.72")) > 1 > hi(1/INV_E)
    assert sum(Q(1, j) for j in range(1, 1025))-lo(1024) < Q(".578")
    assert lo(BASE) > Q("1.578") and lo(Q(58, 5)) > DECAY
    assert lo(Q(7, 2)) > Q(5, 4) and lo(2) > Q(11, 16)
    assert hi(Q(1139, 1000)) < Q(327, 2500)
    assert (4*INV_E/DECAY*Q(16, 27))**2*Q("1.36") < Q(".42")**2
    assert Q(27, 16)*max(1, 2*Q("2.72")*INV_E/DECAY) < 4
    assert Q(".42")**4*91 > 1
    beta = Q(139, 2500)
    assert beta/(10*(4+beta)) > Q(1, 34*122)
    b = Q(77, 2000)
    assert 40*b > 1+4*b/212**2
    assert Q(77, 323) > Q(4, 17)
    for n in [91, 212]:
        assert (n*Q(2)**(3-n))**2 * multiplier2(n) < (4*delta(n))**2
        assert Q((n+1)**2, n*(n-1))**2 < 2
    # Induction for the dimension and the two uniform comparisons at 640.
    assert Q(6*64, 67) > 2*Q("2.72")
    assert Q(4**4, 3**3) > Q(7, 4)**4
    assert Q(7, 4)**64 > 65*64**5*12
    assert 6*lo(Q(7, 4)) > 1
    n = 640
    assert Q(3, 32)+Q(1, 4*n)+Q(8, 3*n) < Q(1, 10)
    assert Q(5, 4)/(Q(3, 8)-Q(2, n)) < Q("3.4")
    assert Q(8**8, 3**3*5**5) > Q("1.936")**8
    assert Q("4.1")**2 * 2 < 36 and 6*(n+1) < 7*n
    assert lo(Q(".42"))+lo(n)/4 > Q(1, 2)
    loss = sqrt_up(n)*(hi(Q(".42"))+hi(n)/4)
    target = (n*(hi(BASE/2)+hi(2)/2)+loss+hi(2*10**7)+2*hi(n)-13*lo(2))
    assert n*(lo(10)-1)-target > 4
    assert n*lo(Q("3.872"))-hi(7)-Q("5.4")*hi(n)-target > 1
    assert 48*10**7*n**4 < 2**(5*n//32) and Q(4, n) < Q(5, 32)*lo(2)
    # Exponential rate and effective bound.
    c = Q(3, 4)*hi(2)+Q(327, 10000)
    assert Q(3, 4)*lo(2)+Q(327, 10000) > hi(Q("1.7376"))
    assert lo(12)-1-hi(BASE/2) > Q(".599") and c < Q(".569")
    assert loss < Q(".030")*n
    assert 8*lo(n)**2 > 40
    assert Q(4, 3)/(Q(1, 3)-Q(2, n)) < Q("4.1")
    assert 16*lo(Q(3, 2)) > Q("5.6")
    assert (16*lo(Q(3, 2))-Q("5.6"))*lo(n)-8*hi(Q(3, 2))**2 > hi(4)
    assert hi(Q(3, 4))+Q(327, 10000) < 0
    for m in (3, 26):
        assert 8*lo(m)**2 > c*m
    for m in (26, 639):
        assert 8*lo(m)**2 > (c-lo(2)/2)*m+13*hi(2)
    n = 30000
    assert Q(327, 10000)*n > 8*hi(n)**2+2*hi(n)+hi(25*10**7)
    assert Q(327, 10000) > (16*hi(n)+2)/n
    assert 3*hi(n)+(10-n)*lo(10) < -Q(3, 4)*n*hi(2)
    assert Q(3, n)+Q(3, 4)*hi(2) < lo(10)
    print("Analytic constants and lower endpoints: passed")


def two_modes():
    """Check the polynomial table for the two-direction estimate by interpolation."""
    rows = ((75, 605, 940, 460, 425, 375),
            (273, 3335, 10090, 12750, 6725, 875),
            (90, 1290, 3900, 4700, 2250, 250))
    for u in range(6):
        t = Q(1+5*u, 5+5*u)
        p, q, ell = (1+t)/2, (1-t)/2, 1+t
        for a in range(3):
            d = ell/(a+1+ell)
            const = t*t+a*(2*p*(t+Q(1, 5))-ell*p*p)
            disc = 4*d*const-(2*(t-Q(1, 5))+q*d)**2
            table = sum(a**i * u**j * rows[i][j] for i in range(3) for j in range(6))
            assert 3125*(1+u)**5*(a+1+ell)**2*disc == 8*table > 0
    print("Two-direction polynomial: all 18 interpolation points agree")


def run():
    two_modes()
    constants()
    trace_bands()


if __name__ == "__main__":
    run()
