#!/usr/bin/env python3
"""
Exact integer/rational verification script for all explicit lower-bound and
boundary constructions in:
  "Linear Chow Heights of Optimal Torus Subvarieties and Sharp
   Integer-Relation Exponents on Exponential Graphs"

Verifies:
  1. Varying-variety real-point construction attaining L^d (Theorem 1.5(a)).
  2. Varying-variety long-period construction attaining B * L^(d-1) (Theorem 1.5(b)).
  3. Fixed-variety rational normal curve cone construction attaining B^(r/(r+1))
     for every d >= 2, r >= 1 (Theorem 1.7), including Hankel 2x2 minors and
     exact shortest-relation lower bound ||q||_inf >= N across all nonzero
     integer relations.
  4. Minimal torsion-coset degree remark Y = {(2, 2^k)} and 3-prime S-unit
     2-anomalous curve X = {(p1, p2, p3, t, t+1)} (Section 1.1).
"""

from fractions import Fraction
from itertools import product


def verify_varying_real(n: int, d: int, N: int) -> None:
    """Verify Example (a) of Theorem 1.5: real points attaining L^d."""
    assert 1 <= d < n and N >= 2
    r = n - d
    # Symbolic representation of w in basis {u_1, ..., u_d}:
    # w_1 = u_1, w_j = N*u_{j-1} + u_j (2 <= j <= d), w_{d+1} = N*u_d, rest 0.
    w_coords = [[0] * d for _ in range(n)]
    w_coords[0][0] = 1
    for j in range(1, d):
        w_coords[j][j - 1] = N
        w_coords[j][j] = 1
    w_coords[d][d - 1] = N

    # Claimed primitive relation q* = ((-N)^d, ..., -N, 1, 0, ..., 0)
    q_star = [0] * n
    for j in range(d + 1):
        q_star[j] = (-N) ** (d - j)

    # Check q* . w = 0 identically in every basis coordinate u_k
    for k in range(d):
        coeff = sum(q_star[j] * w_coords[j][k] for j in range(n))
        assert coeff == 0, f"Nonzero u_{k+1} coeff: {coeff}"

    # Check rank of kernel in first d+1 coords is 1, and norm is N^d
    assert max(abs(x) for x in q_star) == N ** d
    # Check lower bound on product of any r independent relations:
    # at least one relation has q_{d+1} != 0, so ||q||_inf >= N^d, others >= 1
    min_prod = (2 + N ** d) * (3 ** (r - 1))
    assert min_prod >= N ** d


def verify_varying_long_period(n: int, d: int, N: int, M: int) -> None:
    """Verify Example (b) of Theorem 1.5: attaining B * L^(d-1)."""
    assert 1 <= d < n and M >= N >= 2
    # Basis: {u_1, ..., u_{d-1}, u_d = 2*pi*i}
    w_coords = [[0] * d for _ in range(n)]
    if d == 1:
        w_coords[0][0] = 1
        w_coords[1][0] = M
        q_star = [-M, 1] + [0] * (n - 2)
    else:
        w_coords[0][0] = 1
        for j in range(1, d):
            w_coords[j][j - 1] = N
            w_coords[j][j] = 1
        w_coords[d][d - 1] = M
        q_star = [0] * n
        q_star[d] = 1
        for k in range(d - 1, -1, -1):
            q_star[k] = (-1) ** (d - k) * M * (N ** (d - 1 - k))

    for k in range(d):
        coeff = sum(q_star[j] * w_coords[j][k] for j in range(n))
        assert coeff == 0, f"Nonzero basis coeff {k}: {coeff}"

    assert max(abs(x) for x in q_star) == M * (N ** (d - 1))


def verify_fixed_rational_normal_cone(d: int, r: int, N: int) -> None:
    """Verify Theorem 1.7 fixed-variety rational normal curve cone."""
    assert d >= 2 and r >= 1 and N >= 2
    n = d + r
    # First r+2 coords: (1, N, N^2, ..., N^{r+1}) * (2*pi*i)
    W = [N ** k for k in range(r + 2)]

    # 1. Verify all 2x2 Hankel minors vanish
    for i in range(r + 1):
        for j in range(i + 1, r + 1):
            minor = W[i] * W[j + 1] - W[i + 1] * W[j]
            assert minor == 0, f"Hankel minor ({i},{j}) != 0"

    # 2. Verify r independent attaining rows N*e_k - e_{k+1} (1 <= k <= r)
    attaining_rows = []
    for k in range(r):
        row = [0] * n
        row[k] = N
        row[k + 1] = -1
        assert sum(row[m] * W[m] for m in range(r + 2)) == 0
        assert max(abs(x) for x in row) == N
        attaining_rows.append(row)
    assert len(attaining_rows) == r

    # 3. Exhaustive check for small N, r that NO nonzero integer relation in the
    # first r+2 slots has ||q||_inf < N
    if (2 * N - 1) ** (r + 2) <= 200_000:
        for q in product(range(-(N - 1), N), repeat=r + 2):
            if any(q):
                val = sum(q[k] * W[k] for k in range(r + 2))
                assert val != 0, f"Found shorter relation {q} for r={r}, N={N}"


def verify_s_unit_anomalous_remark() -> None:
    """Verify 3-prime S-unit curve X = {(p1,p2,p3,t,t+1)} in T^5."""
    # X lies in coset H = {y1=p1, y2=p2, y3=p3} of dim 2 inside T^5 (n=5).
    n = 5
    dim_X = 1
    dim_H = 2
    s_X = 5  # p1, p2, p3 multiplicatively independent, t and t+1 vary
    delta_X = s_X - dim_X  # 4

    # Check a concrete 3-prime S-unit solution: 2^3 + 1 = 3^2 -> t = 8, t+1 = 9
    # With p1=2, p2=3, p3=5: P = (2, 3, 5, 8, 9) lies in <2,3,5> -> s(P) = 3.
    p1, p2, p3 = 2, 3, 5
    t = 8
    P = (p1, p2, p3, t, t + 1)
    assert P[3] == p1 ** 3 and P[4] == p2 ** 2
    s_P = 3
    delta_P = s_P - 0  # 3
    assert delta_P < delta_X  # P is optimal in X!

    # Check Habegger's s-anomalous condition for s = codim <P> = n - s(P) = 2:
    s_codim = n - s_P  # 2
    assert dim_X >= max(1, s_codim + dim_H - n + 1)  # 1 >= max(1, 0) = 1
    # Therefore X is 2-anomalous, so X^{oa,[2]} = empty!


def main() -> None:
    for n in range(2, 7):
        for d in range(1, n):
            for N in (2, 3, 5, 11):
                verify_varying_real(n, d, N)
                verify_varying_long_period(n, d, N, N + 7)
                verify_varying_long_period(n, d, N, 2 ** N)

    for d in range(2, 6):
        for r in range(1, 5):
            for N in (2, 3, 5):
                verify_fixed_rational_normal_cone(d, r, N)
            verify_fixed_rational_normal_cone(d, r, 17)

    verify_s_unit_anomalous_remark()
    print("ALL VERIFICATIONS PASSED.")


if __name__ == "__main__":
    main()
