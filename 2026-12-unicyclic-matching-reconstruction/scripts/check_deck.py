"""Exact checks for the averaged matching determinant and the minimum formula.

Run with Python >= 3.10, without -O. There are no third-party dependencies.
The determinant computation and the cover recursion share no cycle weights.
A polynomial on n vertices is a tuple indexed by the power of y. The
corresponding power of x is n minus twice the index.
"""
from collections import Counter
from fractions import Fraction as Q
from functools import cache
from itertools import combinations, permutations
from math import comb, factorial


def determinant_table(n):
    """Average the Leibniz expansion, then sum by subsets of available edges."""
    pairs = list(combinations(range(n), 2))
    bit = {e: 1 << i for i, e in enumerate(pairs)}
    rows = [[0] * (n // 2 + 1) for _ in range(1 << len(pairs))]
    perms = list(permutations(range(n)))
    for sigma in perms:
        moves = [(i, j) for i, j in enumerate(sigma) if i != j]
        required = 0
        for i, j in moves:
            required |= bit[min(i, j), max(i, j)]
        inversions = sum(sigma[i] > sigma[j] for i, j in pairs)
        numerator = 0
        for order in perms:
            descents = sum(order[i] > order[j] for i, j in moves)
            numerator += (-1) ** (inversions + descents)
        if len(moves) % 2:
            assert numerator == 0
        else:
            rows[required][len(moves) // 2] += numerator
    # For every edge set E add the contributions with required edges in E.
    for b in bit.values():
        for mask, row in enumerate(rows):
            if mask & b:
                for k, a in enumerate(rows[mask ^ b]):
                    row[k] += a
    return [tuple(Q(a, factorial(n)) for a in row) for row in rows]


@cache
def tanh_coefficient(j):
    if j == 1:
        return Q(1)
    return -sum(tanh_coefficient(i) * tanh_coefficient(j - i)
                for i in range(1, j)) / (2 * j - 1)


def average_weight(j):
    return 2 * tanh_coefficient(j)


def vertices(mask):
    while mask:
        b = mask & -mask
        yield b.bit_length() - 1
        mask ^= b


class Graph:
    def __init__(self, n, edges):
        self.n = n
        self.full = (1 << n) - 1
        self.adj = [0] * n
        for i, j in edges:
            assert 0 <= i < n and 0 <= j < n and i != j
            assert not (self.adj[i] >> j) & 1
            self.adj[i] |= 1 << j
            self.adj[j] |= 1 << i
        self.degrees = [a.bit_count() for a in self.adj]
        self.leaf_neighbors = {a.bit_length() - 1 for a in self.adj
                               if a.bit_count() == 1}
        self.cycles = list(self.even_cycles())
        usage = Counter(tuple(sorted((x, y))) for c in self.cycles
                        for x, y in zip(c, c[1:] + c[:1]))
        self.disjoint = max(usage.values(), default=0) <= 1

    def unicyclic(self):
        if not self.n or sum(self.degrees) != 2 * self.n:
            return False
        seen = frontier = 1
        while frontier:
            new = 0
            for v in vertices(frontier):
                new |= self.adj[v] & ~seen
            seen |= new
            frontier = new
        return seen == self.full

    def even_cycles(self):
        # Start at the least vertex and use one of the two directions.
        def visit(path, seen):
            start = path[0]
            neighbors = self.adj[path[-1]]
            if (len(path) >= 4 and len(path) % 2 == 0
                    and neighbors & (1 << start) and path[1] < path[-1]):
                yield path
            for w in vertices(neighbors & ~seen):
                if w > start:
                    yield from visit(path + (w,), seen | (1 << w))

        for v in range(self.n):
            yield from visit((v,), 1 << v)

    def card_mask(self, deleted):
        # Renumber the surviving vertices in their original relative order.
        keep = [i for i in range(self.n) if i != deleted]
        return sum(1 << k for k, (i, j) in enumerate(combinations(keep, 2))
                   if self.adj[i] & (1 << j))

    def covers(self, weight=average_weight):
        blocks = [[(1 << i, 0, 1)] for i in range(self.n)]
        for i, neighbors in enumerate(self.adj):
            for j in vertices(neighbors):
                blocks[i].append(((1 << i) | (1 << j), 1, 1))
        for c in self.cycles:
            b = sum(1 << v for v in c)
            j = len(c) // 2
            for v in c:
                blocks[v].append((b, j, weight(j)))

        @cache
        def polynomial(mask):
            if not mask:
                return (1,)
            v = (mask & -mask).bit_length() - 1
            out = [0] * (mask.bit_count() // 2 + 1)
            for b, shift, value in blocks[v]:
                if mask & b == b:
                    for k, a in enumerate(polynomial(mask ^ b)):
                        out[k + shift] += a * value
            return tuple(out)

        full = polynomial(self.full)
        cards = [polynomial(self.full ^ (1 << v)) for v in range(self.n)]
        return full, cards


def reconstruct(deck, weight=average_weight):
    """Use only the polynomial multiset, under the promise of Theorem 1.1."""
    n = len(deck)
    assert n >= 2
    out = [Q(sum(card[k] for card in deck), n - 2 * k)
           for k in range((n + 1) // 2)]
    if n % 2 == 0:
        if n == 2 or any(out[1] - card[1] == 1 for card in deck):
            out.append(min(card[-1] for card in deck))
        else:
            assert all(out[1] - card[1] == 2 for card in deck)
            out.append(2 + weight(n // 2))
    return tuple(out)


def check_bounds(g, full, cards, strict):
    assert g.disjoint and g.n > 0 and g.n % 2 == 0
    p = full[-1]
    assert p >= 0
    assert all(card[-1] >= p for card in cards)
    tight = {v for v, card in enumerate(cards) if card[-1] == p}
    assert g.leaf_neighbors <= tight
    if strict and p > 0:
        assert tight == g.leaf_neighbors


def small_graphs():
    previous = None
    totals = Counter()
    for n in range(7):
        pairs = list(combinations(range(n), 2))
        table = determinant_table(n)
        for mask, expected in enumerate(table):
            g = Graph(n, [pairs[i] for i in vertices(mask)])
            full, cards = g.covers()
            assert full == expected, (n, mask, full, expected)
            for v, card in enumerate(cards):
                assert card == previous[g.card_mask(v)], (n, mask, v)
            totals['graphs'] += 1
            totals['cards'] += n
            if n >= 3:
                assert sorted(full[1] - card[1] for card in cards) == sorted(g.degrees)
            if g.unicyclic() or (g.disjoint and g.leaf_neighbors):
                assert reconstruct(sorted(cards)) == full
                totals['reconstructions'] += 1
            if n > 0 and n % 2 == 0 and g.disjoint:
                check_bounds(g, full, cards, strict=True)
                totals['strict weights'] += 1
                # Test both endpoints independently at each available length.
                for low4 in (False, True):
                    for low6 in (False, True):
                        def endpoint(j):
                            return (-2 if {2: low4, 3: low6}[j] else j - 2)
                        check_bounds(g, *g.covers(endpoint), strict=False)
                        totals['endpoint tests'] += 1
        previous = table
    assert totals == dict(graphs=33868, cards=202013, reconstructions=14358,
                          **{'strict weights': 15699, 'endpoint tests': 62796})
    for name, value in sorted(totals.items()):
        print(f'{name:>16}  {value}')


def cycle(n, start=0):
    return [(start + i, start + (i + 1) % n) for i in range(n)]


def examples():
    # The four graphs with two cycles joined by a bridge.
    for a, b in [(4, 4), (4, 6), (6, 8), (8, 10)]:
        n = a + b + 2
        edges = cycle(a) + cycle(b, a) + [(0, a), (1, n - 2), (n - 2, n - 1)]
        g = Graph(n, edges)
        full, cards = g.covers()
        assert full[-1] == (2 + average_weight(a // 2)) * (2 + average_weight(b // 2))
        assert reconstruct(sorted(cards)) == full
        check_bounds(g, full, cards, strict=True)
        print(f'cycles {a}, {b}: P = {full[-1]}')

    for j in range(2, 9):
        n = 2 * j
        c = cycle(n)
        pure = Graph(n, c)
        tail = Graph(n + 2, c + [(0, n), (n, n + 1)])
        star = Graph(n + 4, c + [(0, n)] + [(n, n + i) for i in (1, 2, 3)])
        full, cards = pure.covers()
        assert all(card[-1] == j for card in cards)
        assert reconstruct(sorted(cards)) == full
        assert 1 < full[-1] < j
        for q in (-1, 0, Q(1, 2), j, j + 1):
            def weight(k):
                assert k == j
                return q - 2
            f, d = tail.covers(weight)
            assert f[-1] == q and d[0][-1] == j
            h, e = star.covers(weight)
            assert h[-1] == 0 and e[n + 1][-1] == 2 * q
            if 0 <= q <= j:
                for graph, total, cards in ((tail, f, d), (star, h, e)):
                    check_bounds(graph, total, cards, strict=0 < q < j)
                    assert reconstruct(sorted(cards), weight) == total
            elif q < 0:
                assert min(card[-1] for card in e) < h[-1]
            else:
                assert min(card[-1] for card in d) < f[-1]

    # Compare a genuine deck collision with failures of the minimum rule.
    a, da = Graph(6, cycle(6)).covers()
    b, db = Graph(6, cycle(3) + cycle(3, 3)).covers()
    assert sorted(da) == sorted(db) == [(1, 4, 3)] * 6
    assert (a[-1], b[-1]) == (Q(34, 15), 0)
    for r in range(2, 9):
        # 0 and 1 are the common ends. Vertex 3 is a leaf.
        edges = [(0, 2), (2, 3)]
        for i in range(r):
            u = 4 + 2 * i
            edges.extend([(0, u), (u, u + 1), (u + 1, 1)])
        g = Graph(2 * r + 4, edges)
        full, cards = g.covers()
        assert len(g.cycles) == comb(r, 2)
        assert full[-1] == r + Q(4, 15) * comb(r, 2)
        assert cards[0][-1] == r + 1 and cards[2][-1] == full[-1]
        if r >= 4:
            assert not g.disjoint and cards[0][-1] < full[-1]
        print(f'r = {r}: P = {full[-1]}, L = {cards[0][-1]}')


if __name__ == '__main__':
    if not __debug__:
        raise RuntimeError('Run without -O so that the assertions are active.')
    examples()
    small_graphs()
    print('All exact checks passed.')
