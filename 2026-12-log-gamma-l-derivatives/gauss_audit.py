"""Pure exact integer elimination from prime-order Gauss multiplication formulas.

Constructs no Dirichlet characters and evaluates no transcendental functions.
For each modulus 2 <= q <= limit, builds the sparse integer matrix of all
prime-order Gauss multiplication relations and computes by exact rational
Gaussian elimination (clearing denominators and dividing by row gcds):
  - the ambient quotient dimension dim_Q Q_q = phi(q) + omega(q);
  - the reduced and unreduced log-Gamma ranks;
  - the L'(0) ranks on unit numerators and on all numerators;
  - the odd L'(1) ranks before and after imposing L(1, F) = 0.

Cross-checks every rank against ranks-2-1000.csv.
Use `--relations q` (e.g. `--relations 55`) to print an integer basis of the
Q-linear relation space on coprime numerators U_q.
"""
from argparse import ArgumentParser
from collections import defaultdict
import csv
from math import gcd
from pathlib import Path


def factor(n):
    factors = {}
    d = 2
    while d * d <= n:
        while n % d == 0:
            factors[d] = factors.get(d, 0) + 1
            n //= d
        d += 1
    if n > 1:
        factors[n] = 1
    return factors


def normal(row):
    row = {i: x for i, x in row.items() if x}
    if not row:
        return {}
    common = gcd(*row.values())
    if row[min(row)] < 0:
        common = -common
    return {i: x // common for i, x in row.items()}


class Span:
    def __init__(self, original=None):
        self.pivots = original.pivots.copy() if original else {}

    def add(self, row):
        row = normal(row)
        while row:
            h = min(row)
            if h not in self.pivots:
                self.pivots[h] = row
                return True
            other = self.pivots[h]
            g = gcd(row[h], other[h])
            a, b = other[h] // g, row[h] // g
            new = {i: a * x for i, x in row.items()}
            for i, x in other.items():
                new[i] = new.get(i, 0) - b * x
            row = normal(new)
        return False

    def increment(self, rows):
        full = Span(self)
        for row in rows:
            full.add(row)
        return len(full.pivots) - len(self.pivots)


def distribution(q, order=None):
    # Variable keys: 1..q-1 denote G_a, key q denotes A = log(2*pi),
    # key q+p denotes B_p = log p, and G_q = 0 identically.
    span = Span()
    for p in factor(q):
        m = q // p
        for r in range(1, m + 1):
            eq = defaultdict(int)
            for a in range(r, q, m):
                eq[a] += 2 * m
            if p * r != q:
                eq[p * r] -= 2 * m
            eq[q] -= m * (p - 1)
            eq[q + p] -= m - 2 * r
            if order is not None:
                eq = {order[i]: x for i, x in eq.items()}
            span.add(eq)
    return span


def reduced_relations(q):
    """Eliminate auxiliary variables (A, B_p) and non-unit numerators to get relations on U_q."""
    units = [a for a in range(1, q) if gcd(a, q) == 1]
    aux = [q] + [q + p for p in factor(q)] + [a for a in range(1, q) if gcd(a, q) != 1]
    variables = aux + units
    span = distribution(q, {a: i for i, a in enumerate(variables)})
    rows = [[row.get(i, 0) for i in range(len(aux), len(variables))]
            for h, row in sorted(span.pivots.items()) if h >= len(aux)]
    return units, rows


def check(q):
    f = factor(q)
    all_a = range(1, q)
    units = [a for a in all_a if gcd(a, q) == 1]
    dim = len(units)
    span = distribution(q)
    base = q + len(f) - len(span.pivots)
    assert base == dim + len(f)
    reduced = span.increment({a: 1} for a in units)
    total = span.increment({a: 1} for a in all_a)
    assert total == (dim if len(f) == 1 and q in f else base)

    def L0(a):
        eq = {q: -q}
        if a != q:
            eq[a] = 2 * q
        for p, v in f.items():
            eq[q + p] = -(q - 2 * a) * v
        return eq

    zero_units = span.increment(L0(a) for a in units)
    zero_all = span.increment(L0(a) for a in range(1, q + 1))
    assert zero_units == reduced - 1 + (len(f) == 1)
    assert zero_all == base

    def L1(a):
        return {q: q - 2 * a, a: -q, q - a: q}

    def eliminate(a):
        result = {i: (q - 2) * x for i, x in L1(a).items()}
        for i, x in L1(1).items():
            result[i] = result.get(i, 0) - (q - 2 * a) * x
        return result

    odd = span.increment(L1(a) for a in range(1, (q + 1) // 2))
    canceled = span.increment(eliminate(a) for a in range(2, (q + 1) // 2))
    if q > 2:
        assert odd == dim // 2 + sum(q // p > 2 for p in f)
        assert canceled == odd - 1
    else:
        assert (odd, canceled) == (0, 0)
    return q, base, reduced, total, zero_units, zero_all, odd, canceled


def main():
    parser = ArgumentParser(
        description="Verify log-Gamma, L'(0), and odd L'(1) ranks purely from prime-order Gauss relations."
    )
    parser.add_argument("--limit", type=int, default=180)
    parser.add_argument("--relations", type=int)
    parser.add_argument("--csv", type=Path)
    args = parser.parse_args()
    if args.relations:
        assert args.relations >= 2
        units, rows = reduced_relations(args.relations)
        print("Coprime numerators U_q:", units)
        print("Integer row basis of the Q-linear relation space (saturation over Z not claimed):")
        for r in rows:
            print(r)
        return
    source = Path(__file__).with_name("ranks-2-1000.csv")
    with source.open(encoding="utf8") as f:
        table = {int(row["q"]): row for row in csv.DictReader(f)}
    rows = []
    assert 2 <= args.limit <= max(table)
    for q in range(2, args.limit + 1):
        r = check(q)
        v = table[q]
        assert r[2] == int(v["log_gamma_rank"]), (q, r, v)
        assert r[4] == int(v["Lprime0_unit_rank"])
        assert r[5] == int(v["Lprime0_all_rank"])
        rows.append(r)
        if q in (14, 34, 55, 138):
            print(f"q={q}:", r)
    if args.csv:
        with args.csv.open("w", encoding="utf8", newline="") as f:
            writer = csv.writer(f, lineterminator="\n")
            writer.writerow((
                "q", "ambient", "reduced", "all", "L0unit", "L0all", "L1centered", "L1canceled",
            ))
            writer.writerows(rows)
    print(f"Exact Gauss elimination audit passed for all moduli 2..{args.limit}.")


if __name__ == "__main__":
    main()
