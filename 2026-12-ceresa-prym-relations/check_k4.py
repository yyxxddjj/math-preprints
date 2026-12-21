"""Exact arithmetic for the K4 calculation and the quartic at t=35. Python 3.9+."""
from fractions import Fraction
from itertools import combinations, product
from math import lcm

def alternating_product(left, right):
    return [left[i]*right[j] - left[j]*right[i] for i,j in pairs]

def standard(i):
    return [int(i == j) for j in range(3)]

pairs = list(combinations(range(3),2))
# The non-tree edges are 12,13,23. Compute coedges from the star at vertex 0.
paths = [(1,1,0),(-1,0,1),(0,-1,-1)]
form = [[int(i==j)+sum(p[i]*p[j] for p in paths) for j in range(3)]
        for i in range(3)]
assert form == [[3,1,-1],[1,3,1],[-1,1,3]]
rhs = []
for z,(i,j) in enumerate(pairs):
    rhs += alternating_product(standard(z),[a+b for a,b in zip(paths[i],paths[j])])
assert rhs == [1,1,0,-1,0,-1,0,1,1]
columns = []
for (i,j), k in product(pairs, range(3)):
    col = [0]*9
    for u,v,sign in ((i,j,1),(j,i,-1)):
        col[3*u:3*u+3] = [sign*w for w in alternating_product(form[v],standard(k))]
    columns.append(col)
mat = [list(map(Fraction,list(r)+[c])) for r,c in zip(zip(*columns),rhs)]
determinant = Fraction(1)
for i in range(9):
    j = next(j for j in range(i,9) if mat[j][i])
    if i != j:
        mat[i],mat[j] = mat[j],mat[i]
        determinant *= -1
    pivot = mat[i][i]
    determinant *= pivot
    mat[i] = [v/pivot for v in mat[i]]
    for j in range(9):
        if j != i:
            mat[j] = [x-mat[j][i]*y for x,y in zip(mat[j],mat[i])]
v = [r[-1] for r in mat]
assert abs(determinant)==4**4*32
assert [16*x for x in v]==[-3,3,1,-3,-1,-3,1,3,-3]
order = lcm(*(x.denominator for x in v))
assert order == 16
assert lcm(*((2*x).denominator for x in v)) == 8
# Local tests at 5 and 31, and the Legendre invariant.
t = 35
assert t % 5 == 0 and t % 25 != 0 and 4-t == -31
a = 1-t
assert a % 31 not in (0,1)
j_invariant = Fraction(256*(1-a+a*a)**3, a*a*(1-a)**2)
assert j_invariant.denominator % 5 == 0
print("K4 determinant", determinant)
print("orders for one and two copies", order, order//2)
print("t, twist, Legendre parameter, j", t, 4-t, a, j_invariant)
