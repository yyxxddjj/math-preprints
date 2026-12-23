#!/usr/bin/env python3
"""Symbolic sanity verification for the explicit algebraic identities in
Sections 6 and 7 of 'Equivalence of Ehrenpreis Ideal Closure,
Linear-Precision Exponential Separation, and Quadratic Root Spacing'.
"""
import sympy as sp


def verify_five_variable_slice_identity():
    p, u, v, t, w, A2, A3, A4, A5, A6 = sp.symbols("p u v t w A2 A3 A4 A5 A6")
    eu, ev, et = sp.symbols("eu ev et")
    F2 = eu - 1
    F3 = ev - 1
    F4 = p * u * v * w - 1
    F5 = p * t + sp.I * v
    F6 = p * et - u
    F4_slice = F4.subs(p, 2 * sp.pi)
    F5_slice = F5.subs(p, 2 * sp.pi)
    F6_slice = F6.subs(p, 2 * sp.pi)
    # Assuming 1 = A2*F2 + A3*F3 + A4*F4_slice + A5*F5_slice + A6*F6_slice:
    diff = sp.simplify(
        (A2 * F2 + A3 * F3 + A4 * F4_slice + A5 * F5_slice + A6 * F6_slice)
        - (A2 * F2 + A3 * F3 + A4 * F4 + A5 * F5 + A6 * F6)
    )
    expected = -(p - 2 * sp.pi) * (A4 * u * v * w + A5 * t + A6 * et)
    assert sp.simplify(diff - expected) == 0, f"Mismatch: {diff} vs {expected}"
    print("[PASS] 5-variable ideal slice factorization verified.")


def verify_six_variable_system():
    p, u, v, t, r, s = sp.symbols("p u v t r s")
    F = sp.Matrix([
        sp.exp(sp.I * p) - 1,
        sp.exp(sp.I * u) - 1,
        sp.exp(sp.I * v) - 1,
        p * t + sp.I * v,
        u * r - p,
        s**2 + r - sp.exp(sp.I * t),
    ])
    J = F.jacobian([p, u, v, t, r, s])
    # Evaluate determinant on the locus exp(ip)=exp(iu)=exp(iv)=1
    det_on_locus = sp.simplify(
        J.det().subs({sp.exp(sp.I * p): 1, sp.exp(sp.I * u): 1, sp.exp(sp.I * v): 1})
    )
    assert sp.simplify(det_on_locus - (-2 * sp.I * p * u * s)) == 0, (
        f"Unexpected det: {det_on_locus}"
    )

    # Verify parameterizations (A, B, C) = (c^2, a*b, a*c) and (c, a, b) = (A*C, C^2, A*B)
    a, b, c, A, B, C = sp.symbols("a b c A B C", nonzero=True)
    A1, B1, C1 = c**2, a * b, a * c
    assert sp.simplify(B1 / C1 - b / c) == 0
    assert sp.simplify(A1 / C1 - c / a) == 0

    c2, a2, b2 = A * C, C**2, A * B
    assert sp.simplify(b2 / c2 - B / C) == 0
    assert sp.simplify(c2 / a2 - A / C) == 0

    # Verify degenerate variant pr - u = 0 at u = 0, p = 2*pi, v = -2*pi*n
    F_deg = sp.Matrix([
        sp.exp(sp.I * p) - 1,
        sp.exp(sp.I * u) - 1,
        sp.exp(sp.I * v) - 1,
        p * t + sp.I * v,
        p * r - u,
        s**2 + r - sp.exp(sp.I * t),
    ])
    J_deg = F_deg.jacobian([p, u, v, t, r, s])
    det_deg = sp.simplify(
        J_deg.det().subs({sp.exp(sp.I * p): 1, sp.exp(sp.I * u): 1, sp.exp(sp.I * v): 1})
    )
    assert sp.simplify(det_deg - (-2 * sp.I * p**2 * s)) == 0, (
        f"Unexpected degenerate det: {det_deg}"
    )
    print("[PASS] 6-variable quadratic system Jacobian, reparameterizations, and degenerate check verified.")


def verify_quadratization_jacobians():
    # 1. Input block Jacobian: e^{ip0}-1, e^{iu1}-1, (p0 + eps*u1)*p1 - u1
    p0, u1, p1, eps = sp.symbols("p0 u1 p1 eps")
    F_in = sp.Matrix([
        sp.exp(sp.I * p0) - 1,
        sp.exp(sp.I * u1) - 1,
        (p0 + eps * u1) * p1 - u1,
    ])
    J_in = F_in.jacobian([p0, u1, p1])
    det_in = sp.simplify(
        J_in.det().subs({sp.exp(sp.I * p0): 1, sp.exp(sp.I * u1): 1})
    )
    assert sp.simplify(det_in - (-(p0 + eps * u1))) == 0

    # 2. Algebraic constant quadratization (example degree d = 4)
    c1, c2, c3, c4 = sp.symbols("c1 c2 c3 c4")
    a0, a1, a2, a3, a4 = sp.symbols("a0 a1 a2 a3 a4")
    F_alg = sp.Matrix([
        c2 - c1**2,
        c3 - c1 * c2,
        c4 - c1 * c3,
        a0 + a1 * c1 + a2 * c2 + a3 * c3 + a4 * c4,
    ])
    J_alg = F_alg.jacobian([c1, c2, c3, c4])
    q_prime = a1 + 2 * a2 * c1 + 3 * a3 * c1**2 + 4 * a4 * c1**3
    det_alg = sp.simplify(
        J_alg.det().subs({c2: c1**2, c3: c1**3, c4: c1**4})
    )
    assert sp.simplify(abs(det_alg / q_prime) - 1) == 0 or sp.simplify(det_alg + q_prime) == 0 or sp.simplify(det_alg - q_prime) == 0
    print(f"[PASS] Quadratization Jacobians verified (det_alg = {det_alg}).")


if __name__ == "__main__":
    verify_five_variable_slice_identity()
    verify_six_variable_system()
    verify_quadratization_jacobians()
