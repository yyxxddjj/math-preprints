"""Verify the Dwork trace decomposition on all smooth nonzero parameters
over a short list of prime fields.  Run with Python 3.10 or later.

The toric boundary count is Lemma 2.1 of S. Pineda Montoya,
"Simultaneous arithmetic monodromy and Tate classes for rational mirror
quintics", Hexagon 2612.02079v1.  The equality being checked is the
trace identity from Theorem A of his paper 2612.03725v1.  These finite
computations do not establish a limit law.
"""

from itertools import product


def dwork_counts(p):
    """Count solutions in P^4 using the first nonzero coordinate as 1."""
    fifth = [pow(x, 5, p) for x in range(p)]
    inv = [0] + [pow(5 * t, -1, p) for t in range(1, p)]
    zero = 0
    for j in range(4):
        zero += sum(
            (1 + sum(fifth[x] for x in tail)) % p == 0
            for tail in product(range(p), repeat=j)
        )
    counts = [0] * p
    for a, b, c, d in product(range(p), repeat=4):
        lhs = 1 + fifth[a] + fifth[b] + fifth[c] + fifth[d]
        term = (a * b * c * d) % p
        if term == 0:
            if lhs % p == 0:
                zero += 1
        else:
            counts[(lhs * inv[term]) % p] += 1
    return [count + zero for count in counts]


def mirror_counts(p):
    """Choose four coordinates in the multiplicative group, then recover the fifth."""
    inv = [0] + [pow(i, -1, p) for i in range(1, p)]
    f = pow(5, -1, p)
    counts = [105 * p**2 + 95 * p + 5] * p
    for a, b, c, d in product(range(1, p), repeat=4):
        e = inv[a * b * c * d % p]
        counts[(a + b + c + d + e) * f % p] += 1
    return counts


def curve_traces(p, t):
    """Count affine fifth roots. The smooth model has one point over infinity."""
    fibers = [0] * p
    for y in range(p):
        fibers[pow(y, 5, p)] += 1
    iv = pow(t, -5, p)
    ans = []
    for j in [3, 4]:
        affine = 0
        for x in range(p):
            f = (x * x * pow(1 - x, j, p) * pow(1 - x * iv, 5 - j, p)) % p
            affine += fibers[f]
        ans.append(p - affine)
    return tuple(ans)


def main():
    total = 0
    for p in (7, 11, 13, 17, 19, 23, 29, 31, 37, 41):
        d = dwork_counts(p)
        w = mirror_counts(p)
        tested = 0
        for t in range(1, p):
            if pow(t, 5, p) == 1:
                continue
            a3, a4 = curve_traces(p, t)
            td = 1 + p + p * p + p**3 - d[t]
            tw = 1 + 101 * p + 101 * p * p + p**3 - w[t]
            if td != tw + p * (10 * a3 + 15 * a4):
                raise ValueError((p, t, td, tw, a3, a4))
            if p % 5 != 1 and (a3 or a4):
                raise ValueError((p, t, a3, a4))
            if abs(tw) ** 2 > 16 * p**3 or max(a3**2, a4**2) > 64 * p:
                raise ValueError((p, t, "Weil bound"))
            tested += 1
        total += tested
        print(f"p={p:2}, {tested:2} parameters. At t=-1, #D={d[-1]}, #W={w[-1]}.")
    print(f"All {total} pairs passed.")


if __name__ == "__main__":
    main()
