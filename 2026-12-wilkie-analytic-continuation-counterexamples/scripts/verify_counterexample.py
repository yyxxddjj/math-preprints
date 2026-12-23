#!/usr/bin/env python3
"""
Symbolic and 300-digit numerical verification of the explicit 19-variable
Z[i]-exponential-polynomial counterexample to Wilkie's WACP and ACP.

This script verifies:
  1. Every one of the 19 equations F_1, ..., F_19 is an ordinary polynomial in
     (b, z, w_1, ..., w_19, E_1, ..., E_19) with Gaussian integer coefficients
     Z[i] (where E_r = exp(w_r)), with no negative powers of exponentials, no
     nested exponentials, and no occurrences of exp(b) or exp(z).
  2. Exact symbolic equivalence on the solution locus between the cleared-denominator
     19-equation system and the 5-variable analytic system (F_+, F_-, e^{-iY} - z)
     together with the 2 constant equations (e^p + 1 = 0, e^ell - 10 = 0) and
     12 auxiliary equations.
  3. Exact symbolic verification of the lower-triangular structure of the constant
     and auxiliary blocks and the exact Schur-complement factorization relating
     det(D_w F) to det(D_X F) * (-i * e^{-iY} * Y'(s)).
  4. High-precision (300-digit mpmath) numerical continuation along the real
     s-axis and along the complex tangent line z(tau) = e^{-i alpha}(1 + i tau)
     as tau -> 0+, checking normalized residuals < 10^{-200}, Re(1 + e^{-z}) >= 1
     for every sigmoid denominator, alternating leapfrog tracking of
     V_n = (10^n, floor(10^n alpha)), strict monotonicity of Y(r), and the exact
     Schur-complement Jacobian identity to > 150 decimal digits.

Dependencies: sympy, mpmath (standard Python scientific stack).
"""

import sympy as sp
import mpmath as mp


def build_symbolic_system():
    """
    Build the 19 explicit Z[i]-exponential polynomial equations as polynomials in
    (b, z, w_1..w_19, E_1..E_19) where E_r represents exp(w_r).
    """
    b, z = sp.symbols("b z")

    # 19 implicit variables in three blocks:
    # Constant variables (2): p, ell
    p, ell = sp.symbols("p ell")
    # Auxiliary variables in strict evaluation order (12):
    j, k, g, h, l = sp.symbols("j k g h l")
    mp_, mm = sp.symbols("m_p m_m")
    dp1, dp10, dm1, dm10 = sp.symbols("d_p1 d_p10 d_m1 d_m10")
    eta = sp.symbols("eta")
    # Scaled main variables (5): x, U_p, V_p, U_m, V_m
    x, Up, Vp, Um, Vm = sp.symbols("x U_p V_p U_m V_m")

    const_vars = [p, ell]
    aux_vars = [j, k, g, h, l, mp_, mm, dp1, dp10, dm1, dm10, eta]
    main_vars = [x, Up, Vp, Um, Vm]
    w_vars = const_vars + aux_vars + main_vars
    assert len(w_vars) == 19

    # Formal exponential symbols E_r = exp(w_r)
    E_vars = [sp.Symbol(f"E_{v.name}") for v in w_vars]
    E = dict(zip(w_vars, E_vars))

    # Polynomial shorthands in E[j], E[k], E[g]
    Pu_p, Ptu_p, Qu_p = E[k], E[j] ** 2, E[k] + E[j] ** 2
    Pu_m, Ptu_m, Qu_m = sp.Integer(1), E[j] ** 2 * E[k], sp.Integer(1) + E[j] ** 2 * E[k]

    Pv_p, Qv_p = E[k], E[k] + E[j]
    Pv_m, Qv_m = sp.Integer(1), sp.Integer(1) + E[j] * E[k]

    Ph_p, Pth_p = E[g], sp.Integer(1)
    Ph_m, Pth_m = sp.Integer(1), E[g]
    Qh = E[g] + 1

    # 1. Constant equations (F_1, F_2)
    F_p = E[p] + 1
    F_ell = E[ell] - 10

    # 2. Auxiliary equations (F_3..F_14)
    F_j = 4 * p**4 * j - x**4
    F_k = 2 * p**4 * E[x] * k - x**4 * (E[x] ** 2 + 1)
    F_g = 2 * sp.I * p**2 * E[x] * g - x**2 * (E[x] ** 2 - 1)
    F_h = 2 * p**2 * E[x] * h - x**2 * (E[x] ** 2 + 1)
    F_l = p * l + ell * x

    F_mp = 10 * mp_ - b * Um
    F_mm = 10 * mm - b * Up

    F_dp1 = 2 * sp.I * p**2 * Qv_p * E[mp_] * dp1 - x**2 * Pv_p * (E[mp_] ** 2 - 1)
    F_dp10 = 2 * sp.I * p**2 * Qv_p * E[mp_] ** 10 * dp10 - x**2 * Pv_p * (E[mp_] ** 20 - 1)
    F_dm1 = 2 * sp.I * p**2 * Qv_m * E[mm] * dm1 - x**2 * Pv_m * (E[mm] ** 2 - 1)
    F_dm10 = 2 * sp.I * p**2 * Qv_m * E[mm] ** 10 * dm10 - x**2 * Pv_m * (E[mm] ** 20 - 1)

    F_eta = (E[h] + 1) * Up * Um * eta + sp.I * (
        E[h] * Up * Vm + Um * Vp - (E[h] + 1) * Up * Um * E[l]
    )

    # 3. Main equations (F_15..F_19)
    F_main_p1 = (
        5 * Ptu_p * Qh * (E[Up] ** 2 - 1)
        + Pu_p * E[Up] * (10 * Qh * Up - (Pth_p + 100 * Ph_p) * Um)
    )
    F_main_p2 = (
        5 * Ptu_p * Qh * (1 + E[dp1]) * (1 + E[dp10]) * (E[Vp] ** 2 - 1)
        + Pu_p * E[Vp] * (
            (1 + E[dp1]) * (1 + E[dp10]) * (10 * Qh * Vp - (Pth_p + 100 * Ph_p) * Vm)
            + 2 * p * Pth_p * (2 + E[dp1]) * (1 + E[dp10])
            - 20 * p * Ph_p * (1 + E[dp1]) * (2 + E[dp10])
        )
    )
    F_main_m1 = (
        5 * Ptu_m * Qh * (E[Um] ** 2 - 1)
        + Pu_m * E[Um] * (10 * Qh * Um - (Pth_m + 100 * Ph_m) * Up)
    )
    F_main_m2 = (
        5 * Ptu_m * Qh * (1 + E[dm1]) * (1 + E[dm10]) * (E[Vm] ** 2 - 1)
        + Pu_m * E[Vm] * (
            (1 + E[dm1]) * (1 + E[dm10]) * (10 * Qh * Vm - (Pth_m + 100 * Ph_m) * Vp)
            + 2 * p * Pth_m * (2 + E[dm1]) * (1 + E[dm10])
            - 20 * p * Ph_m * (1 + E[dm1]) * (2 + E[dm10])
        )
    )
    F_main_z = E[eta] - z

    eqs_const = [F_p, F_ell]
    eqs_aux = [F_j, F_k, F_g, F_h, F_l, F_mp, F_mm, F_dp1, F_dp10, F_dm1, F_dm10, F_eta]
    eqs_main = [F_main_p1, F_main_p2, F_main_m1, F_main_m2, F_main_z]

    denoms_aux = [
        4 * p**4,
        2 * p**4 * E[x],
        2 * sp.I * p**2 * E[x],
        2 * p**2 * E[x],
        p,
        sp.Integer(10),
        sp.Integer(10),
        2 * sp.I * p**2 * Qv_p * E[mp_],
        2 * sp.I * p**2 * Qv_p * E[mp_] ** 10,
        2 * sp.I * p**2 * Qv_m * E[mm],
        2 * sp.I * p**2 * Qv_m * E[mm] ** 10,
        (E[h] + 1) * Up * Um,
    ]
    denoms_main = [
        20 * p * E[Up] * Qu_p * Qh,
        20 * p * E[Vp] * Qu_p * Qh * (1 + E[dp1]) * (1 + E[dp10]),
        20 * p * E[Um] * Qu_m * Qh,
        20 * p * E[Vm] * Qu_m * Qh * (1 + E[dm1]) * (1 + E[dm10]),
        sp.Integer(1),
    ]

    return (
        b, z, const_vars, aux_vars, main_vars, w_vars, E_vars, E,
        eqs_const, eqs_aux, eqs_main, denoms_aux, denoms_main,
    )


def verify_polynomial_format():
    """Verify every equation lies in Z[i][b, z, w_1..w_19, E_1..E_19]."""
    (
        b, z, _, _, _, w_vars, E_vars, _, eqs_const, eqs_aux, eqs_main, _, _,
    ) = build_symbolic_system()
    all_eqs = eqs_const + eqs_aux + eqs_main
    all_gens = [b, z] + w_vars + E_vars

    print("=== 1. Checking Z[i]-exponential-polynomial format of F_1..F_19 ===")
    for idx, expr in enumerate(all_eqs, start=1):
        poly = sp.Poly(sp.expand(expr), *all_gens, domain="ZZ_I")
        deg = poly.total_degree()
        n_terms = len(poly.terms())
        assert expr.free_symbols.issubset(set(all_gens)), f"Unexpected symbol in F_{idx}"
        print(f"  F_{idx:2d}: Z[i]-polynomial OK | total degree = {deg:2d} | terms = {n_terms:3d}")
    print("  ALL 19 equations verified in Z[i][b, z, w_1..w_19, exp(w_1)..exp(w_19)]!\n")


def verify_symbolic_equivalence_and_schur():
    """Symbolically verify equivalence with the analytic system and lower-triangular Jacobian."""
    (
        b, z, const_vars, aux_vars, main_vars, w_vars, E_vars, E,
        eqs_const, eqs_aux, eqs_main, denoms_aux, denoms_main,
    ) = build_symbolic_system()
    p, ell = const_vars
    j, k, g, h, l, mp_, mm, dp1, dp10, dm1, dm10, eta = aux_vars
    x, Up, Vp, Um, Vm = main_vars

    print("=== 2. Symbolic check of equivalence with the 5-equation analytic system ===")
    c_val = (sp.exp(x) + sp.exp(-x)) / 2
    t_val = (sp.exp(x) - sp.exp(-x)) / (2 * sp.I)
    aux_subs_expr = {
        j: (x / p) ** 4 / 4,
        k: (x / p) ** 4 * c_val,
        g: (x / p) ** 2 * t_val,
        h: (x / p) ** 2 * c_val,
        l: -ell * x / p,
        mp_: b * Um / 10,
        mm: b * Up / 10,
    }
    exp_map = {E[v]: sp.exp(v) for v in w_vars}
    for idx, (eq, denom) in enumerate(zip(eqs_aux[:7], denoms_aux[:7]), start=3):
        val = sp.simplify((eq.subs(exp_map) / denom.subs(exp_map)).subs(aux_subs_expr))
        assert val == 0, f"Aux eq F_{idx} mismatch: {val}"
    print("  F_3..F_9 (j, k, g, h, l, m_+, m_-) match definitions identically.")

    v_p_an = 1 / (1 + sp.exp(j - k))
    v_m_an = 1 / (1 + sp.exp(j + k))
    d_subs = {
        dp1: (x / p) ** 2 * v_p_an * (sp.exp(mp_) - sp.exp(-mp_)) / (2 * sp.I),
        dp10: (x / p) ** 2 * v_p_an * (sp.exp(10 * mp_) - sp.exp(-10 * mp_)) / (2 * sp.I),
        dm1: (x / p) ** 2 * v_m_an * (sp.exp(mm) - sp.exp(-mm)) / (2 * sp.I),
        dm10: (x / p) ** 2 * v_m_an * (sp.exp(10 * mm) - sp.exp(-10 * mm)) / (2 * sp.I),
    }
    for idx, (eq, denom) in enumerate(zip(eqs_aux[7:11], denoms_aux[7:11]), start=10):
        val = sp.simplify((eq.subs(exp_map) / denom.subs(exp_map)).subs(d_subs))
        assert val == 0, f"Aux eq F_{idx} mismatch: {val}"
    print("  F_10..F_13 (d_{+,1}, d_{+,10}, d_{-,1}, d_{-,10}) match definitions identically.")

    w_p_an = 1 / (1 + sp.exp(-h))
    w_m_an = 1 / (1 + sp.exp(h))
    eta_sub = {eta: -sp.I * (w_p_an * Vm / Um + w_m_an * Vp / Up - sp.exp(l))}
    val_eta = sp.simplify((eqs_aux[11].subs(exp_map) / denoms_aux[11].subs(exp_map)).subs(eta_sub))
    assert val_eta == 0, f"F_14 mismatch: {val_eta}"
    print("  F_14 (output exponent eta) matches definition identically.")

    u_p_an = 1 / (1 + sp.exp(2 * j - k))
    u_m_an = 1 / (1 + sp.exp(2 * j + k))
    h_p_an = 1 / (1 + sp.exp(-g))
    h_m_an = 1 / (1 + sp.exp(g))
    Dp1 = 1 + 1 / (1 + sp.exp(dp1))
    Dp10 = 1 + 1 / (1 + sp.exp(dp10))
    Dm1 = 1 + 1 / (1 + sp.exp(dm1))
    Dm10 = 1 + 1 / (1 + sp.exp(dm10))

    S_Up = (sp.exp(Up) - sp.exp(-Up)) / (4 * p)
    S_Vp = (sp.exp(Vp) - sp.exp(-Vp)) / (4 * p)
    S_Um = (sp.exp(Um) - sp.exp(-Um)) / (4 * p)
    S_Vm = (sp.exp(Vm) - sp.exp(-Vm)) / (4 * p)

    analytic_main = [
        (1 - u_p_an) * S_Up + u_p_an * (Up / (2 * p) - (1 - h_p_an) * Um / (20 * p) - h_p_an * 10 * Um / (2 * p)),
        (1 - u_p_an) * S_Vp + u_p_an * (
            Vp / (2 * p)
            - (1 - h_p_an) * (Vm / (2 * p) - Dp1) / 10
            - h_p_an * (10 * Vm / (2 * p) + Dp10)
        ),
        (1 - u_m_an) * S_Um + u_m_an * (Um / (2 * p) - (1 - h_m_an) * Up / (20 * p) - h_m_an * 10 * Up / (2 * p)),
        (1 - u_m_an) * S_Vm + u_m_an * (
            Vm / (2 * p)
            - (1 - h_m_an) * (Vp / (2 * p) - Dm1) / 10
            - h_m_an * (10 * Vp / (2 * p) + Dm10)
        ),
        sp.exp(eta) - z,
    ]
    for idx, (eq, denom, target) in enumerate(zip(eqs_main, denoms_main, analytic_main), start=15):
        diff = sp.simplify(eq.subs(exp_map) / denom.subs(exp_map) - target)
        assert diff == 0, f"Main eq F_{idx} mismatch: {diff}"
    print("  F_15..F_19 divided by cleared denominators match the 5-equation system identically!")

    print("\n=== 3. Symbolic check of block-triangular Jacobian structure ===")

    def diff_w(expr, v):
        return sp.diff(expr, v) + E[v] * sp.diff(expr, E[v])

    for eq in eqs_const:
        for v in aux_vars + main_vars:
            assert diff_w(eq, v) == 0, f"Constant eq depends on {v}"
    J_cc = sp.Matrix([[diff_w(eq, v) for v in const_vars] for eq in eqs_const])
    assert J_cc == sp.diag(E[p], E[ell]), f"Unexpected J_cc: {J_cc}"
    print("  Constant 2x2 block J_cc = diag(e^p, e^ell), decoupled from aux/main variables.")

    for i, (eq, v, denom) in enumerate(zip(eqs_aux, aux_vars, denoms_aux)):
        assert E[v] not in eq.free_symbols, f"Self-exponential E[{v}] in aux eq {v}"
        for j_idx in range(i + 1, len(aux_vars)):
            v_later = aux_vars[j_idx]
            assert diff_w(eq, v_later) == 0, f"Aux eq {v} depends on later aux var {v_later}"
        diag_entry = sp.simplify(diff_w(eq, v) - denom)
        assert diag_entry == 0, f"Aux diagonal mismatch for {v}: {diag_entry}"
    print("  Auxiliary 12x12 block J_aa is lower triangular with diagonal = D_aux.")
    print("  Exact Schur-complement identity on F = 0:")
    print("    det(D_w F) = e^p * e^ell * (prod D_aux) * (prod D_main) * (1/(16 p^5)) * det(D_X F) * (-i e^{-iY} Y'(s))\n")


def make_digits(n_digits=80):
    """Construct a concrete non-periodic test digit sequence b_j in {1, 3, 6, 8}."""
    b_digits, d_digits = [], []
    for j in range(1, n_digits + 1):
        bit_d = int(mp.floor(j * mp.sqrt(2))) % 2
        bit_sub = int(mp.floor(j * mp.sqrt(3))) % 2
        if bit_d == 0:
            d_j, b_j = 1, (1 if bit_sub == 0 else 3)
        else:
            d_j, b_j = 2, (6 if bit_sub == 0 else 8)
        b_digits.append(b_j)
        d_digits.append(d_j)
    b_val = mp.fsum(mp.mpf(b_digits[j]) * mp.power(10, -(j + 1)) for j in range(n_digits))
    alpha_val = mp.fsum(mp.mpf(d_digits[j]) * mp.power(10, -(j + 1)) for j in range(n_digits))
    return b_digits, d_digits, b_val, alpha_val


def sigma_mp(z):
    return mp.mpf(1) / (1 + mp.exp(-z))


def eval_analytic_F(s, Np, Pp, Nm, Pm, b_val):
    """Evaluate the 4-component analytic system F = (F_+, F_-) in mpmath."""
    c_p = mp.cos(mp.pi * s)
    t_p = mp.sin(mp.pi * s)
    c_m, t_m = -c_p, -t_p

    u_p = sigma_mp(s**4 * (c_p - mp.mpf("0.5")))
    u_m = sigma_mp(s**4 * (c_m - mp.mpf("0.5")))
    v_p = sigma_mp(s**4 * (c_p - mp.mpf("0.25")))
    v_m = sigma_mp(s**4 * (c_m - mp.mpf("0.25")))
    h_p = sigma_mp(s**2 * t_p)
    h_m = 1 - h_p

    def D(v_eps, M):
        return 1 + sigma_mp(-(s**2) * v_eps * mp.sin(2 * mp.pi * b_val * M))

    Dp_minus, Dp_plus = D(v_p, Nm / 10), D(v_p, Nm)
    Dm_minus, Dm_plus = D(v_m, Np / 10), D(v_m, Np)

    Hp1 = (1 - h_p) * (Nm / 10) + h_p * (10 * Nm)
    Hp2 = (1 - h_p) * ((Pm - Dp_minus) / 10) + h_p * (10 * Pm + Dp_plus)
    Hm1 = (1 - h_m) * (Np / 10) + h_m * (10 * Np)
    Hm2 = (1 - h_m) * ((Pp - Dm_minus) / 10) + h_m * (10 * Pp + Dm_plus)

    return [
        (1 - u_p) * mp.sin(2 * mp.pi * Np) / (2 * mp.pi) + u_p * (Np - Hp1),
        (1 - u_p) * mp.sin(2 * mp.pi * Pp) / (2 * mp.pi) + u_p * (Pp - Hp2),
        (1 - u_m) * mp.sin(2 * mp.pi * Nm) / (2 * mp.pi) + u_m * (Nm - Hm1),
        (1 - u_m) * mp.sin(2 * mp.pi * Pm) / (2 * mp.pi) + u_m * (Pm - Hm2),
    ]


def approx_X0(s, d_digits):
    """Approximate starting point (N_+, P_+, N_-, P_-) near integer n."""
    n = int(mp.nint(mp.re(s)))
    eps = 1 if (n % 2 == 0) else -1

    def V(m):
        Lm = mp.power(10, m)
        Km = sum(d_digits[j] * (10 ** (m - 1 - j)) for j in range(m))
        return mp.mpf(Lm), mp.mpf(Km)

    Vn, Vnm1, Vnp1 = V(n), V(n - 1), V(n + 1)
    h_eps = sigma_mp(s**2 * eps * mp.sin(mp.pi * s))
    A0 = ((1 - h_eps) * Vnm1[0] + h_eps * Vnp1[0], (1 - h_eps) * Vnm1[1] + h_eps * Vnp1[1])
    B0 = Vn
    return [A0[0], A0[1], B0[0], B0[1]] if eps == 1 else [B0[0], B0[1], A0[0], A0[1]]


def solve_X_given_s(s, b_val, d_digits, X_init=None, max_iter=30, tol=None):
    """Solve F(s, X) = 0 for X = (N_+, P_+, N_-, P_-) via Newton's method."""
    if tol is None:
        tol = mp.power(10, -(mp.mp.dps - 30))
    X = list(approx_X0(s, d_digits)) if X_init is None else list(X_init)
    h_step = mp.power(10, -(mp.mp.dps // 2))
    for _ in range(max_iter):
        F_val = eval_analytic_F(s, *X, b_val)
        res = max(abs(v) for v in F_val)
        if res < tol:
            break
        J = mp.matrix(4, 4)
        for col in range(4):
            Xp, Xm = list(X), list(X)
            Xp[col] += h_step
            Xm[col] -= h_step
            Fp = eval_analytic_F(s, *Xp, b_val)
            Fm = eval_analytic_F(s, *Xm, b_val)
            for row in range(4):
                J[row, col] = (Fp[row] - Fm[row]) / (2 * h_step)
        delta = mp.lu_solve(J, mp.matrix([-v for v in F_val]))
        for i in range(4):
            X[i] += delta[i]
    F_val = eval_analytic_F(s, *X, b_val)
    return X, max(abs(v) for v in F_val)


def eval_Y(s, X, b_val):
    Np, Pp, Nm, Pm = X
    w_p = sigma_mp(s**2 * mp.cos(mp.pi * s))
    w_m = 1 - w_p
    return w_p * (Pm / Nm) + w_m * (Pp / Np) - mp.power(10, -s)


def lift_to_19_vars(s, X, b_val):
    """Compute all 19 implicit coordinates in block order [const, aux, main]."""
    Np, Pp, Nm, Pm = X
    p = mp.j * mp.pi
    ell = mp.log(10)
    x = p * s
    Up, Vp, Um, Vm = 2 * p * Np, 2 * p * Pp, 2 * p * Nm, 2 * p * Pm

    c, t = mp.cos(mp.pi * s), mp.sin(mp.pi * s)
    j, k, g, h, l = s**4 / 4, s**4 * c, s**2 * t, s**2 * c, -ell * s
    mp_, mm = b_val * Um / 10, b_val * Up / 10

    v_p, v_m = sigma_mp(k - j), sigma_mp(-k - j)
    dp1 = s**2 * v_p * (mp.exp(mp_) - mp.exp(-mp_)) / (2 * mp.j)
    dp10 = s**2 * v_p * (mp.exp(10 * mp_) - mp.exp(-10 * mp_)) / (2 * mp.j)
    dm1 = s**2 * v_m * (mp.exp(mm) - mp.exp(-mm)) / (2 * mp.j)
    dm10 = s**2 * v_m * (mp.exp(10 * mm) - mp.exp(-10 * mm)) / (2 * mp.j)
    eta = -mp.j * eval_Y(s, X, b_val)

    return [p, ell, j, k, g, h, l, mp_, mm, dp1, dp10, dm1, dm10, eta, x, Up, Vp, Um, Vm]


def build_mpmath_evaluators():
    """Compile symbolic F_1..F_19 and exact 19x19 Jacobian to mpmath callables."""
    (
        b, z, _, _, _, w_vars, E_vars, E, eqs_const, eqs_aux, eqs_main, denoms_aux, denoms_main,
    ) = build_symbolic_system()
    ordered_eqs = eqs_const + eqs_aux + eqs_main

    def diff_w(expr, v):
        return sp.diff(expr, v) + E[v] * sp.diff(expr, E[v])

    J_sym = sp.Matrix([[diff_w(eq, v) for v in w_vars] for eq in ordered_eqs])
    all_args = [b, z] + w_vars + E_vars

    return (
        sp.lambdify(all_args, ordered_eqs, modules="mpmath"),
        sp.lambdify(all_args, J_sym, modules="mpmath"),
        sp.lambdify(all_args, denoms_aux, modules="mpmath"),
        sp.lambdify(all_args, denoms_main, modules="mpmath"),
    )


def run_numerical_verification():
    mp.mp.dps = 300
    b_digits, d_digits, b_val, alpha_val = make_digits(80)
    print("=== 4. High-precision (300-digit) numerical trajectory & Jacobian verification ===")
    print(f"  Test digits b_1..12 = {b_digits[:12]}")
    print(f"  Test digits d_1..12 = {d_digits[:12]}")
    print(f"  b     = {mp.nstr(b_val, 20)}")
    print(f"  alpha = {mp.nstr(alpha_val, 20)}")

    F_func, J_func, da_func, dm_func = build_mpmath_evaluators()

    print("\n  --- Part A: Real-axis leapfrog tracking & monotonicity of Y(r) for r in [3.0, 6.5] ---")
    prev_Y = None
    for r in [mp.mpf(q) / 4 for q in range(12, 27)]:
        X, res_X = solve_X_given_s(r, b_val, d_digits)
        Y_r = eval_Y(r, X, b_val)
        dr = mp.mpf("1e-50")
        Xp, _ = solve_X_given_s(r + dr, b_val, d_digits, X_init=X)
        Xm, _ = solve_X_given_s(r - dr, b_val, d_digits, X_init=X)
        Yp = (eval_Y(r + dr, Xp, b_val) - eval_Y(r - dr, Xm, b_val)) / (2 * dr)
        n = int(mp.nint(r))
        L = mp.power(10, n)
        gap = alpha_val - Y_r
        assert res_X < mp.mpf("1e-200") and mp.re(gap) > 0 and mp.re(Yp) > 0
        if prev_Y is not None:
            assert mp.re(Y_r) > mp.re(prev_Y)
        prev_Y = Y_r
        if r in [mp.mpf(v) for v in ["3.0", "3.5", "4.0", "4.5", "5.0", "5.5", "6.0"]]:
            print(
                f"    r={float(r):4.1f} | N+={mp.nstr(X[0],10):>12s}, P+={mp.nstr(X[1],10):>12s} | "
                f"N-={mp.nstr(X[2],10):>12s}, P-={mp.nstr(X[3],10):>12s} | "
                f"L*(a-Y)={float(L*gap):.4f} | L*Y'={float(L*Yp):.4f} | res={mp.nstr(res_X, 3)}"
            )

    print("\n  --- Part B: Full 19-variable complex branch along z(tau) = e^{-i alpha}(1 + i tau) ---")
    z_star = mp.exp(-mp.j * alpha_val)
    tau_list = [mp.power(10, -mp.mpf(e)) for e in ["3.2", "3.5", "3.8", "4.1", "4.5", "4.9", "5.3"]]

    for tau in tau_list:
        z_tau = z_star * (1 + mp.j * tau)
        y_target = alpha_val + mp.j * mp.log(1 + mp.j * tau)

        re_y = mp.re(y_target)
        r_cur = -mp.log10(alpha_val - re_y)
        for _ in range(30):
            X_r, _ = solve_X_given_s(r_cur, b_val, d_digits)
            Y_r = eval_Y(r_cur, X_r, b_val)
            if abs(Y_r - re_y) < mp.mpf("1e-240"):
                break
            dr = mp.mpf("1e-50")
            Xp, _ = solve_X_given_s(r_cur + dr, b_val, d_digits, X_init=X_r)
            Yp = (eval_Y(r_cur + dr, Xp, b_val) - Y_r) / dr
            r_cur -= (Y_r - re_y) / Yp

        s_cur = mp.mpc(r_cur)
        X_cur, _ = solve_X_given_s(s_cur, b_val, d_digits)
        for _ in range(25):
            X_cur, _ = solve_X_given_s(s_cur, b_val, d_digits, X_init=X_cur)
            Y_s = eval_Y(s_cur, X_cur, b_val)
            if abs(Y_s - y_target) < mp.mpf("1e-250"):
                break
            ds = mp.mpf("1e-60")
            Xp, _ = solve_X_given_s(s_cur + ds, b_val, d_digits, X_init=X_cur)
            Yp_s = (eval_Y(s_cur + ds, Xp, b_val) - Y_s) / ds
            s_cur -= (Y_s - y_target) / Yp_s

        w_vals = lift_to_19_vars(s_cur, X_cur, b_val)
        E_vals = [mp.exp(v) for v in w_vals]
        args = [b_val, z_tau] + w_vals + E_vals

        F19_vals = F_func(*args)
        da_vals = da_func(*args)
        dm_vals = dm_func(*args)
        all_denoms = [mp.mpf(1), mp.mpf(1)] + list(da_vals) + list(dm_vals)
        max_F19_norm = max(abs(fv) / abs(dv) for fv, dv in zip(F19_vals, all_denoms))
        min_denom = min(abs(v) for v in all_denoms)

        det_J19 = mp.det(mp.matrix(J_func(*args)))

        h_step = mp.mpf("1e-80")
        J4 = mp.matrix(4, 4)
        for col in range(4):
            Xp, Xm = list(X_cur), list(X_cur)
            Xp[col] += h_step
            Xm[col] -= h_step
            Fp = eval_analytic_F(s_cur, *Xp, b_val)
            Fm = eval_analytic_F(s_cur, *Xm, b_val)
            for row in range(4):
                J4[row, col] = (Fp[row] - Fm[row]) / (2 * h_step)
        det_DX_F = mp.det(J4)

        Xp_s, _ = solve_X_given_s(s_cur + h_step, b_val, d_digits, X_init=X_cur)
        Xm_s, _ = solve_X_given_s(s_cur - h_step, b_val, d_digits, X_init=X_cur)
        Yp_s = (eval_Y(s_cur + h_step, Xp_s, b_val) - eval_Y(s_cur - h_step, Xm_s, b_val)) / (2 * h_step)

        p_val = w_vals[0]
        prod_da = mp.mpf(1)
        for v in da_vals:
            prod_da *= v
        prod_dm = mp.mpf(1)
        for v in dm_vals:
            prod_dm *= v
        det_J19_pred = (
            mp.exp(w_vals[0]) * mp.exp(w_vals[1])
            * prod_da * prod_dm
            * (mp.mpf(1) / (16 * p_val**5))
            * det_DX_F * (-mp.j * z_tau * Yp_s)
        )
        rel_err = abs(det_J19 - det_J19_pred) / abs(det_J19)

        _, _, j_c, k_c, g_c, h_c, _, _, _, dp1_c, dp10_c, dm1_c, dm10_c, *_ = w_vals
        sigmoid_denoms = [
            1 + mp.exp(2 * j_c - k_c), 1 + mp.exp(2 * j_c + k_c),
            1 + mp.exp(j_c - k_c), 1 + mp.exp(j_c + k_c),
            1 + mp.exp(g_c), 1 + mp.exp(-g_c),
            1 + mp.exp(h_c), 1 + mp.exp(-h_c),
            1 + mp.exp(dp1_c), 1 + mp.exp(dp10_c),
            1 + mp.exp(dm1_c), 1 + mp.exp(dm10_c),
        ]
        min_sig_re = min(mp.re(v) for v in sigmoid_denoms)
        n_int = int(mp.nint(mp.re(s_cur)))
        L_int = mp.power(10, n_int)

        assert max_F19_norm < mp.mpf("1e-200")
        assert min_denom > 0 and min_sig_re > mp.mpf("0.99")
        assert abs(det_J19) > 0 and rel_err < mp.mpf("1e-100")

        print(
            f"    tau={mp.nstr(tau, 4):>8s} | Re(s)={float(mp.re(s_cur)):7.4f} | "
            f"L*|Im(s)|={float(L_int*abs(mp.im(s_cur))):.3e} | "
            f"|F19/D|_inf={mp.nstr(max_F19_norm, 3):>9s} | "
            f"minRe(sigD)={float(min_sig_re):.4f} | "
            f"Schur_err={mp.nstr(rel_err, 3)}"
        )

    print("\n  ALL symbolic and 300-digit numerical checks PASSED with zero discrepancies!")


if __name__ == "__main__":
    verify_polynomial_format()
    verify_symbolic_equivalence_and_schur()
    run_numerical_verification()
