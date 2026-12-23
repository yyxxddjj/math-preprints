"""Finite verification script accompanying:
  'Signed Modular Orientations from q+2 Frame Bases'
  by Kun He and Wenjie Jian.

Uses only the Python standard library; all arithmetic is exact integer arithmetic.
This script performs five independent finite checks:
  1. Rounding obstruction without half-edges: 4-leaf star with 4 negative loops
     (Proposition 1.6(i)), verifying the fractional lift, integer column lattice
     membership, and exhaustive nonexistence of a {0, 1}-solution over all 2^8 vectors.
  2. Rounding obstruction with a half-edge: 2-leaf star with 2 negative loops and
     1 central half-edge (Proposition 1.6(ii)), verifying exhaustive nonexistence
     over all 2^5 vectors.
  3. Bridge bound for tree + two-component forest unions on 2 <= n <= 5 vertices
     (Observation 4.2 / Proposition 5.1): every pair of a spanning tree and an
     (n-2)-edge spanning forest in K_n (counted with multiplicity) has at most one bridge.
  4. Exhaustive verification of minimal full-rank deficient fragments F with
     |F| = (q+2)r - 3 and |A| <= (q+2)r(A) - 4 for nonempty proper A subset F,
     allowing links e_i +/- e_j, negative loops 2 e_i, and half-edges e_i, for
     (r, q) in {(2, 5), (2, 7), (2, 9), (2, 15), (3, 5)}, verifying via bitset DP
     over Z_q^r that every compatible boundary in Z_q^r is realized.
  5. Sharpness of the additive allowance 3 for odd q in [3, 45] (q-2 parallel
     positive links miss a boundary modulo q), plus sample verification of
     Theorem 1.4 on 4-vertex signed graphs with q frame bases and a Hamiltonian path
     or 3-leaf spanning star.
"""

from fractions import Fraction
from functools import lru_cache
from itertools import combinations, product


def allocations(num_slots, total, cap):
    """Yield all non-negative integer tuples of length num_slots summing to total
    with each entry at most cap."""
    if not num_slots:
        if total == 0:
            yield ()
        return
    lo = max(0, total - (num_slots - 1) * cap)
    hi = min(total, cap)
    for x in range(lo, hi + 1):
        for rest in allocations(num_slots - 1, total - x, cap):
            yield (x,) + rest


def all_column_directions(r):
    """Return canonical signed-graph direction representatives in Z^r:
    first the r coordinate axes e_i (representing half-edges e_i and negative loops 2 e_i),
    followed by all link directions e_i +/- e_j for i < j."""
    axes = [tuple(int(j == i) for j in range(r)) for i in range(r)]
    pairs = [
        tuple(int(t == i) + sgn * int(t == j) for t in range(r))
        for i, j in combinations(range(r), 2)
        for sgn in (1, -1)
    ]
    return axes + pairs


def rank2_flats_in_r3(directions):
    """Compute all rank-2 flats (index tuples of coplanar directions) in R^3."""
    flats = set()
    for (a, b, c), (d, e, f) in combinations(directions, 2):
        nx, ny, nz = b * f - c * e, c * d - a * f, a * e - b * d
        assert (nx, ny, nz) != (0, 0, 0)
        flats.add(
            tuple(
                idx
                for idx, (u, v, w) in enumerate(directions)
                if nx * u + ny * v + nz * w == 0
            )
        )
    return sorted(flats)


def check_minimal_fragments(r, q):
    """Exhaustively enumerate all labelled minimal full-rank fragments of rank r
    for odd modulus q, splitting each axis multiplicity into half-edges e_i and
    negative loops 2 e_i, and verify that {0, 1}-subset sums cover all of Z_q^r."""
    assert r in (2, 3) and q % 2 == 1
    directions = all_column_directions(r)
    flats = rank2_flats_in_r3(directions) if r == 3 else []
    target_size = (q + 2) * r - 3
    powers = [q**i for i in range(r)]
    space_size = q**r
    full_mask = (1 << space_size) - 1

    # Bit-level translation by vector v in Z_q^r, indexed by base-q encoding.
    @lru_cache(None)
    def shifts(vec):
        masks = {}
        for old in range(space_size):
            new = sum(
                (((old // weight) % q + coord) % q) * weight
                for weight, coord in zip(powers, vec)
            )
            step = new - old
            masks[step] = masks.get(step, 0) | (1 << old)
        return list(masks.items())

    def apply_column(states, vec, multiplicity):
        for _ in range(multiplicity):
            if states == full_mask:
                break
            moved = 0
            for step, mask in shifts(vec):
                part = states & mask
                moved |= part << step if step >= 0 else part >> (-step)
            states |= moved
        return states

    total_instances = 0
    direction_patterns = 0
    mixed_loop_half = 0

    # Every rank-1 subset has size at most (q+2)*1 - 4 = q - 2.
    for counts in allocations(len(directions), target_size, q - 2):
        # Every nonempty proper subset A must satisfy |A| <= (q+2)r(A) - 4.
        if any(sum(counts[i] for i in fl) > 2 * (q + 2) - 4 for fl in flats):
            continue
        direction_patterns += 1
        base_states = 1  # {0}
        for vec, mult in zip(directions[r:], counts[r:]):
            base_states = apply_column(base_states, vec, mult)
        for loop_counts in product(*(range(x + 1) for x in counts[:r])):
            out = base_states
            for i, num_loops in enumerate(loop_counts):
                out = apply_column(out, directions[i], counts[i] - num_loops)
                out = apply_column(
                    out, tuple(2 * x for x in directions[i]), num_loops
                )
            assert out == full_mask, (r, q, counts, loop_counts, out.bit_count())
            total_instances += 1
            mixed_loop_half += int(
                any(loop_counts) and loop_counts != counts[:r]
            )

    print(
        f"Rank {r}, mod {q}: {direction_patterns} direction patterns, "
        f"{total_instances} labelled instances ({mixed_loop_half} mixing loops and half-edges); "
        f"all {space_size} boundaries realized."
    )
    return total_instances


def check_four_leaf_star_obstruction():
    """Verify Proposition 1.6(i): 4-leaf star with 4 negative loops."""
    def boundary(y, z):
        return (sum(y),) + tuple(2 * b - a for a, b in zip(y, z))

    target = (2, 0, 0, 0, 0)
    # Fractional solution scaled by 4: y_i = 1/2, z_i = 1/4.
    assert boundary([2] * 4, [1] * 4) == tuple(4 * c for c in target)
    # Integer column lattice witness: y = (2, 0, 0, 0), z = (1, 0, 0, 0).
    assert boundary([2, 0, 0, 0], [1, 0, 0, 0]) == target
    # Exhaustive check over all 2^8 = 256 binary vectors.
    assert all(
        boundary(bits[:4], bits[4:]) != target
        for bits in product((0, 1), repeat=8)
    )
    print(
        "4-leaf star + 4 negative loops (no half-edges): fractional lift and "
        "integer-lattice witness verified; none of the 256 vectors in {0,1}^8 attains h=(2,0,0,0,0)."
    )


def check_two_leaf_star_half_edge_obstruction():
    """Verify Proposition 1.6(ii): 2-leaf star with 2 negative loops and 1 central half-edge."""
    def boundary(y1, y2, z1, z2, w):
        return (y1 + y2 + w, -y1 + 2 * z1, -y2 + 2 * z2)

    target = (2, 0, 0)
    # Fractional solution scaled by 4: y1=y2=1/2, z1=z2=1/4, w=1.
    assert boundary(2, 2, 1, 1, 4) == tuple(4 * c for c in target)
    # Integer column lattice witness: y1=y2=z1=z2=0, w=2.
    assert boundary(0, 0, 0, 0, 2) == target
    # Exhaustive check over all 2^5 = 32 binary vectors.
    assert all(boundary(*bits) != target for bits in product((0, 1), repeat=5))
    print(
        "2-leaf star + 2 negative loops + 1 central half-edge: fractional lift and "
        "integer-lattice witness verified; none of the 32 vectors in {0,1}^5 attains h=(2,0,0)."
    )


def count_tree_plus_forest_pairs(n):
    """Verify that every union (with multiplicity) of a spanning tree and an
    (n-2)-edge spanning forest on n vertices has at most one bridge."""
    edges = list(combinations(range(n), 2))

    def is_forest(edge_subset):
        comp = list(range(n))
        for u, v in edge_subset:
            cu, cv = comp[u], comp[v]
            if cu == cv:
                return False
            comp = [cu if c == cv else c for c in comp]
        return True

    def cut_sizes(edge_subset):
        return [
            sum(((mask >> u) ^ (mask >> v)) & 1 for u, v in edge_subset)
            for mask in range(1, 1 << (n - 1))
        ]

    trees = [cut_sizes(t) for t in combinations(edges, n - 1) if is_forest(t)]
    two_comp_forests = [
        cut_sizes(f) for f in combinations(edges, n - 2) if is_forest(f)
    ]
    pair_count = 0
    for tree_cuts in trees:
        for forest_cuts in two_comp_forests:
            bridges = sum(a + b == 1 for a, b in zip(tree_cuts, forest_cuts))
            assert bridges <= 1
            pair_count += 1
    return pair_count


def check_allowance_sharpness():
    """Verify that for every odd q in [3, 45], q-2 parallel positive links miss
    exactly one residue modulo q (in particular, the zero boundary)."""
    for q in range(3, 46, 2):
        # s_e in {-1, +1} gives sums 2k - (q - 2) for k in {0, ..., q - 2}.
        sign_sums = {(2 * k - (q - 2)) % q for k in range(q - 1)}
        assert len(sign_sums) == q - 1
        assert 0 not in sign_sums
    print(
        "Odd moduli q in [3, 45]: q-2 parallel positive links realize only q-1 "
        "residues modulo q and miss the zero boundary."
    )


def check_low_leaf_spanner_samples():
    """Verify Theorem 1.4 on explicit 4-vertex signed graphs with q disjoint frame
    bases plus a disjoint Hamiltonian path or 3-leaf spanning star (below the
    (q+2)r - 3 edge threshold)."""
    def covers_all_boundaries(n, edges, q):
        powers = [q**i for i in range(n)]
        size = q**n
        full = (1 << size) - 1
        states = 1
        for u, v, kind in edges:
            if states == full:
                break
            vec = [0] * n
            if kind == "pos":
                vec[u], vec[v] = 1, (-1) % q
            elif kind == "neg":
                vec[u], vec[v] = 1, 1
            elif kind == "loop":
                vec[u] = 2 % q
            else:
                raise ValueError(kind)
            masks = {}
            for old in range(size):
                new = sum(
                    (((old // w) % q + x) % q) * w for w, x in zip(powers, vec)
                )
                step = new - old
                masks[step] = masks.get(step, 0) | (1 << old)
            moved = 0
            for step, mask in masks.items():
                part = states & mask
                moved |= part << step if step >= 0 else part >> (-step)
            states |= moved
        return states == full

    def is_full_rank_basis(n, basis_edges):
        assert len(basis_edges) == n
        mat = [[Fraction(0)] * n for _ in range(n)]
        for col, (u, v, kind) in enumerate(basis_edges):
            if kind == "pos":
                mat[u][col] = Fraction(1)
                mat[v][col] = Fraction(-1)
            elif kind == "neg":
                mat[u][col] = Fraction(1)
                mat[v][col] = Fraction(1)
            elif kind == "loop":
                mat[u][col] = Fraction(2)
            else:
                raise ValueError(kind)
        # Exact rational Gaussian elimination to verify nonsingularity.
        for r in range(n):
            piv = next((i for i in range(r, n) if mat[i][r] != 0), None)
            if piv is None:
                return False
            mat[r], mat[piv] = mat[piv], mat[r]
            scale = mat[r][r]
            for i in range(r + 1, n):
                factor = mat[i][r] / scale
                if factor != 0:
                    for j in range(r, n):
                        mat[i][j] -= factor * mat[r][j]
        return True

    h_path = [(0, 1, "pos"), (1, 2, "neg"), (2, 3, "pos")]
    h_3star = [(0, 1, "pos"), (0, 2, "neg"), (0, 3, "pos")]
    b1 = [(0, 1, "pos"), (1, 2, "pos"), (2, 3, "pos"), (3, 0, "neg")]
    b2 = [(0, 2, "pos"), (2, 1, "pos"), (1, 3, "pos"), (3, 0, "neg")]
    b3 = [(0, 3, "pos"), (3, 1, "neg"), (1, 2, "pos"), (2, 0, "pos")]
    b4 = [(0, 1, "neg"), (1, 3, "pos"), (3, 2, "pos"), (2, 0, "pos")]
    b5 = [(0, 2, "neg"), (2, 3, "pos"), (3, 1, "pos"), (1, 0, "pos")]
    bmix1 = [(0, 0, "loop"), (1, 1, "loop"), (2, 3, "pos"), (2, 3, "neg")]
    bmix2 = [(0, 1, "pos"), (0, 1, "neg"), (2, 2, "loop"), (3, 3, "loop")]

    for basis in (b1, b2, b3, b4, b5, bmix1, bmix2):
        assert is_full_rank_basis(4, basis)

    assert covers_all_boundaries(4, h_path + b1 + b2 + b3, 3)
    assert covers_all_boundaries(4, h_path + b1 + b2 + b3 + b4 + b5, 5)
    assert covers_all_boundaries(4, h_3star + b1 + b2 + b3 + bmix1 + bmix2, 5)
    print(
        "Theorem 1.4 samples (n=4, q in {3,5}): q frame bases + Hamiltonian path / "
        "3-leaf star realize all q^4 boundaries."
    )


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Run without -O so Python assertions are enabled.")
    check_four_leaf_star_obstruction()
    check_two_leaf_star_half_edge_obstruction()
    total_pairs = sum(count_tree_plus_forest_pairs(n) for n in range(2, 6))
    print(
        f"Tree + two-component forest pairs on 2 <= n <= 5 vertices: "
        f"{total_pairs} pairs checked, all have at most one bridge."
    )
    for r, q in [(2, 5), (2, 7), (2, 9), (2, 15), (3, 5)]:
        check_minimal_fragments(r, q)
    check_allowance_sharpness()
    check_low_leaf_spanner_samples()
