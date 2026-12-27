"""Exact coefficient checks for the examples. Python 3.10+, standard library."""
from collections import Counter, defaultdict
from fractions import Fraction as F
from itertools import permutations

if not __debug__:
    raise RuntimeError("Run without -O so that the checks are enabled.")


def extensions(vertices, constraints):
    for order in permutations(vertices):
        rank = {v: i for i, v in enumerate(order)}
        if all(rank[u] < rank[v] for u, v in constraints):
            yield order


def signs(order, edges):
    rank = {v: i for i, v in enumerate(order)}
    return tuple(1 if rank[u] < rank[v] else -1 for u, v in edges)


def polynomial(vertices, edges, orientation):
    """Leibniz expansion of det(xI+B) by used columns, then insert powers of i."""
    n = len(vertices)
    row = [{i: 1} for i in range(n)]
    for (u, v), s in zip(edges, orientation, strict=True):
        i, j = vertices.index(u), vertices.index(v)
        assert j not in row[i]
        row[i][j], row[j][i] = s, -s
    partial = {(0, 0): 1}
    for i, choices in enumerate(row):
        nxt = defaultdict(int)
        for (mask, degree), value in partial.items():
            for j, b in choices.items():
                if mask & (1 << j):
                    continue
                odd = (mask >> (j+1)).bit_count() % 2
                nxt[mask | (1 << j), degree + (i == j)] += (-b if odd else b)*value
        partial = nxt
    out = [0]*(n+1)
    for (mask, degree), value in partial.items():
        assert mask == (1 << n)-1
        k = n-degree
        assert k % 2 == 0 or value == 0
        out[k] = (-1)**(k//2)*value
    return tuple(out)  # in descending powers of x


def average(vertices, edges, counts):
    total = [0]*(1+len(vertices))
    for key, mult in counts.items():
        for k, c in enumerate(polynomial(vertices, edges, key)):
            total[k] += mult*c
    return [F(c, sum(counts.values())) for c in total]


def discr(coeffs):
    """Discriminant via rational elimination on the Sylvester matrix."""
    n = len(coeffs)-1
    der = [(n-i)*c for i, c in enumerate(coeffs[:-1])]
    rows = [[0]*i + coeffs + [0]*(n-2-i) for i in range(n-1)]
    rows += [[0]*i + der + [0]*(n-1-i) for i in range(n)]
    value = F((-1)**(n*(n-1)//2), coeffs[0])
    for j in range(len(rows)):
        k = next((i for i in range(j, len(rows)) if rows[i][j]), None)
        if k is None:
            return 0
        if k != j:
            rows[j], rows[k] = rows[k], rows[j]
            value = -value
        value *= rows[j][j]
        for i in range(j+1, len(rows)):
            ratio = F(rows[i][j], rows[j][j])
            rows[i] = [a-ratio*b for a, b in zip(rows[i], rows[j])]
    return value


def laguerre(f, t):
    a = b = c = 0
    for coef in f:
        a, b, c = a*t+coef, b*t+a, c*t+2*b
    return b*b-a*c


def check_seven():
    V = 'abcduvw'
    E = [(i,j) for i in 'uvw' for j in 'abcd' if (i,j) != ('w','d')]
    P = ['aw','wb','au','vb','bc','uc','cd']
    orders = list(extensions(V,P))
    assert len(orders) == 11
    cells = Counter()
    for order in orders:
        r = int(order.index('v') < order.index('a'))
        s = int(order.index('b') < order.index('u'))
        cells[r,s] += 1
        c, d = [(6,0),(26,8),(38,40)][r+s]
        assert polynomial(V,E,signs(order,E)) == (1,0,-11,0,c,0,-d,0)
    assert cells == {(0,0):6,(0,1):2,(1,0):2,(1,1):1}
    f = [11,-121,178,-72]
    ans = average(V,E,Counter(signs(w,E) for w in orders))
    assert ans[::2] == [F(c,11) for c in f] and not any(ans[1::2])
    assert discr(f) == -4363612
    print("Seven vertices:", sorted(cells.items()), "discriminant", discr(f))


def check_squares():
    V = 'aucvbsdt'
    E = ['au','uc','cv','va','bs','sd','dt','tb']
    orders = list(extensions(V,['ab','bc','cd']))
    cells = Counter()
    for w in orders:
        a, b = [polynomial(V[i:i+4],E[i:i+4],signs(w,E[i:i+4])) for i in (0,4)]
        assert all(f[:4] == (1,0,-4,0) and f[4] in (0,4) for f in (a,b))
        cells[a[4]//4,b[4]//4] += 1
    assert cells == {(0,0):608,(0,1):400,(1,0):400,(1,1):272}
    counts = Counter(signs(w,E) for w in orders)
    ans = average(V,E,counts)
    assert ans == [1,0,-8,0,F(96,5),0,F(-64,5),0,F(272,105)]
    print("Four-element chain:", sorted(cells.items()))

    separate = list(extensions(V,['ac','cb','bd']))
    hist = Counter()
    for w in separate:
        i, j = [polynomial(V[h:h+4],E[h:h+4],signs(w,E[h:h+4]))[-1]//4 for h in (0,4)]
        hist[i,j] += 1
    assert hist == {(0,0):896,(0,1):336,(1,0):336,(1,1):112}
    print("Disjoint intervals:", sorted(hist.items()))

    # Every new edge is a bridge. Its sign can be fixed by switching one side.
    W = V+'z12345'
    H = E+['za','zb','z1','z2','z3','z4','z5']
    more = Counter({sig+(1,)*7: m for sig, m in counts.items()})
    f = [105,-1575,7476,-13440,7664,-1360]
    ans = average(W,H,more)
    assert ans[::2] == [F(c,105) for c in f]+[0,0] and not any(ans[1::2])
    assert discr(f) == -147276860809276054241280
    assert laguerre(f,F(2,5)) == -F(167957248,3125)
    print("Connected, fourteen vertices: discriminant", discr(f))

    T = 'abuvcdst'
    H = ['ab','bu','uv','va','cd','ds','st','tc','ac']
    P = ['uv','vs','st','ta','tb','ac','bd']
    counts = Counter(signs(w,H) for w in extensions(T,P))
    assert sum(counts.values()) == 6
    f = [3,-27,72,-60,16]
    ans = average(T,H,counts)
    assert ans[::2] == [F(c,3) for c in f] and not any(ans[1::2])
    assert discr(f) == -1734912 and laguerre(f,F(1,2)) == -F(207,16)
    print("Connected, eight vertices: discriminant", discr(f))


def insert(order, free):
    if not free:
        yield order
        return
    for i in range(len(order)+1):
        yield from insert(order[:i]+free[:1]+order[i:], free[1:])


def check_chains():
    for k in range(4, 505):
        m = k+1
        p = F(4*(m-2),m*(m+1))
        r = F(4*(5*m*m-11*m-2),m*(m+1)*(m+2)*(m+3))
        z = k-4
        assert r-p*p == F(4*z**4+40*z**3+108*z**2+136*z+96,
                          m*m*(m+1)**2*(m+2)*(m+3)) > 0
        if k <= 16:
            chain = 'abcd'+'vt'[:k-4]+'-'*max(0,k-6)
            free = ''.join(v for v in 'uvst' if v not in chain)
            cells = Counter()
            for w in insert(chain,free):
                i = sum(w.index('a') < w.index(v) < w.index('c') for v in 'uv')
                j = sum(w.index('b') < w.index(v) < w.index('d') for v in 'st')
                cells[i==1,j==1] += 1
            a = sum(cells.values())
            p1 = F(cells[1,0]+cells[1,1],a)
            q1 = F(cells[0,1]+cells[1,1],a)
            r1 = F(cells[1,1],a)
            if k == 4:
                assert (p1,q1,r1) == (p,p,r)
            elif k == 5:
                assert (p1,q1,r1) == (F(1,3),F(8,21),F(11,84))
            else:
                assert (p1,q1,r1) == (F(2,m),F(2,m),F(5,m*(m+1)))
            assert 4*r1 > (p1+q1)**2
    print("Chain constructions: insertions for k = 4..16, rational identities for k = 4..504.")


if __name__ == '__main__':
    check_seven()
    check_squares()
    check_chains()
