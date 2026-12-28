"""Finite checks for Integral Refinements of Kato's Cyclotomic Main Conjecture at 2.

Run with python3 verify.py (Python 3.9+, standard library only).
This checks the numerical certificates and small local enumerations, not
the class field theory, cohomology or analytic counting theorems.
"""
from fractions import Fraction as Q
from itertools import product
from math import isqrt, pi, prod


def check(statement):
    if not statement:
        raise ArithmeticError("a finite check failed")


def norm_checks():
    roots = [a for a in range(16) if (a**3 + 2*a + 1) % 16 == 0]
    check(roots == [13])
    a = roots[0]
    check(-a % 4 == 3 and (1 + a*a)//2 % 8 == 5)
    # Multiply the conjugate pairs in Z[z]/(z^4+1), first over Z[i].
    units = set()
    for a, b, c, d in product(range(8), repeat=4):
        real, imag = a*a - c*c + 2*b*d, 2*a*c - b*b + d*d
        value = (real*real + imag*imag) % 8
        if value % 2:
            units.add(value)
    check(units == {1})
    print("Discriminant -59: root 13 mod 16, odd norms 1 mod 8 (4096 trials).")


def curve_checks():
    def mul(x, y):  # In the basis (1, theta, theta^2) with theta^3=2.
        z = [0]*3
        for i, a in enumerate(x):
            for j, b in enumerate(y):
                k, r = divmod(i+j, 3)
                z[r] += (2**k)*a*b
        return tuple(z)

    for t in range(1, 31):
        x = (0, 1, t)
        A, B = -6*t, -2-4*t**3
        check(mul(mul(x, x), x) == (-B, -A, -A*t))
        disc = -4*A**3 - 27*B**2
        check(disc == -108*(1-2*t**3)**2)
        check(Q(-1728*4*A**3, disc) == Q(-13824*t**3, (1-2*t**3)**2))
        if t == 1:
            check(16*disc == -1728)
    for p, target, split in [(5, 8, True), (7, 5, False)]:
        # Sum the number of solutions in y separately for each x.
        count = 1 + sum(1 for x, y in product(range(p), repeat=2)
                        if (y*y - x**3 + 6*x + 6) % p == 0)
        trace = p+1-count
        discr = trace**2-4*p
        check(count == target and trace % p and discr % 13)
        check((pow(discr, 6, 13) == 1) == split)
        print(f"E*: p={p}, points={count}, trace={trace}, discriminant={discr}.")
    for p in (7, 13, 19):
        check(all((x**3-2) % p for x in range(p)))


def count_at_prime(m, b, p):
    """Return counts modulo p^2. Handle the chart at infinity separately."""
    maximal = ramified = inert = total = 0
    square = p*p
    for c, d in product(range(square), repeat=2):
        if not any(x % p for x in (m, b, c, d)):
            continue
        infinity = m % p == 0
        if m % square == 0 and b % p == 0:
            continue
        finite = double = rejected = False
        triple = infinity and b % p == c % p == 0
        for r in range(p):
            value = ((m*r+b)*r+c)*r+d
            if value % p:
                continue
            finite = True
            if (3*m*r*r+2*b*r+c) % p:
                continue
            double = True
            triple |= (3*m*r+b) % p == 0
            rejected |= value % square == 0
        if not rejected:
            maximal += 1
            ramified += int(triple or double)
            inert += int(not (infinity or finite))
            total += int(triple)
    return tuple(Q(i, p**4) for i in (maximal, ramified, inert, total))


def local_checks():
    for m in (1, 3, 5, 7):
        for b in range(2):
            good, _, inert, total = count_at_prime(m, b, 2)
            check((good, inert, total) == (Q(3, 4), Q(1, 4), Q(1, 8)))
            check(count_at_prime(2*m, b, 2)[3] == (Q(1, 4) if b == 0 else 0))
    for p in (3, 5, 7, 11, 13):
        for b in range(9 if p == 3 else p):
            check(count_at_prime(1, b, p)[0] == 1-Q(1, p*p))
            good, suff, _, _ = count_at_prime(p, b, p)
            check(good == 1-Q(1, p*p) and suff/good == Q(1, p+1))
    for m in (3, 5, 6, 10, 15, 30, 41, 82):
        for b, c, d in product(range(0, 3*m, 3), range(-4, 5), range(-3, 4)):
            A, B = m*c-b*b//3, m*m*d - m*c*(b//3) + 2*(b//3)**3
            I, J = b*b-3*m*c, -2*b**3+9*m*b*c-27*m*m*d
            disc = b*b*c*c-4*m*c**3-4*b**3*d-27*m*m*d*d+18*m*b*c*d
            check(-4*A**3-27*B**2 == m*m*disc)
            check(max(4*abs(I)**3, J*J) == 27*max(4*abs(A)**3, 27*B*B))
    print("Local measures, trace slices, heights and discriminants agree.")


def density_checks():
    # Euler product proof. Alternating bounds for Machin's formula.
    upper = 16*sum(Q((-1)**k, (2*k+1)*5**(2*k+1)) for k in range(5))
    upper -= 4*(Q(1, 239)-Q(1, 3*239**3))
    check(upper**2 < Q(987, 100))
    partial = prod(1+Q(1, p*p*(p+1)) for p in (3, 5, 7, 11, 13, 17))
    tail_bound = partial/(1-Q(1, 4*17**2))
    check(tail_bound == Q(12026514670369, 11569285728000) < Q(10396, 10000))
    short = Q(13, 12)*(1+Q(1, 32)+Q(1, 243))
    hand = short*Q(600, 4935)*(Q(1200, 987)-Q(10396, 10000))
    check(hand == Q(15168703927, 631261512000) > Q(3, 125))
    # Independent divisor-sum method: for squarefree n, a_n = sigma(n).
    terms = []
    for n in range(3, 642, 2):
        if any(n % (j*j) == 0 for j in range(2, isqrt(n)+1)):
            continue
        sigma = sum(d for d in range(1, n+1) if n % d == 0)
        terms.append(Q(sigma-1, sigma*n*n))
    check(len(terms) == 258)
    check(sum(terms[:18]) == Q(37734746227050474023, 224500184451457714800))
    floors = sum(int(10**7*x) for x in terms)
    check(floors == 1761844)
    scale = short+Q(13, 12*5**5)
    certificate = scale*Q(floors, 10**7)*Q(6*49, 5*484)
    check(certificate == Q(7061239592341207, 294030000000000000) > Q(3, 125))
    print(f"Euler product certificate: {hand} > 3/125.")
    print(f"Finite certificate ({len(terms)} terms): {certificate} > 3/125.")
    print(f"Unrounded finite lower bound: {120*float(scale*sum(terms))/pi**2:.9f}%.")


if __name__ == "__main__":
    norm_checks()
    curve_checks()
    local_checks()
    density_checks()
