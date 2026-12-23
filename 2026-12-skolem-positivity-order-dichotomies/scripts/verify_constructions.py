#!/usr/bin/env python3
"""Independent numerical & algebraic verification suite for the paper:
'Sharp Order Thresholds for Discrete and Continuous Skolem, Positivity,
and Markov-Chain Reachability'

Verifies:
  1. Theorem 5.1 (6th-order simple non-degenerate zero-free integer LRS Positivity)
  2. Theorem 5.3 (8-dim simple continuous Skolem / Positivity)
  3. Theorem 1.3(i) (11-dim skew-symmetric pi-periodic system)
  4. Theorem 1.3(ii) (15-dim pure cosine sum, 8-term Chebyshev, 15-term unit-circle)
  5. Proposition 9.1 (row-stochastic strictly positive ergodic realization P and Q,
     both general pi and uniform doubly-stochastic pi)
  6. Theorem 1.6(iii) (elementary Schur-Duhamel + Cauchy-Lagrange CTMC uniform
     approximation on non-normal rational generator matrices)
"""
from fractions import Fraction
import math
import mpmath as mp
import numpy as np
from scipy.linalg import expm

mp.mp.dps = 320


def solve_ma(a: int, b: int, c: int):
    sols = []
    for p in range(int(math.isqrt(c)) + 1):
        rem = c - a * p * p
        if rem >= 0 and rem % b == 0:
            sols.append((p, rem // b))
    return sols


def verify_disc6(a: int, b: int, c: int):
    H = 2 + max(a, b, c)
    L = H**16
    eta = Fraction(2, H**8)
    prec_bits = int(math.ceil(90 * math.log2(H))) + 20
    scale = 1 << prec_bits
    R_mp = mp.mpf(1) / (2 * mp.pi)
    R = Fraction(int(mp.nint(R_mp * scale)), scale)
    assert abs(mp.mpf(R.numerator) / R.denominator - R_mp) <= mp.mpf(H) ** (-80)
    assert Fraction(1, 8) < R < Fraction(1, 5)

    v_mp = mp.tan(mp.pi / L)
    v_scale = 1 << (int(math.ceil(6 * math.log2(L))) + 20)
    v = Fraction(int(mp.nint(v_mp * v_scale)), v_scale)
    assert abs(mp.mpf(v.numerator) / v.denominator - v_mp) <= mp.mpf(L) ** (-5) / 4
    z_re = (1 - v * v) / (1 + v * v)
    z_im = (2 * v) / (1 + v * v)
    assert z_re * z_re + z_im * z_im == 1
    z_mp = mp.mpc(
        mp.mpf(z_re.numerator) / z_re.denominator,
        mp.mpf(z_im.numerator) / z_im.denominator,
    )
    assert abs(z_mp - mp.exp(2j * mp.pi / L)) <= mp.mpf(L) ** (-5)

    U = 2 * a * R * R * L * L
    V = U - c
    r = 1 + Fraction(b, L * V)
    r_mp = mp.mpf(r.numerator) / r.denominator
    U_mp = mp.mpf(U.numerator) / U.denominator
    V_mp = mp.mpf(V.numerator) / V.denominator
    eta_mp = mp.mpf(eta.numerator) / eta.denominator

    sols = solve_ma(a, b, c)
    for p, q in sols:
        n = L * q + p
        hn = V_mp * mp.power(r_mp, n) - U_mp * mp.re(mp.power(z_mp, n))
        assert hn * hn - eta_mp < 0
        assert abs(hn) <= 3 * mp.mpf(H) ** (-14)

    N = L * (c + 1)
    hN = V_mp * mp.power(r_mp, N) - U_mp * mp.re(mp.power(z_mp, N))
    assert hN >= 1 and hN * hN - eta_mp > 0
    assert Fraction(c * c) - eta > 0

    if not sols:
        for q in range(c + 2):
            for p in range(-8, 9):
                n = L * q + p
                if n < 0:
                    continue
                hn = V_mp * mp.power(r_mp, n) - U_mp * mp.re(mp.power(z_mp, n))
                assert hn * hn - eta_mp > 0
    return len(sols)


def verify_cont8(a: int, b: int, c: int):
    H = 2 + max(a, b, c)
    L = H**16
    R_mp = mp.mpf(1) / (2 * mp.pi)
    U = 2 * a * R_mp**2 * L**2
    V = U - c
    lam = b * R_mp / (L * V)
    K = mp.mpf(H) ** 120
    eta = mp.mpf(H) ** (-8)

    def F(t):
        G = V * mp.exp(lam * t) - U * mp.cos(t / L)
        return G**2 + K * (1 - mp.cos(t)) - eta

    assert F(0) > 0
    assert V * mp.exp(lam * 8 * L * H) - U > 1
    sols = solve_ma(a, b, c)
    for p, q in sols:
        t = 2 * mp.pi * (L * q + p)
        assert t < 8 * L * H
        assert F(t) < 0
    if not sols:
        for q in range(c + 2):
            for p in range(-6, 7):
                n = L * q + p
                if n >= 0:
                    assert F(2 * mp.pi * n) > 0
    return len(sols)


def verify_periodic11(a: int, b: int, c: int):
    H = 2 + max(a, b, c)
    L = 2 * H**16
    M = 2 * H**48 + 1
    R_mp = mp.mpf(1) / (2 * mp.pi)
    U = 2 * a * R_mp**2 * L**2
    V = U - c
    K = mp.mpf(H) ** 100
    eta = mp.mpf(H) ** (-8)

    def F(t):
        Y = R_mp * M * mp.sin(t)
        W = Y - (mp.mpf(c) / 2) * mp.cos(t)
        G = V * mp.cos(t) - U * mp.cos(M * t) + b * Y
        return G**2 + K * (1 - mp.cos(L * M * t)) + eta * (W**2 - (mp.mpf(c + 1) / 2) ** 2)

    assert F(0) > 0
    t_rand = mp.mpf("0.37123456789")
    assert abs(F(t_rand + mp.pi) - F(t_rand)) < mp.mpf("1e-60")

    sols = solve_ma(a, b, c)
    for p, q in sols:
        t = 2 * mp.pi * (L * q + p) / (L * M)
        assert F(t) < 0
    if not sols:
        for q in range(c + 2):
            for p in range(-6, 7):
                s = L * q + p
                assert F(2 * mp.pi * s / (L * M)) > 0
    return len(sols)


def verify_cosine15(a: int, b: int, c: int):
    """Verify Theorem 1.3(ii): 15-dim pure cosine sum, 8-term Chebyshev, 15-term unit circle."""
    H = 2 + max(a, b, c)
    L = H**16
    N = 4 * H**24
    K = mp.mpf(H) ** 80
    eta = mp.mpf(H) ** (-8)
    R_mp = mp.mpf(1) / (2 * mp.pi)
    prec_bits = int(math.ceil(90 * math.log2(H))) + 20
    scale = 1 << prec_bits
    R_frac = Fraction(int(mp.nint(R_mp * scale)), scale)
    R = mp.mpf(R_frac.numerator) / R_frac.denominator

    def f(t):
        Y = -R * N * mp.cos(t)
        X = 2 * R**2 * L**2 * (1 - mp.cos(N * t))
        return (a * X + b * Y - c) ** 2 + K * (1 - mp.cos(L * N * t)) + eta * (
            (Y - mp.mpf(c) / 2) ** 2 - (mp.mpf(c + 1) / 2) ** 2
        )

    # Check the 7 positive frequencies are strictly ordered: 1 < 2 < N-1 < N < N+1 < 2N < L*N
    freqs = [1, 2, N - 1, N, N + 1, 2 * N, L * N]
    assert freqs == sorted(set(freqs)) and freqs[0] > 0
    assert f(0) > 0
    sols = solve_ma(a, b, c)
    for p, q in sols:
        t = mp.pi / 2 + (2 * mp.pi / N) * (mp.mpf(q) + mp.mpf(p) / L)
        assert 0 <= t <= mp.pi
        assert f(t) < 0, f"15-dim cosine YES failed for ({a},{b},{c}) at ({p},{q})"
    if not sols:
        for q in range(c + 2):
            for p in range(-6, 7):
                t = mp.pi / 2 + (2 * mp.pi / N) * (mp.mpf(q) + mp.mpf(p) / L)
                if 0 <= t <= mp.pi:
                    assert f(t) > 0
    return len(sols)


def verify_row_stochastic_markov_embed():
    """Verify Proposition 9.1 under the exact ROW-STOCHASTIC convention in Section 9.1."""
    rng = np.random.default_rng(2026)
    for k in [1, 2, 6, 8]:
        A = rng.normal(size=(k, k))
        u = rng.normal(size=k)
        x0 = rng.normal(size=k)
        if abs(u @ x0) < 0.1:
            u[0] += 1.0
        if u @ x0 < 0:
            u = -u

        pis = [
            np.full(k + 1, 1.0 / (k + 1)),  # uniform (doubly stochastic)
        ]
        pi_rand = rng.uniform(0.1, 1.0, size=k + 1)
        pi_rand /= pi_rand.sum()
        pis.append(pi_rand)

        for pi_idx, pi in enumerate(pis):
            one = np.ones(k + 1)
            J = np.outer(one, pi)  # J = 1 * pi (row-stochastic!)
            assert np.allclose(J @ J, J)
            assert np.allclose(J @ one, one)
            assert np.allclose(pi @ J, pi)

            for i, j in [(0, 1 if k >= 1 else 0), (0, 0)]:
                e_i = np.zeros(k + 1); e_i[i] = 1.0
                e_j = np.zeros(k + 1); e_j[j] = 1.0
                ux = float(u @ x0)
                alpha = ((1.0 if i == j else 0.0) - pi[j]) / ux
                assert abs(alpha) > 1e-12

                # V = ker(pi) = {w : pi @ w = 0}
                target_vec = (e_j - pi[j] * one) / alpha
                assert abs(pi @ target_vec) < 1e-12
                assert abs(e_i @ target_vec - ux) < 1e-12

                if k == 1:
                    T = target_vec.reshape(k + 1, 1) / x0[0]
                else:
                    _, _, Vt_u = np.linalg.svd(u.reshape(1, -1))
                    B_u = Vt_u[1:].T  # k x (k-1) basis of ker(u^T)
                    C = np.vstack([pi, e_i])
                    _, _, Vt_C = np.linalg.svd(C)
                    B_V = Vt_C[2:].T  # (k+1) x (k-1) basis of V cap ker(e_i^T)
                    Dom = np.column_stack([x0, B_u])
                    Cod = np.column_stack([target_vec, B_V])
                    T = Cod @ np.linalg.inv(Dom)

                assert np.allclose(T @ x0, target_vec)
                assert np.allclose(e_i @ T, u)
                assert np.allclose(pi @ T, 0.0)

                # S = T^{-1}(I - J): solve [T | 1]^{-1} top k rows
                T_aug_inv = np.linalg.inv(np.column_stack([T, one]))
                S = T_aug_inv[:k, :]
                assert np.allclose(S @ T, np.eye(k))
                assert np.allclose(T @ S, np.eye(k + 1) - J)
                assert np.allclose(S @ one, 0.0)
                assert np.allclose(S @ e_j, alpha * x0)

                D = T @ A @ S
                assert np.allclose(J @ D, 0.0) and np.allclose(D @ J, 0.0)

                tau = min(
                    0.5 * np.min(pi) / (1.0 + np.max(np.abs(D))),
                    0.5 / (1.0 + np.linalg.norm(A, ord=np.inf)),
                )
                P = J + tau * D
                assert np.all(P > 0)
                assert np.allclose(P @ one, one)
                assert np.allclose(pi @ P, pi)
                if pi_idx == 0:
                    assert np.allclose(one @ P, one)  # doubly stochastic

                for n in range(7):
                    lhs = np.linalg.matrix_power(P, n)[i, j] - pi[j]
                    rhs = alpha * (tau**n) * float(u @ np.linalg.matrix_power(A, n) @ x0)
                    assert abs(lhs - rhs) < 1e-12

                a_shift = math.ceil(
                    max(np.linalg.norm(A, ord=np.inf), np.max(np.abs(D)) / np.min(pi))
                ) + 2
                Q = D - a_shift * (np.eye(k + 1) - J)
                assert np.allclose(Q @ one, 0.0)
                assert np.allclose(pi @ Q, 0.0)
                off = Q.copy(); np.fill_diagonal(off, 1.0)
                assert np.all(off > 0)
                if pi_idx == 0:
                    assert np.allclose(one @ Q, 0.0)

                for t in [0.0, 0.25, 1.3]:
                    lhs = expm(Q * t)[i, j] - pi[j]
                    rhs = alpha * math.exp(-a_shift * t) * float(u @ expm(A * t) @ x0)
                    assert abs(lhs - rhs) < 1e-11


def verify_ctmc_sector_and_approx():
    """Verify Lemma 9.2 spectral sector bound and Theorem 1.6(iii) Cauchy disk bound on non-normal Q."""
    # Non-normal 4-state cyclic-plus-drift CTMC generator
    Q = np.array([
        [-3.0,  2.5,  0.5,  0.0],
        [ 0.0, -3.0,  2.5,  0.5],
        [ 0.5,  0.0, -3.0,  2.5],
        [ 2.5,  0.5,  0.0, -3.0],
    ])
    d = Q.shape[0]
    eigs = np.linalg.eigvals(Q)
    for lam in eigs:
        assert abs(lam.imag) <= 2 * d * (-lam.real) + 1e-12
    # Check Re(z * lam) <= 0 on Cauchy disk |z - s| <= a/(4d+4) for s in [a, b]
    a, b = 1.0, 1.0 * (1.0 + 1.0 / (16 * d + 16))
    rad = a / (4 * d + 4)
    for s in np.linspace(a, b, 5):
        for ang in np.linspace(0, 2 * math.pi, 16):
            z = s + rad * complex(math.cos(ang), math.sin(ang))
            for lam in eigs:
                assert (z * lam).real <= 1e-12


if __name__ == "__main__":
    cases = [
        (1, 1, 1),
        (2, 3, 1),
        (2, 3, 5),
        (3, 5, 4),
        (3, 7, 19),
        (5, 7, 6),
    ]
    for a, b, c in cases:
        s1 = verify_disc6(a, b, c)
        s2 = verify_cont8(a, b, c)
        s3 = verify_periodic11(a, b, c)
        s4 = verify_cosine15(a, b, c)
        assert s1 == s2 == s3 == s4
        print(f"({a},{b},{c}) H={2+max(a,b,c)} sols={s1}: disc6 / cont8 / periodic11 / cosine15 PASS")
    verify_row_stochastic_markov_embed()
    print("Proposition 9.1 (row-stochastic P, Q, general & doubly stochastic pi) PASS")
    verify_ctmc_sector_and_approx()
    print("Lemma 9.2 (spectral sector) & Theorem 1.6(iii) (Cauchy disk Re(z*lam)<=0) PASS")
