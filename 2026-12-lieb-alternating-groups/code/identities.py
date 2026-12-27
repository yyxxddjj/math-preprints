"""Exact examples of the two boundary determinants. These are consistency tests."""
from itertools import combinations, permutations

from witness import ONE, ZERO, parity, plus, scale, times

if not __debug__:
    raise SystemExit("Assertions must be enabled.")


def product(*args):
    result = ONE
    for z in args:
        result = times(result, z)
    return result


def determinant(a, b, c, d):
    return plus(times(a, d), scale(times(b, c), -1))


def test_matrix(n):
    # Strict Hermitian diagonal dominance. Entry magnitudes off the diagonal are < 5.
    matrix = [[ZERO]*n for _ in range(n)]
    for i in range(n):
        matrix[i][i] = (50+i, 0)
        for j in range(i):
            x = (5*i*i+2*j+3*i*j) % 7 - 3
            y = (i+4*j*j+i*j) % 7 - 3
            matrix[i][j] = (x, y)
            matrix[j][i] = (x, -y)
    return matrix


def direct(a):
    total = ZERO
    for word in permutations(range(len(a))):
        r, g, q, p, v, s, h, u = word[:8]
        term = product(a[r][g], a[g][q], a[q][p], a[p][v], a[v][r],
                       a[s][h], a[h][u], a[u][s])
        if len(word) == 9:
            term = times(term, a[word[-1]][word[-1]])
        total = plus(total, scale(term, parity(word)))
    return total


def contracted(a):
    labels = tuple(range(len(a)))
    reorder = parity((0, 5, 1, 6, 2, 7, 3, 4))
    result = ZERO
    for r, s, q, u in permutations(labels, 4):
        unused = [i for i in labels if i not in (r, s, q, u)]
        for g, h in combinations(unused, 2):
            start = determinant(times(a[r][g], a[g][q]), times(a[r][h], a[h][q]),
                                times(a[s][g], a[g][u]), times(a[s][h], a[h][u]))
            remaining = tuple(i for i in unused if i not in (g, h))
            sign = reorder * parity((r, s, g, h, q, u)+remaining)
            for pos, p in enumerate(remaining):
                tail = remaining[:pos]+remaining[pos+1:]
                v = tail[0]
                end = times(a[p][v], a[v][r])
                if len(tail) == 2:
                    z = tail[1]
                    end = determinant(end, times(a[p][z], a[z][r]), a[v][v], a[z][z])
                term = product(start, a[q][p], end, a[u][s])
                result = plus(result, scale(term, sign*(-1)**pos))
    return result


def run():
    for n in (8, 9):
        a = test_matrix(n)
        value = direct(a)
        assert value != ZERO and value[0] == 0
        assert contracted(a) == value
        print("Order", n, "signed listing and contraction agree:", value)


if __name__ == "__main__":
    run()
