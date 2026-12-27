"""Exact checks for the rank, determinant and moment statements. Python 3.10+."""
from functools import lru_cache
from itertools import combinations, permutations, product
from math import gcd, isqrt
from random import Random

rng = Random(38720261227)
zero = (0, 0, 0, 0)
one = (1, 0, 0, 0)
units = [tuple(s * int(i == j) for i in range(4)) for j in range(4) for s in (-1, 1)]


def mul(q, r):
    a, b, c, d = q
    e, f, g, h = r
    return (a*e-b*f-c*g-d*h, a*f+b*e+c*h-d*g, a*g-b*h+c*e+d*f, a*h+b*g-c*f+d*e)


def scale(n, q):
    return tuple(n*a for a in q)


def conj(q):
    return (q[0], -q[1], -q[2], -q[3])


def qrank(matrix):
    """Right column rank via left row operations with integer coefficients."""
    rows = [row[:] for row in matrix]
    if not rows:
        return 0
    r = 0
    for j in range(len(rows[0])):
        pivot = next((p for p in range(r, len(rows)) if rows[p][j] != zero), None)
        if pivot is None:
            continue
        rows[r], rows[pivot] = rows[pivot], rows[r]
        a = rows[r][j]
        norm = sum(x*x for x in a)
        for p in range(r+1, len(rows)):
            b = rows[p][j]
            if b == zero:
                continue
            c = mul(b, conj(a))
            rows[p] = [tuple(norm*x-y for x, y in zip(q, mul(c, w)))
                       for q, w in zip(rows[p], rows[r])]
            g = gcd(*(x for q in rows[p] for x in q)) or 1
            rows[p] = [tuple(x//g for x in q) for q in rows[p]]
        r += 1
    return r


def det(matrix):
    a = [row[:] for row in matrix]
    n = len(a)
    if not n:
        return 1
    sign, d = 1, 1
    for j in range(n-1):
        p = next((p for p in range(j, n) if a[p][j]), None)
        if p is None:
            return 0
        if p != j:
            a[j], a[p] = a[p], a[j]
            sign = -sign
        for i in range(j+1, n):
            for k in range(j+1, n):
                h = a[j][j]*a[i][k] - a[i][j]*a[j][k]
                assert h % d == 0
                a[i][k] = h//d
        d = a[j][j]
    return sign*a[-1][-1]


def norm_minor(mat):
    # In real coordinates the determinant is the fourth power of the
    # product of the quaternionic singular values, including multiplicity.
    cols = [[v for row in mat for v in mul(row[j], unit)]
            for j in range(len(mat)) for unit in units[1::2]]
    n = det([list(r) for r in zip(*cols)])
    assert n >= 0 and isqrt(n)**2 == n
    return isqrt(n)


def cycle_polynomial(n, d, edges):
    """Coefficient of t^i sits at position i. Enumerate oriented permutations."""
    @lru_cache(None)
    def factor(c):
        if len(c) == 1:
            return 1
        total = 0
        pairs = tuple(zip(c, c[1:]+c[:1]))
        if any(p not in edges for p in pairs):
            return 0
        for indices in product(range(d), repeat=len(c)):
            v = one
            for k, p in enumerate(pairs):
                v = mul(edges[p][indices[(k+1) % len(c)]][indices[k]], v)
                if v == zero:
                    break
            total -= v[0]
        return total
    poly = [0]*(n+1)
    for perm in permutations(range(n)):
        if any(i != j and (i,j) not in edges for i,j in enumerate(perm)):
            continue
        seen = set()
        val = 1
        m = 0
        for i in range(n):
            if i in seen:
                continue
            c, x = [], i
            while x not in seen:
                seen.add(x)
                c.append(x)
                x = perm[x]
            m += int(len(c) == 1)
            val *= factor(tuple(c))
        poly[m] += val
    return poly


def sublists(n):
    return [s for k in range(n+1) for s in combinations(range(n), k)]


def edge(edges, i, j, block):
    if any(q != zero for row in block for q in row):
        edges[i,j] = block
        edges[j,i] = [[conj(q) for q in row] for row in zip(*block)]


def bipartite(l, r, d, T):
    n = l+r
    def sub(cols, rows):
        return [[T[i][j] for j in cols] for i in rows]
    def axes(s):
        return [d*i+j for i in s for j in range(d)]
    edges = {}
    for i in range(l):
        for j in range(r):
            edge(edges, i, j+l, sub(axes([i]),axes([j])))
    poly = cycle_polynomial(n,d,edges)
    rhs = [0]*(n+1)
    a_star = n
    for I,J in product(sublists(l), sublists(r)):
        a_star = min(a_star, n-len(I)-len(J)+qrank(sub(axes(I),axes(J))))
        if len(I) != len(J):
            continue
        k = len(I)
        for idx in product(range(d),repeat=2*k):
            cols = [d*a+x for a,x in zip(I,idx)]
            rows = [d*a+x for a,x in zip(J,idx[k:])]
            rhs[n-2*k] += (-1)**k*norm_minor(sub(cols,rows))
    assert rhs == poly
    assert next(i for i,c in enumerate(poly) if c) == n-2*a_star
    return poly


def spectral_test(n, all_positive):
    edges = {}
    W = [[0]*n for _ in range(n)]
    for i,j in combinations(range(n),2):
        x = rng.randrange(5)
        W[i][j] = W[j][i] = x
        # Two quaternionic channels. Their aggregate energy is (5x)^2.
        u,v = (5,0) if all_positive else rng.choice([(3,4),(4,3),(0,5),(5,0)])
        a = scale(u*x, one if all_positive else rng.choice(units))
        b = scale(v*x, one if all_positive else rng.choice(units))
        edge(edges, i, j, [[a,zero],[zero,b]])
    W = [[5*x for x in row] for row in W]
    p = cycle_polynomial(n,2,edges)
    t = max(map(sum,W))+1
    actual = sum(c*t**k for k,c in enumerate(p))
    lower = det([[t*int(i==j)-W[i][j] for j in range(n)] for i in range(n)])
    assert actual >= lower > 0 and (not all_positive or actual == lower)
    power = [[int(i==j) for j in range(n)] for i in range(n)]
    s = [n]
    for k in range(1,15):
        power = [[sum(a*b for a,b in zip(row,col)) for col in zip(*W)] for row in power]
        bound = sum(power[i][i] for i in range(n))
        m = -sum(p[n-h]*s[k-h] for h in range(1,min(k-1,n)+1))
        if k <= n:
            m -= k*p[n-k]
        assert abs(m) <= bound and (not all_positive or m == bound)
        s.append(m)


def check_last_two_moments():
    # Exhaust all real signings (including absent edges) on five vertices.
    # Compare last-two equality with the two characteristic polynomials.
    n = 5
    test_count = eq_count = 0
    signed_moments = {}
    for signs in product((-1, 0, 1), repeat=10):
        A = [[0]*n for _ in range(n)]
        for (i,j),v in zip(combinations(range(n),2),signs):
            A[i][j] = A[j][i] = v
        square = [[sum(x*y for x,y in zip(r,c)) for r in A] for c in A]
        fourth = sum(x*x for r in square for x in r)
        fifth = sum(square[i][j]*square[j][k]*A[k][i] for i,j,k in product(range(n),repeat=3))
        signed_moments[signs] = (fourth, abs(fifth))
    for signs, mom in signed_moments.items():
        # A forest or disconnected graph is also allowed. Test whether
        # the signing becomes all-positive or all-negative by switching.
        def can_switch(epsilon):
            neighbors = [[] for _ in range(n)]
            for (i,j),v in zip(combinations(range(n),2),signs):
                if v:
                    neighbors[i].append((j,epsilon*v))
                    neighbors[j].append((i,epsilon*v))
            label = [0]*n
            for i in range(n):
                if label[i]:
                    continue
                label[i]=1
                stack=[i]
                while stack:
                    a=stack.pop()
                    for b,w in neighbors[a]:
                        val=label[a]*w
                        if label[b] and label[b]!=val:
                            return False
                        if not label[b]:
                            label[b]=val
                            stack.append(b)
            return True
        equal = (mom == signed_moments[tuple(map(abs,signs))])
        assert equal == (can_switch(1) or can_switch(-1))
        test_count += 1
        eq_count += int(equal)
    print(test_count,"signed graphs on five vertices passed the two-moment test.",eq_count,"attain equality.")


def verify():
    for bits in product((0,1),repeat=9):
        T = [[scale(bits[i*3+j],one) for j in range(3)] for i in range(3)]
        bipartite(3,3,1,T)
    print("All 512 labelled 3-by-3 binary matrices passed the coefficient and rank tests.")
    count = 0
    for l,r,d in [(1,3,2),(2,2,2),(2,3,2),(3,3,2),(3,2,2),(3,3,1)]:
        for mode in range(12):
            T = [[tuple(rng.randint(-1,1) for _ in range(4)) if rng.random() > (mode%4)/4
                  else zero for j in range(l*d)] for i in range(r*d)]
            if mode>=8:
                T[-d:] = T[:d]
            bipartite(l,r,d,T)
            count += 1
    print(count, "integer quaternion block tests passed, including rectangular and singular cases.")
    for q,ans in [(one,0),((-1,0,0,0),4),((0,1,0,0),2)]:
        p = bipartite(2,2,1,[[one,one],[one,q]])
        assert p == [ans,0,-4,0,1]
    print("K2,2 lengths at phases 0, pi, pi/2: 0, 4, 2.")
    count = 0
    for n in range(2,7):
        for rep in range(18):
            spectral_test(n,rep%3==0)
            count += 1
    print(count, "diagonally dominant determinant comparisons and",14*count,"power-sum comparisons passed.")
    check_last_two_moments()


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Run Python without -O.")
    verify()
