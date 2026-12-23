"""Exact DP and endpoint-table verification for non-equidistant half-grids.

Checks maximum dual mass over all strictly co-monotone and anti-monotone index
sequences (strictly generalizing skew lines) for n = 2..180, and verifies all
entries of Table 3 across n = 2..800.
"""
from verify_triangular_grid import target_constant, weights


def check_monotone_dp(n: int) -> bool:
    m = n - 1
    w, W = weights(n)
    j, c = divmod(m, 3)
    L = 2 * j + c
    M = 3 * j + 2 * c
    delta = c * (L + 1) // 2
    assert W == (j + 1) * M

    ans = []
    total = 0
    for inc in (True, False):
        prev = [0] * (n + 1)
        for x in range(n):
            cur = [0] * (n + 1)
            col = 0
            for i in range(n):
                y = i if inc else n - 1 - i
                z = m - x - y
                v = w[x] + w[y] + w[z] if z >= 0 else 0
                if inc and z >= 0:
                    total += v
                    col += v
                    if max(x, y, z) <= L:
                        assert v == max(abs(3 * t - m) for t in (x, y, z)) - delta * (
                            int(x == L) + int(y == L) + int(z == L)
                        )
                    else:
                        assert v == 0
                cur[i + 1] = max(cur[i], prev[i + 1], prev[i] + v)
            assert col <= W
            prev = cur
        ans.append(prev[-1])
    assert total == target_constant(n) * W and max(ans) <= W
    return ans[-1] == W


def check_endpoint_table(n: int) -> int:
    m = n - 1
    j, c = divmod(m, 3)
    L = 2 * j + c
    W = (j + 1) * (3 * j + 2 * c)
    delta = c * (L + 1) // 2

    def psi(t: int) -> int:
        r = max((t + 2) // 3, 0)
        return t * r - 3 * r * (r - 1) // 2

    count = 0
    for s in range(j + 1, L + 1):
        for e in range(3):
            alpha = m + c * (e == 2)
            beta = m + c * (e > 0)
            P = 2 * m - 3 * s + max(0, 2 * c - 3 * (2 - e))
            val = (s + 1) * P + psi(alpha - P) + psi(beta - P) - e * delta
            assert val - W == (s - j - j - c if e == 1 and c else 0)
            count += 1
    return count


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Run without -O so Python assertions are enabled.")
    tight_count = sum(check_monotone_dp(n) for n in range(2, 181))
    print(f"Co-monotone & anti-monotone DP (n=2..180): all passed (anti-monotone tight at {tight_count}/179 orders).")
    table_count = sum(check_endpoint_table(n) for n in range(2, 801))
    print(f"Endpoint correction table (n=2..800): all {table_count} combinations passed.")
