"""Independent symbolic and exact-arithmetic audit of all explicit identities,
Jacobians, finite-field tables, mod-2/mod-9 computations, and congruences
appearing in the paper."""
import sympy as sp
from fractions import Fraction as F
from math import isqrt


def is_square(n):
    if n <= 0:
        return False
    r = isqrt(n)
    return r * r == n


def sqfree_pos(n):
    assert n > 0
    res = 1
    d = 2
    while d * d <= n:
        c = 0
        while n % d == 0:
            n //= d
            c ^= 1
        if c:
            res *= d
        d += 1 if d == 2 else 2
    return res * n


def check_fam1_19_table():
    print("=== 1. Independent check of Table 4 (Family Phi_2^5, 19 rows) ===")
    rows = [
        (-1,   5, 4, -21, 181, {2},       13, 12, -101, -64939, {-2, 1}),
        (2,    5, 2, -19, 501, {-1, 1},   31, 2, 1855, 1468805, {-2, 2}),
        (4,    5, 4, -21, 181, {2},       11, 4, 135, 2165, {-1}),
        (8,    5, 3, 19, 501, {-1, 1},    17, 8, 51, 131461, {2}),
        (16,   7, 2, 31, -859, {1, 2},    11, 5, -105, -3275, {-2}),
        (32,   5, 2, -19, 501, {-1, 1},   17, 15, 51, 131461, {2}),
        (64,   5, 4, -21, 181, {2},       11, 9, 105, -3275, {-2}),
        (128,  7, 2, 31, -859, {1, 2},    11, 7, 105, 53045, {-2, -1}),
        (256,  7, 4, -31, -859, {1, 2},   11, 3, -135, 2165, {-1}),
        (512,  5, 2, -19, 501, {-1, 1},   31, 16, -1855, 1468805, {-2, 2}),
        (1024, 5, 4, -21, 181, {2},       13, 10, -99, 23061, {-1}),
        (-2,   5, 3, 19, 501, {-1, 1},    11, 9, 105, -3275, {-2}),
        (-8,   5, 2, -19, 501, {-1, 1},   23, 15, -111, -299099, {-2}),
        (-16,  5, 4, -21, 181, {2},       11, 6, -145, -4715, {-2, 1}),
        (-32,  13, 7, -29, -2539, {1, 2}, 19, 6, 39, 114837, {-1}),
        (-64,  11, 2, -145, -4715, {-2, 1}, 19, 12, 319, -23563, {2}),
        (-128, 5, 2, -19, 501, {-1, 1},   17, 8, 51, 131461, {2}),
        (-256, 5, 4, -21, 181, {2},       11, 8, 105, 53045, {-2, -1}),
        (-512, 5, 3, 19, 501, {-1, 1},    11, 5, -105, -3275, {-2}),
    ]
    expected_u = {-1} | {s * (2**k) for k in range(1, 11) for s in (1, -1)} - {-4, -1024}
    assert {r[0] for r in rows} == expected_u

    cache = {}
    def get_AB(p):
        if p in cache:
            return cache[p]
        sq1 = {x * x % p for x in range(1, p)}
        d = next(i for i in range(2, p) if i not in sq1)
        C1 = {x: (0 if x == 1 else (1 if (1 - x) % p in sq1 else -1)) for x in range(1, p)}
        E1 = {x: 0 for x in range(1, p)}
        for x in range(1, p):
            for y in range(1, p):
                E1[x * y % p] += C1[x] * C1[y]
        H1 = {x: 0 for x in range(1, p)}
        for x in range(1, p):
            for y in range(1, p):
                H1[x * y % p] += E1[x] * E1[y]
        A_map = {r: sum(H1[x] * C1[r * pow(x, -1, p) % p] for x in range(1, p)) for r in range(1, p)}

        def mul2(u, v):
            return ((u[0] * v[0] + d * u[1] * v[1]) % p, (u[0] * v[1] + u[1] * v[0]) % p)
        G2 = [(a, b) for a in range(p) for b in range(p) if (a, b) != (0, 0)]
        sq2 = {mul2(x, x) for x in G2}
        C2 = {x: (0 if x == (1, 0) else (1 if ((1 - x[0]) % p, (-x[1]) % p) in sq2 else -1)) for x in G2}
        m = p * p - 1
        gen = None
        for g in G2:
            cur = (1, 0)
            seq = []
            for _ in range(m):
                seq.append(cur)
                cur = mul2(cur, g)
                if cur == (1, 0):
                    break
            if len(seq) == m:
                gen = seq
                break
        idx = {x: i for i, x in enumerate(gen)}
        sh = [C2[x] + 1 for x in gen]
        w = ((m - 1)**5).bit_length() // 8 + 1
        bits = 8 * w * m
        mask = (1 << bits) - 1
        xi = int.from_bytes(b"".join(v.to_bytes(w, "little") for v in sh), "little")
        def fold(n): return (n & mask) + (n >> bits)
        y = fold(xi * xi)
        z = fold(fold(y * y) * xi).to_bytes(w * m, "little")
        adj = ((m - 1)**5 + 1) // m
        B_map = {r: int.from_bytes(z[idx[(r, 0)] * w:(idx[(r, 0)] + 1) * w], "little") - adj for r in range(1, p)}
        cache[p] = (A_map, B_map)
        return cache[p]

    def encode_q3(val):
        assert val != 0
        v = 0
        while val % 3 == 0:
            val //= 3
            v += 1
        eps = 1 if val % 3 == 1 else -1
        return (1 + (v % 2)) * eps

    for u, p1, r1, A1, B1, D1, p2, r2, A2, B2, D2 in rows:
        for p, r, A, B, D in [(p1, r1, A1, B1, D1), (p2, r2, A2, B2, D2)]:
            assert u % p == r and r not in (0, 1)
            A_map, B_map = get_AB(p)
            assert A_map[r] == A and B_map[r] == B and A % (p * p) != 0
            got_D = set()
            for s in (1, -1):
                for j in (-2, -1, 0, 1, 2):
                    assert 2 * p**4 * (j * j + s * j - 1) - 2 * p * p * A * (j + s) + A * A - B != 0
                R2 = 2 * p**4 * (4 + 2 * s - 1) - 2 * p * p * A * (2 + s) + A * A - B
                Rm2 = 2 * p**4 * (4 - 2 * s - 1) - 2 * p * p * A * (-2 + s) + A * A - B
                got_D.add(encode_q3(R2 * Rm2))
            assert got_D == D
        assert D1.isdisjoint(D2)
    print("  ALL 19 rows of Table 4 verified 100% EXACT!")


def check_fam2_table():
    print("=== 2. Independent check of Table 5 (Family Phi_2^3 Phi_4) ===")
    expected = {
        3: {2: (0, -46)},
        5: dict(zip(range(2, 5), zip([12, -12, -4], [1910, -78, 246]))),
        7: dict(zip(range(2, 7), zip([-16, 8, 78, -24, 16], [-410, 2210, 3942, 5794, -1306]))),
        11: {3: (-90, -6986), 4: (24, 12982)},
        13: dict(zip(range(2, 13), zip(
            [28, -180, -34, 156, -124, 36, 196, 204, 58, -292, -84],
            [-52458, 97814, -23786, 41238, -16174, 45778, 19154, 29718, 72982, 39702, 63126],
        ))),
        17: {16: (98, 154182)},
        29: dict(zip(range(2, 29), zip(
            [-196, 772, -1268, 602, -130, -1282, 572, -500, -900, -316,
             900, 12, 252, 1316, 1196, 444, -92, -604, 1196, -772,
             780, 154, 922, -898, -580, -796, 524],
            [633686, -68078, -1084202, 990038, 802134, 879446, 2126678, 1906902, 375638, 640018,
             420882, 1210582, 633686, 799762, 357462, 1781078, -384494, 1678354, 832598, 302934,
             -543530, -1214890, 1673814, 598358, -635562, 2269714, 444630],
        ))),
    }

    def compute_B12_fam2(p):
        sq1 = {x * x % p for x in range(1, p)}
        d = next(i for i in range(2, p) if i not in sq1)
        C1 = {x: (0 if x == 1 else (1 if (1 - x) % p in sq1 else -1)) for x in range(1, p)}
        A1 = {x: 0 for x in range(1, p)}
        for x in range(1, p):
            for y in range(1, p):
                A1[x * y % p] += C1[x] * C1[y]
        B4 = {x: 0 for x in range(1, p)}
        for x in range(1, p):
            for y in range(1, p):
                B4[x * y % p] += A1[x] * A1[y]
        B1 = {r: sum(B4[r * pow(x * x % p, -1, p) % p] * C1[x] for x in range(1, p)) for r in range(1, p)}

        def mul2(u, v): return ((u[0] * v[0] + d * u[1] * v[1]) % p, (u[0] * v[1] + u[1] * v[0]) % p)
        G2 = [(a, b) for a in range(p) for b in range(p) if (a, b) != (0, 0)]
        sq2 = {mul2(x, x) for x in G2}
        C2 = {x: (0 if x == (1, 0) else (1 if ((1 - x[0]) % p, (-x[1]) % p) in sq2 else -1)) for x in G2}
        m = p * p - 1
        for g in G2:
            cur = (1, 0); seq = []
            for _ in range(m):
                seq.append(cur); cur = mul2(cur, g)
                if cur == (1, 0): break
            if len(seq) == m: break
        idx = {x: i for i, x in enumerate(seq)}
        sh = [C2[x] + 1 for x in seq]
        w = ((m - 1)**4).bit_length() // 8 + 1
        bits = 8 * w * m; mask = (1 << bits) - 1
        xi = int.from_bytes(b"".join(v.to_bytes(w, "little") for v in sh), "little")
        def fold(n): return (n & mask) + (n >> bits)
        y = fold(xi * xi)
        z = fold(y * y).to_bytes(w * m, "little")
        adj4 = ((m - 1)**4 - 1) // m
        F4 = [int.from_bytes(z[j * w:(j + 1) * w], "little") - adj4 for j in range(m)]
        arrC = [C2[x] for x in seq]
        B2 = {}
        for r in range(1, p):
            ir = idx[(r, 0)]
            B2[r] = sum(F4[(ir - 2 * j) % m] * arrC[j] for j in range(m))
        return B1, B2

    def S_set(p, B1_val, B2_val):
        out = set()
        for e in (1, -1, p, -p):
            for s in (1, -1):
                t = F(B1_val - e, p**2)
                t2 = F(B2_val - e * e, p**4)
                a = t - s
                b = (t * t - t2) / 2 - s * a
                if abs(a) <= 4 and 2 * abs(a) - 2 <= b <= 2 + a * a / 4:
                    d_es = (b + 2)**2 - 4 * a * a
                    if d_es == 0:
                        out.add(0)
                    else:
                        assert d_es > 0
                        out.add(sqfree_pos(d_es.numerator * d_es.denominator))
        assert len(out) >= 1
        return out

    S_all = {}
    for p, rmap in expected.items():
        B1, B2 = compute_B12_fam2(p)
        S_all[p] = {}
        for r, (b1, b2) in rmap.items():
            assert B1[r] == b1 and B2[r] == b2, f"Fam2 mismatch {(p,r)}"
            S_all[p][r] = S_set(p, b1, b2)

    # Check p = 29: only r = 20 meets {0, 1, 2}
    hits_29 = [r for r in range(2, 29) if S_all[29][r] & {0, 1, 2}]
    assert hits_29 == [20]

    # Check 22 disjoint pairs in mod-12 table
    pair_map = {'A': (3, 5), 'B': (5, 7), 'C': (3, 7), "D'": (7, 13), 'E': (5, 13)}
    grid_pos = [None, 'A', 'B', 'A', "D'", 'A', 'E', 'A', None, 'A', 'B', 'A']
    grid_neg = ['A', 'B', 'C', 'B', 'A', 'B', 'C', 'B', 'A', 'B', 'C', 'B']
    checked_pairs = 0
    for sig, grid in [(1, grid_pos), (-1, grid_neg)]:
        for k in range(12):
            if grid[k] is None:
                continue
            p1, p2 = pair_map[grid[k]]
            r1 = (sig * pow(2, k, p1)) % p1
            r2 = (sig * pow(2, k, p2)) % p2
            s1, s2 = S_all[p1][r1], S_all[p2][r2]
            assert 0 not in s1 and 0 not in s2 and s1.isdisjoint(s2)
            checked_pairs += 1
    assert checked_pairs == 22

    # Check 3 sporadic exclusions: k = 12, -12, 20
    for (p1, r1), (p2, r2) in [((11, 4), (17, 16)), ((11, 3), (17, 16)), ((7, 4), (29, 23))]:
        s1, s2 = S_all[p1][r1], S_all[p2][r2]
        assert 0 not in s1 and 0 not in s2 and s1.isdisjoint(s2)

    # Confirm D = 15 at u = 1/16 via p = 7 (r=4) and p = 17 (r=16)
    assert S_all[7][4] & S_all[17][16] == {15}
    print("  ALL Table 5 entries, 22+3 disjoint pairs, p=29 uniqueness, and D=15 verified 100% EXACT!")


def check_gram_mod9_mod2_mod5():
    print("=== 3. Independent check of Gram determinants, mod-9 (Prop 6.7), mod-2 orbits & dual vector (Prop 6.11/6.13), mod-5 table ===")
    # Gram matrices & determinants
    for label, row, det_exp in [
        ("Phi_2^5", [2, 10, 50, 170, 450], 32**5),
        ("Phi_2^3 Phi_4", [2, 8, 34, 104, 258], 16**5),
        ("Phi_2^3 Phi_3", [2, 9, 42, 137, 354], 24**5),
        ("Phi_2 Phi_3 Phi_4", [2, 7, 28, 83, 202], 12**5),
    ]:
        M = sp.Matrix(5, 5, lambda i, j: row[abs(i - j)])
        assert M.det() == det_exp, f"Gram det mismatch for {label}"

    # Prop 6.7 mod-9 calculation for Phi_2^3 Phi_3
    T = sp.Matrix([
        [0, 0, 0, 0, 1],
        [1, 0, 0, 0, -5],
        [0, 1, 0, 0, 10],
        [0, 0, 1, 0, -10],
        [0, 0, 0, 1, 5],
    ])
    g3 = sp.Matrix([[2, 9, 42, 137, 354]])
    v0 = sp.Matrix([1, 0, 0, 0, 0])
    R = sp.eye(5) - v0 * g3
    M6 = (T * R)**6 - sp.eye(5)
    assert all(int(x) % 3 == 0 for x in M6)
    exp_mod9 = {
        0: [3, 3, 3, 6, 0],
        1: [0, 6, 6, 6, 3],
        2: [3, 0, 0, 3, 3],
    }
    vj = v0
    for j in range(9):
        vec = [int(x) % 9 for x in (M6 * vj)]
        assert vec == exp_mod9[j % 3], f"Mod-9 mismatch at j={j}: {vec}"
        vj = T * vj

    # Prop 6.11 quartic discriminant & 31 mod-2 dual-lattice orbits for Phi_2 Phi_3 Phi_4
    a_sym, t_sym = sp.symbols('a t')
    G_poly = -a_sym**4 + 4 * a_sym**3 + 16 * a_sym * t_sym + 16 * t_sym * (t_sym - 1)
    assert sp.factor(sp.discriminant(G_poly, a_sym)) == -65536 * t_sym**2 * (16 * t_sym**4 + 27)

    Q4 = sp.Matrix(5, 5, lambda i, j: [2, 7, 28, 83, 202][abs(i - j)])
    R4 = sp.eye(5) - v0 * sp.Matrix([[2, 7, 28, 83, 202]])
    P4_dual = (T * R4).T
    R4_dual = R4.T
    # Dual vector v_fix = (1, 1, 6, 22, 61)^t
    v_fix = sp.Matrix([1, 1, 6, 22, 61])
    assert P4_dual * v_fix == -v_fix
    assert (v_fix.T * Q4.inv() * v_fix)[0, 0] == sp.Rational(1, 16)
    assert [int(x) % 2 for x in v_fix] == [1, 1, 0, 0, 1]  # code 25

    def enc(v): return 16 * v[0] + 8 * v[1] + 4 * v[2] + 2 * v[3] + v[4]
    def dec(n): return [(n >> 4) & 1, (n >> 3) & 1, (n >> 2) & 1, (n >> 1) & 1, n & 1]
    def P_mod2(n):
        a, b, c, d, e = dec(n)
        return enc([b, (c + b) % 2, d, (e + b) % 2, (a + b + e) % 2])
    def R_mod2(n):
        a, b, c, d, e = dec(n)
        return enc([a, (b + a) % 2, c, (d + a) % 2, e])
    for n in range(1, 32):
        vec = sp.Matrix(dec(n))
        assert P_mod2(n) == enc([int(x) % 2 for x in (P4_dual * vec)])
        assert R_mod2(n) == enc([int(x) % 2 for x in (R4_dual * vec)])
    # Verify exact cycle decompositions
    def check_cycle(fn, cyc):
        for i in range(len(cyc)):
            assert fn(cyc[i]) == cyc[(i + 1) % len(cyc)]
    for cyc in [
        [10, 31, 21],
        [6, 12, 19], [25],
        [2, 4, 8, 27, 29, 17], [14, 23],
        [1, 3, 7, 15, 20, 9, 24, 26, 30, 22, 13, 16], [5, 11, 28, 18],
    ]:
        check_cycle(P_mod2, cyc)
    r_swaps = {(21, 31), (19, 25), (17, 27), (23, 29), (20, 30), (22, 28), (18, 24), (16, 26)}
    swapped = set()
    for x, y in r_swaps:
        assert R_mod2(x) == y and R_mod2(y) == x
        swapped.add(x); swapped.add(y)
    for n in range(1, 32):
        if n not in swapped:
            assert R_mod2(n) == n
    # Verify ker(1 + P + P^2) \ {0} = {10, 21, 31}
    ker3 = {n for n in range(1, 32) if (n ^ P_mod2(n) ^ P_mod2(P_mod2(n))) == 0}
    assert ker3 == {10, 21, 31}

    # Verify mod-5 three-moment table in Appendix A.3 (r = 4, 2)
    # Use direct enumeration over F_5, F_25, F_125
    def mod5_B(r):
        out = []
        # n = 1: F_5
        sq1 = {1, 4}
        c1 = {x: (0 if x == 1 else (1 if (1 - x) % 5 in sq1 else -1)) for x in range(1, 5)}
        s1 = 0
        for x1 in range(1, 5):
            for x2 in range(1, 5):
                for x3 in range(1, 5):
                    for x4 in range(1, 5):
                        for z in (2, 3, 4):
                            if (x1 * x2 * x3 * x4 * x4 * z * (1 - z)**2) % 5 == (4 * r * pow(27, -1, 5)) % 5:
                                s1 += c1[x1] * c1[x2] * c1[x3] * c1[x4]
        out.append(s1 - 1)
        # n = 2: F_5[T]/(T^2-2), n = 3: F_5[T]/(T^3+T+1)
        for deg, mod_poly in [(2, [3, 0, 1]), (3, [1, 1, 0, 1])]:
            # build field elements as tuples of length deg
            def mul(u, v):
                res = [0] * (2 * deg - 1)
                for i in range(deg):
                    for j in range(deg):
                        res[i + j] = (res[i + j] + u[i] * v[j]) % 5
                for k in range(2 * deg - 2, deg - 1, -1):
                    c = res[k]
                    if c:
                        for j in range(deg):
                            res[k - deg + j] = (res[k - deg + j] - c * mod_poly[j]) % 5
                return tuple(res[:deg])
            zero = (0,) * deg
            one = (1,) + (0,) * (deg - 1)
            elems = []
            def gen_all(cur):
                if len(cur) == deg:
                    if any(cur):
                        elems.append(tuple(cur))
                    return
                for a in range(5):
                    gen_all(cur + [a])
            gen_all([])
            m = 5**deg - 1
            for g in elems:
                cur = one; seq = []
                for _ in range(m):
                    seq.append(cur); cur = mul(cur, g)
                    if cur == one: break
                if len(seq) == m: break
            idx = {x: i for i, x in enumerate(seq)}
            c_arr = [0] * m
            for i, x in enumerate(seq):
                if x == one:
                    c_arr[i] = 0
                else:
                    y = ((1 - x[0]) % 5,) + tuple((-c) % 5 for c in x[1:])
                    c_arr[i] = 1 if idx[y] % 2 == 0 else -1
            # f = c * c * c
            f2 = [0] * m
            for i in range(m):
                if c_arr[i]:
                    for j in range(m):
                        if c_arr[j]:
                            f2[(i + j) % m] += c_arr[i] * c_arr[j]
            f3 = [0] * m
            for i in range(m):
                if f2[i]:
                    for j in range(m):
                        if c_arr[j]:
                            f3[(i + j) % m] += f2[i] * c_arr[j]
            # count z(1-z)^2
            zcnt = [0] * m
            for z in seq:
                if z == one: continue
                omz = ((1 - z[0]) % 5,) + tuple((-c) % 5 for c in z[1:])
                val = mul(z, mul(omz, omz))
                zcnt[idx[val]] += 1
            rhs = ((4 * r * pow(27, -1, 5)) % 5,) + (0,) * (deg - 1)
            ir = idx[rhs]
            tot = 0
            for j in range(m):
                if c_arr[j]:
                    for kz in range(m):
                        if zcnt[kz]:
                            tot += c_arr[j] * zcnt[kz] * f3[(ir - 2 * j - kz) % m]
            out.append(tot - 1)
        return tuple(out)

    assert mod5_B(4) == (-12, 1072, 28443)
    assert mod5_B(2) == (-4, -564, 35351)
    for r, (B1, B2, B3), exp_triple, exp_D in [
        (4, (-12, 1072, 28443), (-6, 5, -1), 651),
        (2, (-4, -564, 35351), (6, 5, 1), 211),
    ]:
        cands = []
        p = 5
        pairs = set()
        for j in range(4):
            d_low = p**j
            for e in range(-2 * isqrt(d_low) - 1, 2 * isqrt(d_low) + 2):
                if e * e <= 4 * d_low:
                    pairs.add((e, d_low))
            pairs.add((0, -d_low))
        for x in (1, -1, p, -p):
            for y in (1, -1, p, -p):
                pairs.add((x + y, x * y))
        for e, d_low in pairs:
            for s in (1, -1):
                t1 = B1 - e
                t2 = B2 - (e * e - 2 * d_low)
                t3 = B3 - (e**3 - 3 * e * d_low)
                if t1**3 - 3 * t1 * t2 + 2 * t3 != 3 * s * p**2 * (t1 * t1 - t2):
                    continue
                a = F(t1, p**2) - s
                b = F(t1 * t1 - t2, 2 * p**4) - s * a
                if abs(a) <= 4 and 2 * abs(a) - 2 <= b <= 2 + a * a / 4:
                    dstar = (b + 2)**2 - 4 * a * a
                    cands.append(((e, d_low, s), sqfree_pos(dstar.numerator * dstar.denominator)))
        assert cands == [(exp_triple, exp_D)], f"Mod-5 mismatch at r={r}: {cands}"
    print("  ALL Gram determinants, mod-9 vectors, quartic disc, 31 mod-2 orbits, v_fix, and mod-5 table verified 100% EXACT!")


def check_C2557_C2565_C2582():
    print("=== 4. Independent check of Table 6 calibration rows & Wronskian mod p^2 ===")
    table_2557 = [
        (11, 8, 105, 53045),
        (13, 5, 61, 71061),
        (17, 2, 229, -170939),
        (13, 3, 299, 45461),
        (17, 4, 99, 119621),
    ]
    for p, r, A_exp, B_exp in table_2557:
        sq1 = {x * x % p for x in range(1, p)}
        d = next(i for i in range(2, p) if i not in sq1)
        def mul2(u, v): return ((u[0] * v[0] + d * u[1] * v[1]) % p, (u[0] * v[1] + u[1] * v[0]) % p)
        G2 = [(a, b) for a in range(p) for b in range(p) if (a, b) != (0, 0)]
        sq2 = {mul2(x, x) for x in G2}
        C1 = {x: (0 if x == 1 else (1 if (1 - x) % p in sq1 else -1)) for x in range(1, p)}
        H = dict(C1)
        for _ in range(4):
            H = {z: sum(C1[x] * H[z * pow(x, -1, p) % p] for x in range(1, p)) for z in range(1, p)}
        assert H[r] == A_exp
        m = p * p - 1
        for g in G2:
            cur = (1, 0); seq = []
            for _ in range(m):
                seq.append(cur); cur = mul2(cur, g)
                if cur == (1, 0): break
            if len(seq) == m: break
        idx = {x: i for i, x in enumerate(seq)}
        sh = [1 if x == (1, 0) else (2 if ((1 - x[0]) % p, (-x[1]) % p) in sq2 else 0) for x in seq]
        w = ((m - 1)**5).bit_length() // 8 + 1
        bits = 8 * w * m; mask = (1 << bits) - 1
        xi = int.from_bytes(b"".join(v.to_bytes(w, "little") for v in sh), "little")
        def fold(n): return (n & mask) + (n >> bits)
        y = fold(xi * xi); z = fold(fold(y * y) * xi).to_bytes(w * m, "little")
        B_got = int.from_bytes(z[idx[(r, 0)] * w:(idx[(r, 0)] + 1) * w], "little") - ((m - 1)**5 + 1) // m
        assert B_got == B_exp
    for idx_row, (p, r, A, B) in enumerate(table_2557[:3]):
        assert pow(1 - r, (p - 1) // 2, p) == 1
        ep = -1
        x = A - ep * p * p
        y = (A * A - B) // 2 - ep * p * p * x - 2 * p**4
        if idx_row < 2:
            assert 4 * p**4 + y - 2 * p * p * abs(x) == (-19074 if idx_row == 0 else -15418)
        else:
            assert x * x - 4 * y == -109076
    for p, r, A, B in [(11, 8, 105, 53045), (13, 3, 299, 45461), (17, 4, 99, 119621)]:
        assert (-4 * r) % p == 1
        e = 1 if pow(1 - r, (p - 1) // 2, p) == 1 else -1
        t, s = F(A, p**2), F(B, p**4)
        a = t - e; b = (t * t - s) / 2 - e * a
        Y = sp.Symbol('Y')
        U = sp.Poly(Y**2 - a * Y + b - 2, Y)
        if p == 11:
            assert e == 1 and a == F(-16, 121) and all(U.eval(v) != 0 for v in (-2, -1, 0, 1, 2))
        elif p == 13:
            assert e == -1 and sp.expand(U.as_expr() - (Y - 2) * (Y - F(130, 169))) == 0
        elif p == 17:
            assert e == -1 and sp.expand(U.as_expr() - (Y - 2) * (Y + F(190, 289))) == 0

    a_val = F(-1, 4)
    cases = [
        (13, F(-1024), F(11, 50) - F(3, 2), F(19, 1250) - F(22, 50) + F(3, 2), [91, 13, 52, 31, 159, 29]),
        (17, F(-1, 1024), F(-11, 50), F(19, 1250), [221, 221, 203, 42, 129, 112]),
    ]
    X = sp.Symbol('X')
    def compute_f(c, init5, max_k=7):
        A = list(init5)
        for j in range(max_k - 2):
            tot = F(0)
            for k in range(j + 1):
                for l in range(6):
                    if k + l < j + 5:
                        tot += sp.binomial(j, k) * sp.binomial(5, l) * F(2)**(l - 5) * A[k + l]
            A.append(F(c, 1 - c) * tot)
        fs = []
        for k in range(max_k + 1):
            poly = sp.Poly(1, X)
            for m in range(k + 2):
                poly = poly * sp.Poly(X - m, X)
            coeffs = poly.all_coeffs()[::-1]
            fs.append(sum(F(int(coeffs[i])) * A[i] for i in range(len(coeffs))) / sp.factorial(k + 2))
        return fs

    fa = compute_f(a_val, [F(0), F(0), F(2), F(-1), F(0)], max_k=7)
    for p, b_val, r3, r4, P_exp in cases:
        fb = compute_f(b_val, [F(0), F(0), F(2), 2 * r3, 2 * r4], max_k=7)
        d = b_val / a_val - 1
        assert d.numerator % p == 0 and d.numerator % (p * p) != 0 and d.denominator % p != 0
        diff_f1 = fa[1] - fb[1]
        if p == 13:
            assert diff_f1.numerator % 13 == 0 and diff_f1.denominator % 13 != 0
        else:
            assert diff_f1.numerator % 17 != 0 and diff_f1.denominator % 17 != 0
        H = [sum(int(sp.binomial(k, j)) * fb[k] * ((-d)**(k - j)) / ((1 + d)**k) for k in range(j, 7)) for j in range(7)]
        P_mod = []
        for j in range(6):
            s1 = sum((k - (j - 1 - k)) * fa[k] * H[j - 1 - k] for k in range(j))
            s2 = sum((2 + k - (j - k)) * fa[k] * H[j - k] for k in range(j + 1))
            Pj = s1 - d * s2
            assert Pj.denominator % p != 0
            P_mod.append((Pj.numerator * pow(Pj.denominator, -1, p * p)) % (p * p))
        assert P_mod == P_exp
        if p == 13:
            mod = 169
            P3_inv = pow(P_mod[3], -1, mod)
            R0 = (P_mod[0] * P3_inv) % mod
            R1 = ((P_mod[1] - R0 * P_mod[4]) * P3_inv) % mod
            R2 = ((P_mod[2] - R0 * P_mod[5] - R1 * P_mod[4]) * P3_inv) % mod
            assert (R0, R1, R2) == (52, 39, 91)
            a3 = pow(-4, -3, mod) % mod
            assert (a3 * (1 - R0 + R1 - R2)) % mod == 131
            assert pow(131, -1, mod) == 40
            assert (-pow(2, 30, mod)) % mod == 14
    print("  ALL Table 6 calibration rows, Wronskian mod p^2 coefficients, and cubic norms verified 100% EXACT!")


def check_explicit_surfaces_and_jacobians():
    print("=== 5. Independent symbolic verification of all 9 surfaces & Jacobian determinants ===")
    # Prop 4.1: Phi_2^5 at u = -1/4 & -4
    x1, x2 = sp.symbols('x1 x2')
    A = x2 * (1 - x1)
    x3 = (1 - A) / (1 - x2)
    x4 = -(1 - x1) * (1 - x2) / x1
    x5 = 1 / (4 * A * (1 - A))
    w = sp.Rational(1, 2) - A
    assert sp.simplify(x1 * x2 * x3 * x4 * x5 - sp.Rational(-1, 4)) == 0
    assert sp.simplify((1 - x1) * (1 - x2) * (1 - x3) * (1 - x4) * (1 - x5) - w**2) == 0
    R, I_s, a_s, h_s = sp.symbols('R I a h', real=True)
    X_s = a_s**2 + h_s**2
    rows41 = [X_s - 2 * (R * a_s + I_s * h_s), R**2 + I_s**2 - 1, X_s - 2 * a_s + 2 * R - 1, 2 * X_s * (1 - R) - 1]
    J41 = sp.Matrix([[sp.diff(f, v) for v in (R, I_s, a_s, h_s)] for f in rows41])
    J41_at = J41.subs({h_s: 0, R: a_s / 2})
    assert sp.simplify(J41_at.det() - (-16 * I_s**2 * a_s * (a_s**2 - 2 * a_s + 2))) == 0

    # Thm 4.2: Phi_2^5 at u = -1/1024 & -1024 (pentagon)
    a, b = sp.symbols('a b')
    p0, p2 = a, b
    p1 = 1 - a * b
    p3 = (1 - b) / (1 - a * b)
    p4 = (1 - a) / (1 - a * b)
    ps = [p0, p1, p2, p3, p4]
    for i in range(5):
        assert sp.simplify(1 - ps[i] - ps[(i - 1) % 5] * ps[(i + 1) % 5]) == 0
    xs = [-p**2 / (4 * (1 - p)) for p in ps]
    w = sp.prod(2 - p for p in ps) / (32 * sp.prod(ps))
    assert sp.simplify(sp.prod(xs) - sp.Rational(-1, 1024)) == 0
    assert sp.simplify(sp.prod(1 - x for x in xs) - w**2) == 0

    # Prop 4.3: Phi_2^3 Phi_4 at u = 1/16 + both 4x4 radial Jacobian determinants
    v, q = sp.symbols('v q')
    x1 = -v * (v + 1) * (1 - q) / (4 * q * (v - 1))
    x2 = q / v**2
    x3 = -v * (v - 1)**2 * (1 - q) / (4 * (v**2 - q))
    x4 = (v**2 - q) / (v**2 - 1)
    x5 = 1 / (1 - q)
    w = -q / v * (1 - x1)
    assert sp.simplify(x1 * x2 * x3 * x4 * x5**2 - sp.Rational(1, 16)) == 0
    assert sp.simplify((1 - x1) * (1 - x2) * (1 - x3) * (1 - x4) * (1 - x5) - w**2) == 0
    vr, vi, qr, qi = sp.symbols('vr vi qr qi', real=True)
    for (v0, q0), det_exp in [
        ((1 + sp.I * sp.sqrt(2), -3), sp.Rational(1, 27)),
        ((2 + sp.I, 5), sp.Rational(-3, 250)),
    ]:
        rows43 = []
        for xj in (x1, x2, x3, x5):
            dv = sp.simplify((sp.diff(xj, v) / xj).subs({v: v0, q: q0}))
            dq = sp.simplify((sp.diff(xj, q) / xj).subs({v: v0, q: q0}))
            rows43.append([sp.re(dv), -sp.im(dv), sp.re(dq), -sp.im(dq)])
        assert sp.simplify(sp.Matrix(rows43).det() - det_exp) == 0

    # Prop 4.4: Phi_2^3 Phi_3 at u = 27/64 + limit factorization + 6-row rational interval signs
    y, h = sp.symbols('y h')
    x1 = y * (y + 1)**2 / (4 * (1 + h))
    x2 = (1 + h) * (y**2 - 1) / (y**2 * h)
    x3 = -1 / h
    x4 = -y * (y - 1)**2 / (4 * (y**2 - 1 - h))
    z = 1 - h / (y**2 - 1)
    w = (1 - x1) * (1 - x3) / y
    assert sp.simplify(x1 * x2 * x3 * x4 * z * (1 - z)**2 - sp.Rational(1, 16)) == 0
    assert sp.simplify((1 - x1) * (1 - x2) * (1 - x3) * (1 - x4) - w**2) == 0
    P_sym, Y_sym = sp.symbols('P Y')
    R_e = (P_sym - Y_sym - 1) / 2
    M_e = 2 * (Y_sym + 1) - P_sym
    C_e = Y_sym * P_sym**2 / 32 - 1
    A_e = 2 * R_e**2 - Y_sym - 1
    K_e = (P_sym * M_e + 1 - Y_sym * M_e**2 / 16) / 2
    E_e = sp.expand((K_e - A_e * C_e)**2 - 4 * R_e**2 * (Y_sym - R_e**2) * (1 - C_e**2))
    assert sp.simplify(E_e.subs(P_sym, 2) - Y_sym * (2 * Y_sym**2 + 4 * Y_sym - 1) * (Y_sym**3 - 8 * Y_sym**2 + 16 * Y_sym - 4) / 64) == 0
    L_e = P_sym**2 + 2 * P_sym + 4
    W_e = P_sym**4 * ((P_sym + 4 / P_sym - 2)**4 - 28 * (P_sym + 4 / P_sym - 2)**2 + 176)
    assert sp.simplify(E_e.subs(Y_sym, P_sym**3 / (2 * L_e)) - P_sym**5 * (2 * P_sym**2 + 5 * P_sym + 8) * W_e / (256 * L_e**6)) == 0

    # Thm 4.5: Phi_2^3 Phi_3 at u = -27
    a, b = sp.symbols('a b')
    z = a
    x1 = 1 / b**2
    x2 = -2 * (a + b) / ((b - 1) * (a - 1))
    x3 = 2 * a * (b - 1) / ((a - 1) * (a + b))
    x4 = b**2 / a**2
    w = (b + 1) * (a + 1) * (a - b) / (a * b * (a - 1))
    assert sp.simplify(x1 * x2 * x3 * x4 * z * (1 - z)**2 - (-4)) == 0
    assert sp.simplify((1 - x1) * (1 - x2) * (1 - x3) * (1 - x4) - w**2) == 0
    rho = sp.Rational(-1, 2) + sp.I * sp.sqrt(3) / 2
    assert sp.simplify(rho**2 + rho + 1) == 0
    alpha_s, beta_s = sp.symbols('alpha beta')
    T0_mat = sp.Matrix([[1, alpha_s], [0, 1]])
    U0_vec = (rho * T0_mat - sp.eye(2)).inv() * sp.Matrix([0, -beta_s])
    assert sp.simplify(U0_vec[0].subs(alpha_s * beta_s, -4) - sp.Rational(4, 3)) == 0
    assert sp.simplify(-4 * rho / (rho - 1)**2 - sp.Rational(4, 3)) == 0

    # Prop 4.6: Phi_2 Phi_3 Phi_4 at u = -27/16 + limit Jacobian signs
    x1, x2 = sp.symbols('x1 x2')
    q = (1 - x1) * x2
    x3 = q**2 / (4 * (q - 1))
    x4 = x1 / ((1 - x1) * (x2 - 1))
    z = (1 - q) / (x1 * x2)
    w = 1 - q / 2
    assert sp.simplify(x1 * x2 * x3 * x4**2 * z * (1 - z)**2 - sp.Rational(-1, 4)) == 0
    assert sp.simplify((1 - x1) * (1 - x2) * (1 - x3) * (1 - x4) - w**2) == 0
    a_r, b_r = sp.symbols('a_r b_r', real=True)
    f46 = a_r * b_r * (a_r * b_r - 1) / (1 + a_r**2)
    assert sp.simplify(sp.diff(f46, a_r).subs(a_r, 0) - (-b_r)) == 0
    assert sp.simplify(sp.diff(f46, a_r).subs(a_r, 1 / b_r) - b_r / (1 + 1 / b_r**2)) == 0

    # Thm 4.7: Phi_2 Phi_3 Phi_4 at u = -1/48 + P(lambda), Q(lambda), 5-row Descartes sign table
    t, s = sp.symbols('t s')
    a = 4 * t**3 / (81 * (t - 3)**2)
    y = 4 * t * (t - 2)**2 / (t - 3)**2
    f = 1 / y; c = 1 / s
    b = -(t - 3)**2 * (s - t)**2 * (s - y) / (4 * t * (s + t**2 - 2 * t)**2)
    W = (t - 9) * (t - 1) * (4 * t - 9) * (s**2 - s * t**2 - 2 * s * t + 2 * t**2) * (s * t - 3 * s - 3 * t**2 + 5 * t) / (72 * t**2 * (s - t) * (t - 3) * (t - 2) * (s + t**2 - 2 * t))
    e = (c - f) / (324 * a * b * c**2 * f * (1 - c))
    assert sp.simplify((1 - a) * (1 - b) * (1 - c) * (1 - f) * (1 - e) - W**2) == 0
    v_expr = (t - 2) / t
    assert sp.simplify(v_expr**2 - 1 / (81 * a * f)) == 0
    assert sp.simplify(v_expr - (1 + 15 * v_expr**2 - 32 / (81 * a)) / (7 + 9 * v_expr**2)) == 0
    lam = sp.Symbol('lam', real=True)
    t0 = sp.Rational(32, 17) + sp.Rational(8, 17) * sp.I
    s0 = 2 * (1 - sp.I * lam) / (1 + sp.I * lam)
    b0 = sp.simplify(b.subs({t: t0, s: s0}))
    W0 = sp.simplify(W.subs({t: t0, s: s0}))
    P_exp = 45225921 * lam**6 - 52297440 * lam**5 - 28406845 * lam**4 + 65337920 * lam**3 - 26788029 * lam**2 + 14285088 * lam - 3224767
    Q_exp = 4235492313 * lam**6 - 4196241608 * lam**5 + 3743094809 * lam**4 - 2463712496 * lam**3 + 267565991 * lam**2 - 255464488 * lam - 40369305
    assert sp.simplify(b0 * sp.conjugate(b0) - sp.Rational(1, 4) - P_exp / (256 * (lam**2 + 1) * (481 * lam**2 - 480 * lam + 225)**2)) == 0
    assert sp.simplify((W0 + sp.conjugate(W0)) / 2 - Q_exp / (115200 * (lam**2 + 1) * (65 * lam**2 + 16 * lam + 1) * (481 * lam**2 - 480 * lam + 225))) == 0
    mu = sp.Symbol('mu')
    def signs(poly_expr):
        coeffs = sp.Poly(sp.cancel(poly_expr), mu).all_coeffs()
        return "".join("+" if c > 0 else "-" for c in coeffs)
    assert signs(P_exp.subs(lam, -mu)) == "++-----"
    assert signs(Q_exp.subs(lam, -1 - mu)) == "+++++++"
    assert signs(sp.expand((1 + mu)**6 * P_exp.subs(lam, mu / (3 * (1 + mu))))) == "+------"
    assert signs(sp.expand((1 + mu)**6 * Q_exp.subs(lam, mu / (3 * (1 + mu))))) == "-------"
    assert signs(sp.expand((1 + mu)**6 * P_exp.subs(lam, (sp.Rational(1, 3) + mu) / (1 + mu)))) == "+++++++"
    assert signs(P_exp.subs(lam, 1 + mu)) == "+++++++"
    assert P_exp.subs(lam, -1) == -40519288
    assert P_exp.subs(lam, 0) < 0 and P_exp.subs(lam, sp.Rational(1, 3)) > 0 and P_exp.subs(lam, 1) > 0
    print("  ALL 9 surfaces, Jacobians, limit factorizations, and Descartes sign tables verified 100% EXACT!")


if __name__ == "__main__":
    check_fam1_19_table()
    check_fam2_table()
    check_gram_mod9_mod2_mod5()
    check_C2557_C2565_C2582()
    check_explicit_surfaces_and_jacobians()
    print("\nALL INDEPENDENT SYMBOLIC & ARITHMETIC AUDIT CHECKS PASSED 100%!")
