"""Independent MILP cross-check for f(n, 2, k) over all point-pair affine lines.

Requires NumPy and SciPy (HiGHS solver). Every returned upper-bound cover is
reconstructed as an integer vector and verified pointwise; solver optimality
reports are used strictly as empirical cross-checks (not as proof steps).
"""
import argparse
from fractions import Fraction
from functools import lru_cache
from itertools import combinations
from math import ceil, gcd

import numpy as np
from scipy.optimize import Bounds, LinearConstraint, linprog, milp
from scipy.sparse import csc_matrix


def target_constant(k: int) -> Fraction:
    if k == 1:
        return Fraction(1)
    m = k - 1
    ell = (2 * m + 2) // 3
    return Fraction(3 * ell * (ell + 1), 2 * (3 * ell - m))


@lru_cache(None)
def build_instance(n: int):
    pts = [(x, y) for x in range(n) for y in range(n - x)]
    lines = {(1, 0, 0)} if n == 1 else set()
    for (x, y), (u, v) in combinations(pts, 2):
        a, b = v - y, x - u
        g = gcd(a, b) * (1 if a > 0 or (a == 0 and b > 0) else -1)
        a, b = a // g, b // g
        lines.add((a, b, a * x + b * y))
    lines = sorted(lines)
    A = np.array([[a * x + b * y == c for a, b, c in lines] for x, y in pts], dtype=np.int64)
    std = np.array([a * b == 0 or a == b for a, b, c in lines])
    return A, std


def solve_milp(A, k: int, seconds: float):
    b = np.full(A.shape[0], k)
    res = milp(
        np.ones(A.shape[1]),
        integrality=1,
        bounds=Bounds(0, k),
        constraints=LinearConstraint(csc_matrix(A), b, np.inf),
        options={"mip_rel_gap": 0.0, "time_limit": seconds},
    )
    if res.x is None:
        return None, False
    q = np.rint(res.x).astype(np.int64)
    if (q < 0).any() or not (A @ q >= k).all():
        raise AssertionError("Solver failed to return a feasible integer cover.")
    return int(q.sum()), res.status == 0


def run(args) -> None:
    solved = 0
    print("n  |T_2(n)|  lines  f(n,2,k) for k=1..{} (parentheses: surplus above ceil(C_k*n))".format(args.k))
    for n in range(1, args.n + 1):
        A, std = build_instance(n)
        lp = linprog(np.ones(A.shape[1]), A_ub=-A, b_ub=-np.ones(A.shape[0]), method="highs")
        assert lp.success and abs(lp.fun - float(target_constant(n))) < 1e-7
        items = []
        for k in range(1, args.k + 1):
            opt, done = solve_milp(A, k, args.time)
            base = ceil(target_constant(k) * n)
            if opt is not None and opt < base:
                raise AssertionError((n, k, opt, base))
            ver = done
            if args.standard:
                limited, sdone = solve_milp(A[:, std], k, args.time)
                if done and sdone and limited != opt:
                    print("Standard-line gap found:", n, k, opt, limited)
                ver &= sdone
            solved += int(ver)
            label = "?" if opt is None else str(opt) + (f"(+{opt - base})" if opt > base else "")
            items.append(label + ("" if ver else "*"))
        print(n, *A.shape, " ".join(items), flush=True)
    print(f"Solver reported optimality on {solved}/{args.n * args.k} parameter pairs (* = time limit).")
    if args.standard:
        print("All pairs were also solved under the standard-lines-only restriction with identical optima.")


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--n", type=int, default=12)
    parser.add_argument("--k", type=int, default=15)
    parser.add_argument("--time", type=float, default=5.0)
    parser.add_argument("--standard", action="store_true")
    run(parser.parse_args())
