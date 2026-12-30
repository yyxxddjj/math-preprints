"""Standalone reproducible finite checks for
'The Rank Distribution of Quadratic Twists of Elliptic Curves over Arbitrary Number Fields'.

Uses only the Python 3 standard library. Run with assertions enabled:
    python3 verify.py

Scope: These checks verify finite algebraic, cohomological, local, and arithmetic
identities (Gaussian dyadic conductor stratification and curve 38B1 over Q(i),
mod-4 coboundary differentials with nontrivial cyclotomic determinant, local
(Z/4)^2 commutator invariants, old-prime linear overlap terms, nested commutator
shifts, and exhaustive 2x2 matrix / mod-8 involution checks). They do not verify
global Selmer distributions, effective Chebotarev bounds, or asymptotic limits.
"""
from collections import Counter
from fractions import Fraction as Fr
from itertools import product
import json
from random import Random


def check_gaussian_and_38b1():
    """Verify dyadic conductor counts in Z[i], three ordering probabilities,
    and the independent root-number / infinite-order-point check for 38B1 over Q(i).
    """
    def red(a, b, j):
        # Successive division by (1 + i) with binary remainders
        out = 0
        for k in range(j):
            r = (a + b) % 2
            out += r << k
            a, b = (a - r + b) // 2, (b - a + r) // 2
        return out

    sizes = [2]
    for j in range(1, 6):
        m = 1 << (j // 2 + j % 2)
        units = set()
        squares = set()
        for a, b in product(range(m), repeat=2):
            if (a + b) % 2:
                units.add(red(a, b, j))
                squares.add(red(a * a - b * b, 2 * a * b, j))
        assert len(units) == 1 << (j - 1)
        sizes.append(2 * len(units) // len(squares))

    c = [sizes[0]] + [y - x for x, y in zip(sizes, sizes[1:])]
    assert c == [2, 0, 2, 0, 4, 8]

    p = 1 / sum(Fr(k, 1 << j) for j, k in enumerate(c))
    q = Fr(361, 724)
    # Since w(E/Q(i)) = -1, odd rank occurs when the two local root-number signs agree.
    odd_prob = lambda x, y: x * y + (1 - x) * (1 - y)
    omegas = [odd_prob(p, q), odd_prob(Fr(1, 12), q), odd_prob(Fr(1, 16), Fr(1, 4))]
    assert omegas == [Fr(1087, 2172), Fr(2177, 4344), Fr(23, 32)]

    # Verify f(x) = 4x^3 + 5x^2 + 2x + 5 is irreducible mod 3 (hence E(Q(i))[2] = 0).
    assert all((4 * x**3 + 5 * x**2 + 2 * x + 5) % 3 for x in range(3))

    # Verify P = (-3, 1 + 4i) lies on E: y^2 + xy + y = x^3 + x^2 + 1.
    x = -3
    y = (1, 4)
    lhs = (y[0] ** 2 - y[1] ** 2 + (x + 1) * y[0], (2 * y[0] + x + 1) * y[1])
    assert lhs == (x**3 + x * x + 1, 0)

    # Reduce at a prime above 5 with i = 2 (mod 5) and compute multiples of bar(P).
    def add_mod5(v, w):
        if v is None:
            return w
        x1, y1 = v
        x2, y2 = w
        if x1 == x2 and (y1 + y2 + x1 + 1) % 5 == 0:
            return None
        if x1 == x2:
            slope = (3 * x1 * x1 + 2 * x1 - y1) * pow(2 * y1 + x1 + 1, -1, 5) % 5
        else:
            slope = (y1 - y2) * pow(x1 - x2, -1, 5) % 5
        x3 = (slope * slope + slope - 1 - x1 - x2) % 5
        y3 = (-(slope + 1) * x3 - y1 + slope * x1 - 1) % 5
        assert (y3 * y3 + (x3 + 1) * y3 - x3**3 - x3 * x3 - 1) % 5 == 0
        return x3, y3

    p_bar = (x % 5, (y[0] + 2 * y[1]) % 5)
    pts = [p_bar]
    for _ in range(4):
        pts.append(add_mod5(pts[-1], p_bar))
    assert pts == [(2, 4), (1, 1), (3, 4), (4, 1), (0, 2)]
    assert add_mod5(pts[-1], pts[-1]) is None  # 5*bar(P) has order 2, so ord(bar(P)) = 10

    # Weierstrass invariants c4 = 1, Delta = -608, nodes at l = 2 and l = 19,
    # and tangent-cone discriminant -1 (mod 19), a square in F_{19^2}.
    b2, b4, b6, b8 = 5, 1, 5, 6
    assert b2**2 - 24 * b4 == 1
    assert -b2 * b2 * b8 - 8 * b4**3 - 27 * b6**2 + 9 * b2 * b4 * b6 == -608
    for ell_p, xn, yn in [(2, 1, 1), (19, 9, 14)]:
        assert (yn * yn + xn * yn + yn - xn**3 - xn * xn - 1) % ell_p == 0
        assert (yn - 3 * xn * xn - 2 * xn) % ell_p == (2 * yn + xn + 1) % ell_p == 0
    assert (1 + 4 * (3 * 9 + 1)) % 19 == 18

    return {
        "38B1_mod5_multiples": pts,
        "dyadic_conductor_strata": c,
        "odd_rank_prob_conductor_integral_maxprime": [str(w) for w in omegas],
    }


# --- Helpers for (Z/4)^2 arithmetic and group-basis operations ---
def add4(x, y):
    return tuple((a + b) % 4 for a, b in zip(x, y))


def sub4(x, y):
    return tuple((a - b) % 4 for a, b in zip(x, y))


def mul4(a, x):
    return tuple((a * b) % 4 for b in x)


def mat_vec4(L, x):
    a, b, c, d = L
    return ((a * x[0] + b * x[1]) % 4, (c * x[0] + d * x[1]) % 4)


def mat_mul4(L, M):
    a, b, c, d = L
    e, f, g, h = M
    return (
        (a * e + b * g) % 4,
        (a * f + b * h) % 4,
        (c * e + d * g) % 4,
        (c * f + d * h) % 4,
    )


def det4(L):
    return (L[0] * L[3] - L[1] * L[2]) % 4


def pairing4(x, y):
    return (x[0] * y[1] - x[1] * y[0]) % 4


def ell_fn(v):
    return v[1] % 2


def quad_q(z):
    return sum(z[i] * z[-1 - i] for i in range(len(z) // 2)) % 2


def dot_rev2(x, y):
    return sum(a * b for a, b in zip(x, reversed(y))) % 2


def perm(arr, shift):
    return [arr[i ^ shift] for i in range(len(arr))]


def val_top4(X, Y):
    return sum(pairing4(u, v) for u, v in zip(X, reversed(Y))) % 4


def plus_arr(X, Y):
    return [add4(x, y) for x, y in zip(X, Y)]


def minus_arr(X, Y):
    return [sub4(x, y) for x, y in zip(X, Y)]


def scale_arr(c, X):
    return [mul4(c, x) for x in X]


def apply_mat_arr(L, X):
    return [mat_vec4(L, x) for x in X]


I4 = (1, 0, 0, 1)
N4 = (0, 1, 0, 0)
U4 = (0, 1)


def check_coboundaries(reps=480, seed=387129):
    """Verify the global mu_4-preimage differential d(eta) = [T_* t_b](d_{**}X cup Y)
    directly in the group-ring basis on 480 random 3-simplices (k = 3, 4, 5),
    allowing nontrivial cyclotomic determinant det(rho) in {1, 3} mod 4.
    """
    rng = Random(seed)
    rv = lambda: (rng.randrange(4), rng.randrange(4))
    trials = Counter()
    for t in range(reps):
        k = 3 + t % 3
        p = 1 << k
        m = 2 * p
        L = add4(N4, mul4(2, rv() + rv()))

        def edge():
            R = add4(mul4(rng.choice([1, 3]), I4), mul4(rng.randrange(4), L))
            assert det4(R) % 2 and mat_mul4(R, L) == mat_mul4(L, R)
            idx = rng.randrange(m)
            nb = rng.randrange(2)
            xs = [rv() for _ in range(p)]
            X = xs + plus_arr(xs, scale_arr(2, [rv() for _ in range(p)]))
            H = [rv() for _ in range(m - 1)]
            H.append(tuple(sum(x[i] for x in H) % 2 for i in range(2)))
            Z = [rv() for _ in range(m)]
            return R, idx, nb, X, H, Z, rng.randrange(2)

        def act(g, X):
            return apply_mat_arr(g[0], perm(X, g[1]))

        def act_prefix(g, x):
            return perm(x, g[1] % p)

        def y_of(g):
            return plus_arr(apply_mat_arr(L, g[3]), scale_arr(2, g[4]))

        def b2_val(g, h):
            a = val_top4(g[3], act(g, y_of(h)))
            assert a % 2 == 0
            return a // 2

        def compose(g, h, E, D):
            R = mat_mul4(g[0], h[0])
            X = minus_arr(plus_arr(g[3], act(g, h[3])), [mul4(2, E)] * m)
            H = plus_arr(g[4], act(g, h[4]))
            Z = minus_arr(
                plus_arr(
                    g[5],
                    act(g, plus_arr(scale_arr(1 - 2 * g[2], h[5]), scale_arr(g[2], h[3]))),
                ),
                D,
            )
            return R, g[1] ^ h[1], g[2] ^ h[2], X, H, Z, (g[6] + h[6] + b2_val(g, h)) % 2

        def mod2_terms(g):
            z = [ell_fn(add4(v, w)) for v, w in zip(g[5][:p], g[5][p:])]
            W = [ell_fn(v) for v in g[5][p:]]
            x = [ell_fn(v) for v in g[3][p:]]
            return z, W, x

        def eta(g, h):
            z, _, _ = mod2_terms(g)
            zh, wh, xh = mod2_terms(h)
            da = g[1] // p
            db = g[2]
            yp = plus_arr(y_of(h), scale_arr(2, apply_mat_arr(L, h[5])))
            lead = val_top4(g[5], scale_arr(1 - 2 * db, act(g, yp)))
            gh = arrows[(id(g), id(h))]
            err = minus_arr(plus_arr(g[3], act(g, h[3])), gh[3])
            assert len(set(err)) == 1 and all(c % 2 == 0 for c in err[0])
            e_ell = err[0][1] // 2
            zgh, _, _ = mod2_terms(gh)
            corr = (
                (sum(zgh) % 2) * e_ell
                + da * quad_q(zh)
                + db * h[6]
                + dot_rev2(z, act_prefix(g, wh))
                + db * dot_rev2(zgh, act_prefix(g, xh))
                + da * dot_rev2(z, act_prefix(g, zh))
            )
            return (lead + 2 * corr) % 4

        def total_x(g):
            return minus_arr(g[3], g[5]), g[5]

        def total_y(g):
            lz = apply_mat_arr(L, g[5])
            return minus_arr(y_of(g), lz), lz

        def act_total(g, pair):
            a, b = pair
            if g[2]:
                a, b = b, a
            return act(g, a), act(g, b)

        def mod2_tuple(X):
            return [tuple(a % 2 for a in x) for x in X]

        g, h, j = edge(), edge(), edge()

        def defect():
            u = rv()
            return rv(), [add4(u, mul4(2, rv())) for _ in range(m)]

        Eg, Dg = defect()
        Eh, Dh = defect()
        Ej, Dj = defect()
        gh = compose(g, h, Eg, Dg)
        hj = compose(h, j, Eh, Dh)
        ghj = compose(gh, j, Ej, Dj)
        arrows = {
            (id(g), id(h)): gh,
            (id(h), id(j)): hj,
            (id(gh), id(j)): ghj,
            (id(g), id(hj)): ghj,
        }
        assert (hj[6] + g[6] + b2_val(g, hj)) % 2 == ghj[6]
        lhs = (det4(g[0]) * eta(h, j) - eta(gh, j) + eta(g, hj) - eta(g, h)) % 4
        dif = [
            minus_arr(plus_arr(a, b), c)
            for a, b, c in zip(total_x(g), act_total(g, total_x(h)), total_x(gh))
        ]
        assert mod2_tuple(dif[1]) == mod2_tuple(Dg)
        second = act_total(gh, total_y(j))
        rhs = (val_top4(dif[0], second[1]) + val_top4(dif[1], second[0])) % 4
        assert lhs == rhs
        trials[rhs] += 1
    return dict(sorted(trials.items()))


def check_local_commutator(reps=192, seed=387133):
    """Verify the 2-cocycle condition on (Z/4)^2 after subtracting the unramified
    restriction, vanishing on both axes, the local invariant formula Phi(g),
    and the exact shift by 2 (mod 4) under h -> h + u, alpha -> alpha + ell(c).
    """
    rng = Random(seed)
    rv = lambda: (rng.randrange(4), rng.randrange(4))
    els = tuple(product(range(4), repeat=2))
    tau, frob = (1, 0), (0, 1)
    counts = Counter()
    for t in range(reps):
        L = add4(N4, mul4(2, rv() + rv()))
        hi, c, h0 = rv(), rv(), rv()
        r = add4(U4, mul4(2, rv()))
        d = t % 2
        a = rng.randrange(2)

        def delta(e):
            return (e[0] + d * e[1]) % 2

        def active(e):
            return mul4(e[0] % 2, r)

        def unit(e):
            return e[1] % 2 if d else e[1]

        def z_fn(e):
            return sub4(active(e), mul4(unit(e), c))

        def h_fn(e):
            return mul4(unit(e), hi)

        def read(e, f):
            sign = 1 - 2 * (e[0] % 2)
            main = sign * pairing4(h_fn(e), mat_vec4(L, active(f)))
            other = sign * pairing4(z_fn(e), add4(mat_vec4(L, h_fn(f)), mul4(2 * f[1], h0)))
            corr = ell_fn(z_fn(add4(e, f))) * delta(e) * ell_fn(h_fn(f)) + delta(e) * a * f[1]
            return (main - other - 2 * corr) % 4

        tab = {
            (r1, r2): (read(r1, r2) - read((0, r1[1]), (0, r2[1]))) % 4
            for r1, r2 in product(els, repeat=2)
        }
        for x, y, j in product(els, repeat=3):
            assert (tab[y, j] - tab[add4(x, y), j] + tab[x, add4(y, j)] - tab[x, y]) % 4 == 0
        assert not any(tab[(i, 0), (j, 0)] for i, j in els)
        got = (tab[frob, tau] - tab[tau, frob]) % 4
        formula = (
            (L[0] + L[3]) * pairing4(hi, U4)
            + 2 * (pairing4(U4, h0) + (1 + ell_fn(c)) * ell_fn(hi) + a)
        ) % 4
        assert got == formula
        shifted = add4(hi, U4)
        expect = (
            (L[0] + L[3]) * pairing4(shifted, U4)
            + 2 * (pairing4(U4, h0) + (1 + ell_fn(c)) * ell_fn(shifted) + a + ell_fn(c))
        ) % 4
        assert (expect - got) % 4 == 2
        counts[got] += 1
    return dict(sorted(counts.items()))


def check_nested_commutators(reps=120, seed=387149):
    """Iterate nested commutators directly in the central extension defined by B_2,
    checking bar(X)(s_w) = T_* u D_box(w), alpha(s_w) = 0, B_2(s_w, g) = D_box(w) ell(c(g)),
    and net shift D_box(w).
    """
    rng = Random(seed)
    rv = lambda: (rng.randrange(4), rng.randrange(4))
    stats = Counter()
    for i in range(reps):
        k = 3 + i % 3
        p = 1 << k
        m = 2 * p
        L = add4(N4, mul4(2, rv() + rv()))
        zero = [(0, 0)] * m
        one = (0, zero, 0)

        def prod_ext(x, y):
            a, X, v = x
            b, Y, w = y
            Y1 = perm(Y, a)
            top = val_top4(X, apply_mat_arr(L, Y1))
            assert top % 2 == 0
            return (a ^ b, plus_arr(X, Y1), (v + w + top // 2) % 2)

        def letter(j):
            if j == omit:
                return one
            c = mul4(2, rv())
            if j == k:
                c = add4(c, U4)
            X = zero.copy()
            X[0] = mul4(-1, c)
            X[1 << j] = c
            return (1 << j, X, rng.randrange(2))

        omit = -1 if i % 2 == 0 else rng.randrange(k + 1)
        seg = letter(k)
        assert prod_ext(seg, seg) == one
        for j in range(k):
            a = letter(j)
            old = seg
            segment = prod_ext(prod_ext(a, old), a)
            inv = old if j == 0 else (0, scale_arr(-1, old[1]), old[2])
            assert prod_ext(old, inv) == one
            seg = prod_ext(segment, inv)

        assert seg[0] == 0 and seg[2] == 0
        assert all(tuple(y % 2 for y in x) == (U4 if omit < 0 else (0, 0)) for x in seg[1])
        c, h = rv(), rv()
        X = [mul4(2, c)] + zero[1:]
        X = plus_arr(X, [mul4((-1) ** (k + 1 - bin(j).count("1")), h) for j in range(m)])
        got = prod_ext(seg, (0, X, 0))
        hit = int(omit < 0)
        assert got[2] == hit * ell_fn(c)
        assert ((1 + ell_fn(c)) * (ell_fn(got[1][-1]) + ell_fn(h)) + got[2]) % 2 == hit
        stats[hit] += 1
    return dict(sorted(stats.items()))


def check_old_prime_overlaps():
    """Multiply out the second line of the old-prime cup product directly via t_i^2 = 2 t_i,
    tracking all linear overlap contributions with t_B d.
    """
    count = nonzero = 0
    rng = Random(387990)
    for k in (3, 4, 5):
        full = (1 << k) - 1
        for _ in range(128):
            rv = lambda: (rng.randrange(4), rng.randrange(4))
            d = rv()
            di = [rv() for _ in range(k)]
            Z = {full: d, **{full ^ (1 << i): mul4(2, di[i]) for i in range(k)}}
            F = [rv() for _ in range(1 << k)]
            got = (
                sum(
                    pairing4(x, y) * (2 ** bin(i & j).count("1"))
                    for i, x in Z.items()
                    for j, y in enumerate(F)
                    if (i | j) == full
                )
                % 4
            )
            top = pairing4(d, F[0])
            missing = 2 * sum(pairing4(d, F[1 << i]) for i in range(k)) % 4
            predicted = top + 2 * sum(pairing4(add4(di[i], d), F[1 << i]) for i in range(k))
            assert got == predicted % 4
            count += 1
            nonzero += int(missing != 0)
    return {"total_trials": count, "nonzero_top_linear_overlaps": nonzero}


def check_matrices_and_involutions():
    """Exhaustively verify all 16 matrices in M_2(F_2) for isotropic graphs and rank >= 3
    exclusion, and all mod-8 involutions of determinant -1 and trace 0 for real places.
    """
    def mat_mod(u, m):
        return tuple(a % m for a in u)

    def det_m(u):
        a, b, c, d = u
        return a * d - b * c

    def tr_m(u):
        return u[0] + u[3]

    def mul_m(u, v, m):
        a, b, c, d = u
        x, y, z, w = v
        return mat_mod((a * x + b * z, a * y + b * w, c * x + d * z, c * y + d * w), m)

    def act2(u, v):
        return ((u[0] * v[0] + u[1] * v[1]) % 2, (u[2] * v[0] + u[3] * v[1]) % 2)

    def e2(x, y):
        return (x[0] * y[1] + x[1] * y[0]) % 2

    def add2(u, v):
        return tuple((x + y) % 2 for x, y in zip(u, v))

    I2 = (1, 0, 0, 1)
    Z2 = (0, 0, 0, 0)
    N2 = (0, 1, 0, 0)
    M2 = list(product(range(2), repeat=4))
    V2 = list(product(range(2), repeat=2))
    isotropic = []
    for a in M2:
        iso = all(e2(act2(a, u), v) == e2(act2(a, v), u) for u, v in product(V2, repeat=2))
        assert iso == (tr_m(a) % 2 == 0)
        if iso:
            isotropic.append(a)
        if iso and a not in (Z2, I2):
            b = add2(I2, a) if det_m(a) % 2 else a
            assert b != Z2 and mul_m(b, b, 2) == Z2
            assert sum(det_m(g) % 2 == 1 and mul_m(g, b, 2) == mul_m(b, g, 2) for g in M2) == 2

    bad_triples = joint_pairs = 0
    for a, b in product(isotropic, repeat=2):
        joint = all(
            e2(act2(a, u), act2(b, v)) == e2(act2(a, v), act2(b, u))
            for u, v in product(V2, repeat=2)
        )
        assert joint == (mul_m(a, b, 2) == mul_m(b, a, 2))
        if joint:
            joint_pairs += 1
            span = {
                tuple((x * i + y * j + z * k) % 2 for i, j, k in zip(I2, a, b))
                for x, y, z in product(range(2), repeat=3)
            }
            bad_triples += int(len(span) > 4)
    assert bad_triples == 0

    inv_id = inv_unip = 0
    for g in product(range(8), repeat=4):
        if det_m(g) % 8 != 7 or tr_m(g) % 8 != 0 or mul_m(g, g, 8) != I2:
            continue
        if mat_mod(g, 2) == I2:
            inv_id += 1
            D = mat_mod(tuple((v - w) // 2 for v, w in zip(g, I2)), 2)
            assert mul_m(D, N2, 2) != mul_m(N2, D, 2)
        if mat_mod(g, 2) == add2(I2, N2):
            inv_unip += 1
            assert g[2] % 8 == 0

    return {
        "matrices_M2_F2": len(M2),
        "isotropic_graphs": len(isotropic),
        "jointly_isotropic_ordered_pairs": joint_pairs,
        "rank3_linear_independence_exceptions": bad_triples,
        "mod8_involutions_reducing_to_I": inv_id,
        "mod8_involutions_reducing_to_I_plus_N": inv_unip,
    }


def main():
    if not __debug__:
        raise RuntimeError("Run Python without -O so that assertions remain enabled.")
    results = check_gaussian_and_38b1()
    results.update(
        {
            "coboundary_differential_check": check_coboundaries(),
            "local_commutator_check": check_local_commutator(),
            "nested_commutator_check": check_nested_commutators(),
            "old_prime_overlaps_check": check_old_prime_overlaps(),
            "matrix_and_involution_check": check_matrices_and_involutions(),
        }
    )
    print(json.dumps(results, indent=2))


if __name__ == "__main__":
    main()
