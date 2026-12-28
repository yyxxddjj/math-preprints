"""Independent finite checks for Sections 7 and 11. Python 3.9+, standard library."""
from collections import Counter
from math import comb, factorial, prod


def require(condition, witness):
    if not condition:
        raise AssertionError(witness)


def check_restriction(n):
    """Compare marks of the two virtual sets for every subgroup of D_(2^(n+1))."""
    size = 1 << n
    # (i,e) represents r^i s^e.
    def subgroup(d, a=None):
        rotations = {(x, 0) for x in range(0, size, d)}
        if a is None:
            return frozenset(rotations)
        return frozenset(rotations | {((x+a) % size, 1) for x in range(0, size, d)})

    def conjugate(x, g):
        i, e = x
        j, b = g
        return (((-i if b else i) + 2*e*j) % size, e)

    def terms(d, a):
        z = size // 2
        return [(subgroup(size, a), 1), (subgroup(size, a+d), 1),
                (subgroup(size), -1), (subgroup(z, a), -1),
                (subgroup(z, a+d), -1), (subgroup(z), 1)]

    def mark(group, relation, test):
        # Each fixed coset of a point stabilizer J has exactly |J| representatives.
        result = 0
        for stabilizer, sign in relation:
            if len(test) > len(stabilizer):
                continue
            count = sum(all(conjugate(x, g) in stabilizer for x in test) for g in group)
            require(count % len(stabilizer) == 0, (n, 'mark'))
            result += sign * (count // len(stabilizer))
        return result

    group = subgroup(1, 0)
    relation = terms(1, 0)
    groups = {}
    for power in range(n+1):
        d = 1 << power
        groups[subgroup(d)] = []
        for a in range(d):
            groups[subgroup(d, a)] = terms(d, a) if d < size else []
    marks = {k: mark(group, relation, k) for k in groups}
    # Triangularity of the table of marks makes this a test in the Burnside ring.
    for h, expected in groups.items():
        for k in groups:
            if k <= h:
                require(marks[k] == mark(h, expected, k), (n, h, k))
    for r in (1, -1):
        for s in (1, -1):
            val = sum(-c * (len(h).bit_length()-1) for h, c in relation
                      if all(r**i * s**e == 1 for i, e in h))
            require(val % 2 == (r == 1 or n == 1), (n, r, s, val))
    return len(groups), sum(bool(r) for r in groups.values())


def dimensions(n):
    """Young branching by adding one box. The value is the number of tableaux."""
    layer = {(): 1}
    for _ in range(n):
        new = Counter()
        for shape, count in layer.items():
            for i, a in enumerate(shape+(0,)):
                if i == 0 or shape[i-1] > a:
                    new[shape[:i]+(a+1,)+shape[i+1:]] += count
        layer = new
    return layer


def hook_dimension(rows):
    hooks = (a-j + sum(b > j for b in rows[i+1:])
             for i, a in enumerate(rows) for j in range(a))
    d, remainder = divmod(factorial(sum(rows)), prod(hooks))
    require(not remainder, rows)
    return d


def check_ranks():
    small = {}
    for n in range(7, 21):
        dims = dimensions(n)
        require(sum(d*d for d in dims.values()) == factorial(n), n)
        require(all(hook_dimension(s) == d for s, d in dims.items()), n)
        small[n] = sum(d for d in dims.values() if d % 2)
        if n == 14:
            totals = [sum(d for s, d in dims.items() if len(s) == j and d % 2)
                      for j in range(1, 15)]
            require(totals == [1, 3431, 44564, 141218, 280722, 244308, 96252,
                               31108, 15028, 4796, 273, 77, 13, 1], totals)
            require(small[n] == 861792, small[n])
    require(small[7] == 144, small[7])
    sums = []
    for n in range(8, 257):
        m = 1 << (n.bit_length()-1)
        r = n-m
        if not r:
            u = n//2
            d = comb(n, u)*(u-1)**2//(2*u-1)
            require(d == hook_dimension((u, 2)+(1,)*(u-2)), n)
            require(d % 4 == 2 and d >= 2**(n-2), n)
            if n in small:
                require(small[n] == 2**(n-1), n)
            continue
        total = 1
        for a in range(m):
            if a == r:
                continue
            d, rem = divmod(comb(n, r)*comb(m-1, a)*abs(r-a), n-a)
            require(not rem and d % 2, (n, a))
            if n <= 64:
                shape = (max(a, r), min(a, r)+1)+(1,)*(m-a-1)
                require(d == hook_dimension(shape), (n, shape))
            total += d
        require(total >= 2**n, n)
        if n in small:
            require(total <= small[n], n)
        if m == 8:
            sums.append(total)
    require(sums == [644, 1752, 3500, 8052, 26600, 87516, 242816], sums)
    print('Symmetric groups: all partitions for n = 7..20, bounds through n = 256.')
    print('n = 14: selected sum / 2 =', sums[5]//2, 'and odd sum / 2 =', small[14]//2)


if __name__ == '__main__':
    counts = [check_restriction(n) for n in range(1, 8)]
    totals = tuple(map(sum, zip(*counts)))
    require(totals == (536, 247), totals)
    print('Dihedral groups: %d subgroups (%d noncyclic), n = 1..7.' % totals)
    check_ranks()
