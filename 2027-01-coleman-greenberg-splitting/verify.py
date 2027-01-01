#!/usr/bin/env python3
"""Independent finite arithmetic checks for:
  1. The boundary example E: y^2 + xy = x^3 + 2 over F = Q(sqrt(3)) at p = 7
     (Section 4.4 / Theorem 1.2(iii)).
  2. The counterexample b_n = p * n^2 to the first-order interpolation criterion
     of Castella--Wang-Erickson (Remark 6.1).
  3. The inertia matrix-product identity used in Section 6.2.

Requires only the Python 3 standard library.
"""

from fractions import Fraction


def check_boundary_example() -> None:
    # E: y^2 + a1*x*y + a3*y = x^3 + a2*x^2 + a4*x + a6
    a1, a2, a3, a4, a6 = 1, 0, 0, 0, 2
    b2 = a1**2 + 4 * a2
    b4 = 2 * a4 + a1 * a3
    b6 = a3**2 + 4 * a6
    b8 = a1**2 * a6 + 4 * a2 * a6 - a1 * a3 * a4 + a2 * a3**2 - a4**2
    Delta = -b2**2 * b8 - 8 * b4**3 - 27 * b6**2 + 9 * b2 * b4 * b6
    c4 = b2**2 - 24 * b4
    c6 = -b2**3 + 36 * b2 * b4 - 216 * b6
    assert Delta == -1730, f"Unexpected discriminant {Delta}"
    assert c4 == 1 and c6 == -1729
    # Split multiplicative reduction at 2:
    # v_2(Delta) = 1, c4 = 1 (odd), tangent cone at (0,0) mod 2 is y(y+x)
    assert Delta % 2 == 0 and (Delta // 2) % 2 != 0
    assert c4 % 2 == 1
    assert Delta % 7 != 0, "E must have good reduction at 7"

    # Point count over F_7
    counts = []
    for x in range(7):
        c = sum(1 for y in range(7) if (y * y + x * y - x**3 - 2) % 7 == 0)
        counts.append(c)
    assert counts == [2, 0, 2, 0, 1, 2, 0], f"Unexpected counts {counts}"
    num_pts = sum(counts) + 1
    a7 = 7 + 1 - num_pts
    assert num_pts == 8 and a7 == 0

    # 7 is inert in Q(sqrt(3)) because 3 is a quadratic non-residue mod 7
    qr7 = {(x * x) % 7 for x in range(1, 7)}
    assert 3 not in qr7

    # Explicit linear-algebraic check of the filtered phi-module splitting over K = Q_49:
    # Represent D = H (+) AH with basis e_1 in H, e_2 = A e_1 in AH.
    # Since A^2 = -7 I, A has matrix [[0, -7], [1, 0]] in basis (e_1, e_2).
    # Over K x K (two embeddings), basis is (e1,0), (e2,0), (0,e1), (0,e2).
    # phi(u, w) = (Aw, Au) has 4x4 matrix Phi.
    # M_1 = (H_K, AH_K) = span{(e1,0), (0,e2)}, M_2 = (AH_K, H_K) = span{(e2,0), (0,e1)}.
    Phi = [
        [0, 0, 0, -7],
        [0, 0, 1, 0],
        [0, -7, 0, 0],
        [1, 0, 0, 0],
    ]
    # Idempotents projecting onto M_1 and M_2
    P1 = [
        [1, 0, 0, 0],
        [0, 0, 0, 0],
        [0, 0, 0, 0],
        [0, 0, 0, 1],
    ]
    P2 = [
        [0, 0, 0, 0],
        [0, 1, 0, 0],
        [0, 0, 1, 0],
        [0, 0, 0, 0],
    ]

    def matmul(X, Y):
        n = len(X)
        return [[sum(X[i][k] * Y[k][j] for k in range(n)) for j in range(n)] for i in range(n)]

    I4 = [[1 if i == j else 0 for j in range(4)] for i in range(4)]
    Z4 = [[0] * 4 for _ in range(4)]

    # Check orthogonal idempotents
    assert matmul(P1, P1) == P1
    assert matmul(P2, P2) == P2
    assert matmul(P1, P2) == Z4 and matmul(P2, P1) == Z4
    assert [[P1[i][j] + P2[i][j] for j in range(4)] for i in range(4)] == I4

    # Check commutation with phi: Phi * P_i = P_i * Phi
    assert matmul(Phi, P1) == matmul(P1, Phi)
    assert matmul(Phi, P2) == matmul(P2, Phi)

    # Check Phi^2 = -7 I4
    Phi2 = matmul(Phi, Phi)
    assert Phi2 == [[-7 if i == j else 0 for j in range(4)] for i in range(4)]

    # Check filtration Fil^1 = (H_K, H_K) = span{(e1,0), (0,e1)} is preserved:
    # P1 sends (e1,0) -> (e1,0) and (0,e1) -> 0 (labeled jumps (1, 0))
    # P2 sends (e1,0) -> 0 and (0,e1) -> (0,e1) (labeled jumps (0, 1))
    v_fil_1 = [1, 0, 0, 0]
    v_fil_2 = [0, 0, 1, 0]
    apply = lambda M, v: [sum(M[i][j] * v[j] for j in range(4)) for i in range(4)]
    assert apply(P1, v_fil_1) == v_fil_1 and apply(P1, v_fil_2) == [0, 0, 0, 0]
    assert apply(P2, v_fil_1) == [0, 0, 0, 0] and apply(P2, v_fil_2) == v_fil_2

    print("[PASS] Boundary example E: y^2 + xy = x^3 + 2 over Q(sqrt(3)) at p = 7 verified.")


def check_cwe_counterexample() -> None:
    # Verify b_n = p * n^2 satisfies all first-order congruences
    #   n == n' (mod (p-1) p^a) => b_n == b_{n'} (mod p^{a+1})
    # yet fails to match any affine function c0 + c1*p*(n-1) (mod p^2) on any mod (p-1) branch.
    for p in [5, 7, 11, 13, 17, 19, 23]:
        # Exhaustively test congruences for a = 0, 1, 2 on sample pairs
        for a in range(3):
            mod_in = (p - 1) * (p**a)
            mod_out = p ** (a + 1)
            for n in range(3, 3 + 2 * mod_in):
                n_prime = n + mod_in
                assert (p * n * n - p * n_prime * n_prime) % mod_out == 0

        # Check non-existence of (c0, c1) in (Z/p^2 Z)^2 matching b_n = p*n^2 on any branch i mod (p-1)
        for i in range(p - 1):
            # Take p representatives n >= 3 in branch i mod (p-1); they cover all residues mod p
            branch_ns = [n for n in range(3, 3 + p * (p - 1)) if n % (p - 1) == i][:p]
            assert len({n % p for n in branch_ns}) == p
            found = False
            for c0 in range(p * p):
                if c0 % p != 0:
                    continue  # necessary since b_n == 0 (mod p)
                for c1 in range(p):
                    if all((c0 + c1 * p * (n - 1) - p * n * n) % (p * p) == 0 for n in branch_ns):
                        found = True
                        break
                if found:
                    break
            assert not found, f"Unexpected affine match for p={p}, branch={i}"

    print("[PASS] Counterexample b_n = p*n^2 to first-order Lambda-interpolation verified for 5 <= p <= 23.")


def check_inertia_matrix_identity() -> None:
    # Verify over Q (representing exact rational specializations of chi(i), chi(j), u(i), u(j)):
    # 1. For upper-triangular rho_h(i) = [[a, x], [0, 1]], rho_h(j) = [[b, y], [0, 1]],
    #    (rho_h(i) - a I)(rho_h(j) - I) == 0 identically.
    for a, b, x, y in [
        (Fraction(3), Fraction(5), Fraction(7), Fraction(11)),
        (Fraction(-2, 3), Fraction(4, 5), Fraction(1, 7), Fraction(-9)),
    ]:
        M1 = [[0, x], [0, 1 - a]]
        M2 = [[b - 1, y], [0, 0]]
        prod = [
            [sum(M1[r][t] * M2[t][c] for t in range(2)) for c in range(2)]
            for r in range(2)
        ]
        assert prod == [[0, 0], [0, 0]]

    # 2. For R(i) = [[1, u_i], [0, a_i]], R(j) = [[1, u_j], [0, a_j]] with a_j != 1,
    #    (R(i) - a_i I)(R(j) - I) == 0 iff u_i == (u_j / (1 - a_j)) * (1 - a_i),
    #    in which case conjugating R(i) by C = [[1, c], [0, 1]] (i.e. C * R(i) * C^{-1})
    #    diagonalizes R(i).
    for a_i, a_j, u_j in [
        (Fraction(2, 5), Fraction(3, 7), Fraction(11, 13)),
        (Fraction(-4), Fraction(9, 2), Fraction(-3, 5)),
    ]:
        c = u_j / (1 - a_j)
        u_i = c * (1 - a_i)
        Ri = [[1, u_i], [0, a_i]]
        Rj = [[1, u_j], [0, a_j]]
        A = [[Ri[0][0] - a_i, Ri[0][1]], [Ri[1][0], Ri[1][1] - a_i]]
        B = [[Rj[0][0] - 1, Rj[0][1]], [Rj[1][0], Rj[1][1] - 1]]
        prod = [[sum(A[r][t] * B[t][s] for t in range(2)) for s in range(2)] for r in range(2)]
        assert prod == [[0, 0], [0, 0]]
        # Check conjugation by C = [[1, c], [0, 1]], C^{-1} = [[1, -c], [0, 1]]
        C = [[1, c], [0, 1]]
        Cinv = [[1, -c], [0, 1]]
        tmp = [[sum(C[r][t] * Ri[t][s] for t in range(2)) for s in range(2)] for r in range(2)]
        diag = [[sum(tmp[r][t] * Cinv[t][s] for t in range(2)) for s in range(2)] for r in range(2)]
        assert diag == [[1, 0], [0, a_i]]

    print("[PASS] Inertia matrix-product and coboundary splitting identities verified.")


if __name__ == "__main__":
    check_boundary_example()
    check_cwe_counterexample()
    check_inertia_matrix_identity()
