"""Exact-arithmetic verification for k in {5, 6, 7} and equality windows k = 3j + 1.

Reads the 16 base profiles directly from ../sections/04-exact-567.tex (Table 2)
to guarantee zero transcription drift between the LaTeX manuscript and the checks.
"""
import re
from fractions import Fraction as F
from itertools import combinations, product
from math import ceil
from pathlib import Path
from random import Random


def claimed_exact(k: int, n: int) -> int:
    if n == 1:
        return k
    if k == 5:
        return ceil(F(18 * n, 5)) + (n % 5 == 3)
    if k == 6:
        return ceil(F(30 * n, 7)) + (n % 7 == 3)
    assert k == 7
    return 5 * n + (n in (2, 3, 4, 5, 10, 11))


def add_profiles(V, W):
    return [[x + y for x, y in zip(a, b)] for a, b in zip(V, W)]


def window_ladder(j: int, n: int):
    t, r = divmod(n, 3 * j)
    if r > 3 * t:
        return None
    e = [min(t, max(0, r - i * t)) for i in range(3)]
    return [[max(0, (2 * j - s) * t + b) for s in range(3 * j + 1)] for b in e]


def load_base_profiles_from_tex():
    tex_path = Path(__file__).resolve().parent.parent / "sections" / "04-exact-567.tex"
    data = {}
    row_re = re.compile(
        r"^\s*\$([567])\$\s*&\s*\$(\d+)\$\s*&\s*\$\(([\d,]+)\)\$\s*&\s*\$\(([\d,]+)\)\$\s*&\s*\$\(([\d,]+)\)\$"
    )
    for line in tex_path.read_text(encoding="utf-8").splitlines():
        m = row_re.match(line)
        if not m:
            continue
        k = int(m.group(1))
        n = int(m.group(2))
        vecs = []
        for idx in (3, 4, 5):
            vals = [int(x) for x in m.group(idx).split(",")]
            vecs.append(vals + [0] * (k - len(vals)))
        assert (k, n) not in data
        data[(k, n)] = vecs
    assert len(data) == 16, f"Expected 16 base profiles, got {len(data)}"
    return data


def verify_profile(k: int, n: int, V, expected_total: int) -> None:
    assert sum(map(sum, V)) == expected_total
    assert all(
        len(row) == k and n >= row[0] and row == sorted(row, reverse=True) and row[-1] >= 0
        for row in V
    )
    for i in range(k):
        for r in range(k - i):
            assert V[0][i] + V[1][r] + V[2][k - 1 - i - r] >= n, (n, k, i, r, V)


def check_constructions() -> None:
    data = load_base_profiles_from_tex()
    count = 0
    for k in range(5, 8):
        for n in range(2, 501):
            if (k, n) in data:
                V = data[(k, n)]
            elif k != 7:
                p = 5 if k == 5 else 7
                V = add_profiles(data[(k, n - p)], data[(k, p)])
            elif n in (10, 11):
                V = add_profiles(window_ladder(2, 6), data[(k, n - 6)])
            else:
                V = window_ladder(2, n)
            data[(k, n)] = V
            verify_profile(k, n, V, claimed_exact(k, n))
            count += 1
    print(f"Base table & recursive profiles (k=5,6,7; n=2..500): all {count} constructions passed.")

    count = 0
    for j in range(2, 25):
        for t in range(1, j + 2):
            for e in (0, 1, t, 2 * t, 3 * t):
                n = 3 * j * t + e
                verify_profile(3 * j + 1, n, window_ladder(j, n), (2 * j + 1) * n)
                count += 1
    print(f"Equality-window ladder profiles (j=2..24): all {count} sampled constructions passed.")


def raw_deficit(k, n, V, i, r):
    return sum(n - V[i][r] - V[(i + 1) % 3][s] - V[(i + 2) % 3][k - 1 - r - s] for s in range(k - r))


def check_identities() -> None:
    rng = Random(7723)
    for k in (5, 6, 7):
        for _ in range(4000):
            n = rng.randrange(1, 100)
            B = rng.randrange(3 * n + 1)
            V = [[rng.randrange(n + 1) for _ in range(k)] for _ in range(3)]
            if k == 7:
                for a in V:
                    a[5:] = [0, 0]
            N = B + sum(map(sum, V))
            X, Y, Z = [[raw_deficit(k, n, V, i, r) for i in range(3)] for r in range(2, 5)]
            if k == 5:
                p = 2 * B - sum(Y)
                assert 10 * N - 36 * n == 5 * p - 2 * (sum(X) - sum(Y)) + sum(4 * a[3] + 10 * a[4] for a in V)
            elif k == 6:
                p = 2 * B - sum(Z)
                q = 2 * B - sum(Y)
                assert 14 * N - 60 * n == 4 * q + 3 * p - sum(X) + sum(Z) + sum(10 * a[4] + 14 * a[5] for a in V)
            else:
                assert 6 * N - 30 * n == 6 * B - sum(Y) - 2 * sum(Z)
                for i in range(3):
                    assert Y[i] - Z[i] == n - sum(a[3] for a in V) - 3 * (V[i][3] - V[i][4])
    print("Deficit linear identities (k=5,6,7): 12000 random integer substitutions passed.")


def check_residue_exclusions() -> None:
    for p in range(3):
        for v in product(range(-4, p + 1), repeat=3):
            if any(x + y > p + 1 for x, y in combinations(v, 2)):
                continue
            assert 5 * p - 2 * sum(v) != 2 or len({x % 2 for x in v}) != 1
    for g in product(range(3), repeat=3):
        if sum(g) != 2:
            continue
        for t in product(range(4), repeat=3):
            if any(t[i] > g[j] + 1 for i in range(3) for j in range(3) if i != j):
                continue
            assert any((x - y) % 2 for x, y in zip(g, t)) or len({(x - 3 * y) % 8 for x, y in zip(g, t)}) > 1
    survivors = []
    for n, p, t in product([10, 11], [0, 1], [0, 1]):
        for B in range(2 * p, 5 * n + 1):
            s = (11 * n - B + 6) // 7 + (8 * n - B + 5) // 6 + (5 * n - B + 4) // 5
            if s <= 3 * n - B + 9 * t + 2 * p:
                survivors.append((n, p, t, B))
    assert survivors == [(10, 1, 1, 2)]
    assert not any(sum(e) == 3 and all((21 + 5 * x) % 6 == 0 for x in e) for e in product(range(4), repeat=3))
    print("Finite residue exclusions (k=5,6,7): all parity/mod-8/mod-6 checks passed.")


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Run without -O so Python assertions are enabled.")
    check_constructions()
    check_identities()
    check_residue_exclusions()
