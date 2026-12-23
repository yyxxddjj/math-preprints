#!/usr/bin/env python3
"""Finite exact and numerical sanity checks for:
  "Uniform, Bounded-Read, and Bounded-Codegree Fourier Concentration for DNF Formulas"

Uses only the Python 3 standard library. Run with assertions enabled (do not pass -O).

Scope note:
  These tests verify exact finite identities, combinatorial encodings, local-witness
  moment bounds, and elementary analytic inequalities on finite test suites. They
  serve as sanity checks on the building blocks of the proofs and do not replace
  the universal analytical proofs in the paper.
"""

from fractions import Fraction as Q
from itertools import combinations, product
from math import comb, cos, factorial
from random import Random


def check_signed_term_layer_law() -> None:
    """Verify the exact layer probability formula p_i(z) for Model 2."""
    tests = 0
    for m in range(1, 10):
        for w in range(1, min(m, 5) + 1):
            for l_pos in range(w + 1):
                verts = range(m)
                supports = []
                for S in combinations(verts, w):
                    mask = sum(1 << j for j in S)
                    for pos in combinations(S, l_pos):
                        supports.append((mask, sum(1 << j for j in pos)))
                for b in range(m + 1):
                    x = (1 << b) - 1
                    count = sum((x & mask) == t for mask, t in supports)
                    expected = Q(
                        comb(b, l_pos) * comb(m - b, w - l_pos),
                        comb(m, w) * comb(w, l_pos),
                    )
                    assert Q(count, len(supports)) == expected
                    tests += 1
    print(f"[PASS] Signed-term layer probability formula: {tests} exact cases verified.")


def _convolve_pair(a: list[Q], b: Q, c: Q) -> list[Q]:
    return [b * x + c * y for x, y in zip(a + [Q(0)], [Q(0)] + a)]


def check_orthogonal_expansion() -> None:
    """Verify the centered orthogonal expansion and 2^{|I|}-weighted tail bound."""
    cases = 0
    for ps in product([Q(0), Q(1, 5), Q(1, 2), Q(1)], repeat=4):
        predicted = [Q(1)]
        for p in ps:
            predicted = _convolve_pair(predicted, (1 - p) ** 2, p * (1 - p))
        diag = [Q(0)] * (len(ps) + 1)
        tail = diag.copy()
        for xs in product([0, 1], repeat=len(ps)):
            weights = [Q(1)]
            mult = Q(1)
            for p, x in zip(ps, xs):
                weights = _convolve_pair(weights, 1 - p, p - x)
                mult *= p if x else 1 - p
            assert sum(weights) == int(not any(xs))
            for d, coeff in enumerate(weights):
                diag[d] += mult * coeff * coeff
                tail[d] += mult * sum(weights[d + 1 :]) ** 2
        assert diag == predicted
        factor = Q(1)
        for p in ps:
            factor *= 1 - p * p
        assert sum((1 << j) * val for j, val in enumerate(diag)) == factor <= 1
        for j in range(len(diag)):
            assert tail[j] == sum(diag[j + 1 :]) <= Q(1, 1 << j)
            cases += 1
    print(
        f"[PASS] Centered orthogonal expansion & weighted truncation: {cases} exact cases verified."
    )


def _fwht(y: list[int]) -> list[int]:
    v = y[:]
    d = 1
    while d < len(v):
        for a in range(0, len(v), 2 * d):
            for j in range(a, a + d):
                v[j], v[j + d] = v[j] + v[j + d], v[j] - v[j + d]
        d *= 2
    return v


def _insert_bits(x: int, coords: list[int]) -> int:
    return sum(((x >> j) & 1) << a for j, a in enumerate(coords))


def _sample_terms(rng: Random, m: int, s: int, lo: int, hi: int) -> list[tuple[int, int]]:
    pos = rng.randrange(1 << m)
    out = []
    for i in range(s):
        mask = sum(1 << j for j in rng.sample(range(m), rng.randint(lo, hi)))
        label = pos if i % 3 else rng.randrange(1 << m)
        out.append((mask, mask & label))
    return sorted(out, key=lambda t: -t[0].bit_count())


def check_restriction_marginal_parseval(rng: Random) -> None:
    """Verify the Fourier marginal identity E_z[g_{R,z}^(A)^2] = sum_{S cap R = A} g^(S)^2."""
    tests = 0
    for m in range(1, 7):
        for case in range(12):
            terms = _sample_terms(rng, m, 1 + case % 7, 1, m)
            f = [int(not any((x & v) == z for v, z in terms)) for x in range(1 << m)]
            g = _fwht(f)
            for mask in range(1 << m):
                R = [i for i in range(m) if (mask >> i) & 1]
                H = [i for i in range(m) if i not in R]
                h_vals = [_insert_bits(x, H) for x in range(1 << len(H))]
                r_vals = [_insert_bits(x, R) for x in range(1 << len(R))]
                spectra = [_fwht([f[x + y] for x in r_vals]) for y in h_vals]
                for a, x in enumerate(r_vals):
                    lhs = sum(g[x + y] ** 2 for y in h_vals)
                    rhs = len(h_vals) * sum(spec[a] ** 2 for spec in spectra)
                    assert lhs == rhs
                    tests += 1
    print(f"[PASS] Restriction-to-frequency marginal Parseval identity: {tests} exact equations verified.")


def check_local_witness_and_moments(rng: Random) -> None:
    """Verify shortened local witnesses, near-neighbor counts, factorial & raw moments."""
    tests = 0
    mismatch = 0
    for _ in range(120):
        m = 8
        terms = _sample_terms(rng, m, 10, 4, 6)
        mu = sum(Q(1, 1 << v.bit_count()) for v, _ in terms)
        K = max(
            sum((v & mask) == mask for v, _ in terms)
            for mask in range(1 << m)
            if mask.bit_count() == 2
        )
        adj = []
        near = []
        rare = Q(0)
        for i, (v, z) in enumerate(terms):
            a_list = [j for j, (u, _) in enumerate(terms[:i]) if v & u]
            b_list = [j for j in a_list if (terms[j][0] & ~v).bit_count() <= 1]
            assert len(b_list) <= 2 * K
            for j in set(a_list) - set(b_list):
                u = terms[j][0]
                rare += Q(1, 1 << (u | v).bit_count())
            adj.append(a_list)
            near.append(b_list)
        Y_vals = []
        N_vals = []
        bad = 0
        for x in range(1 << m):
            true_set = {i for i, (v, z) in enumerate(terms) if (x & v) == z}
            marked = {i for i in true_set if not true_set.intersection(adj[i])}
            reduced = {i for i in true_set if not true_set.intersection(near[i])}
            assert all(not (terms[i][0] & terms[j][0]) for i, j in combinations(marked, 2))
            assert marked <= reduced and bool(marked) == bool(true_set)
            if marked != reduced:
                assert any(true_set.intersection(set(adj[i]) - set(near[i])) for i in true_set)
                bad += 1
            Y_vals.append(len(marked))
            N_vals.append(len(true_set))
            tests += 1
        assert Q(bad, 1 << m) <= rare
        mismatch += bad
        for j in range(1, 9):
            assert Q(sum(comb(y, j) for y in Y_vals), 1 << m) <= mu**j / factorial(j)
            assert Q(sum((1 + y) ** j for y in N_vals), 1 << m) <= (1 + 2 * mu + K * (6 * j) ** 2) ** j
        for d in range(1, 5):
            assert sum(comb(y, d) ** 2 for y in Y_vals) <= sum(
                3**j * sum(comb(y, j) for y in Y_vals) for j in range(d, 2 * d + 1)
            )
    print(
        f"[PASS] Local witnesses & moment bounds: {tests} inputs ({mismatch} non-near mismatches accounted for)."
    )


def check_connected_support_encoding(rng: Random) -> None:
    """Verify injectivity and exact decoding of the support-union BFS encoding lemma."""
    ntests = 0
    for _ in range(24):
        V = [{i for i in range(9) if (mask >> i) & 1} for mask, _ in _sample_terms(rng, 9, 9, 1, 5)]
        slots = [[i for i, t in enumerate(V) if a in t] for a in range(9)]
        k = max(map(len, slots))

        def scan(root: int, target: set[int] | None = None, word: set[int] | None = None):
            done = {root}
            queue = sorted(V[root])
            out = []
            for a, x in enumerate(queue):
                for b, t in enumerate(slots[x]):
                    idx = k * a + b
                    flag = (t in target and t not in done) if target is not None else (idx in word)
                    if flag:
                        assert t not in done
                        done.add(t)
                        out.append(idx)
                        queue.extend(sorted(V[t] - set(queue)))
            return done, tuple(out), len(queue)

        codes = set()
        for mask in range(1, 1 << len(V)):
            S = {i for i in range(len(V)) if (mask >> i) & 1}
            root = min(S)
            done, word, u = scan(root, target=S)
            if done != S:
                continue
            assert scan(root, word=set(word)) == (done, word, u)
            assert len(word) == len(S) - 1 and all(i < k * u for i in word)
            assert (root, word) not in codes
            codes.add((root, word))
            ntests += 1
    print(f"[PASS] Connected term-set support-union encoding: {ntests} connected subsets uniquely decoded.")


def check_analytic_constants() -> None:
    """Check key elementary analytic and interpolation inequalities used in the proofs."""
    # 1. Complex rectangle bound: |1 - r e^{i phi}|^2 + r <= 1 for 0 <= r <= (4/5)^5 and |phi| <= 1/10.
    r_max = (4 / 5) ** 5
    phi_max = 0.1
    worst = 1.0 + r_max * (r_max + 1.0 - 2.0 * cos(phi_max))
    assert worst < 0.8, f"Unexpected worst bound {worst}"

    # 2. Chebyshev A-norm bound: ||T_t(4z)||_A <= 9^t via recurrence a_{t+1} = 8 a_t + a_{t-1}.
    a_prev, a_curr = 1, 4
    for t in range(1, 30):
        assert a_curr <= 9**t
        a_prev, a_curr = a_curr, 8 * a_curr + a_prev

    # 3. Near-neighbor ratio C(m,2)/C(m-h,2) <= 5/4 < 2 for m >= 10h, h >= 1.
    for h in range(1, 30):
        for m in range(10 * h, 10 * h + 20):
            assert Q(comb(m, 2), comb(m - h, 2)) <= Q(5, 4) < 2

    # 4. Exact L_p interpolation weight theta = D/(2D+1) >= 1/3 for p = 2+1/D between 2 and 2+2/D,
    #    and conjugate exponent 1/p + 1/q = 1/2 with q = 4D+2.
    for D in range(1, 100):
        p = Q(2 * D + 1, D)
        r0 = Q(2, 1)
        r1 = Q(2 * D + 2, D)
        q = Q(4 * D + 2, 1)
        theta = Q(D, 2 * D + 1)
        assert theta / r0 + (1 - theta) / r1 == 1 / p
        assert theta >= Q(1, 3)
        assert 1 / p + 1 / q == Q(1, 2)

    print("[PASS] Elementary analytic, Chebyshev, near-neighbor, and Holder interpolation constants verified.")


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Please run Python without -O so that assertions are enabled.")
    rng = Random(20261223)
    check_signed_term_layer_law()
    check_orthogonal_expansion()
    check_restriction_marginal_parseval(rng)
    check_local_witness_and_moments(rng)
    check_connected_support_encoding(rng)
    check_analytic_constants()
    print("All finite verification checks passed.")
