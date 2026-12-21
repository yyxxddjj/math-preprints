"""Evaluate nine products of twisted differentials on a four-nodal curve. Python 3.9+."""
from itertools import product

def local_basis(point, xs, roots, power, p):
    """Eliminate the total residue by using the last pair of poles."""
    multipliers = [pow(u, power, p) for u in roots]
    c = [(1-u) % p for u in multipliers]
    h = [(pow(point-a, -1, p)-u*pow(point-b, -1, p)) % p
         for (a,b),u in zip(xs,multipliers)]
    assert c[3] != 0
    return [(c[3]*h[i]-c[i]*h[3]) % p for i in range(3)]

def evaluation_matrix(prime, cube_root, tags):
    poles = [(0,1),(2,3),(4,5),(6,7)]
    assert prime >= 17 and cube_root != 1 and pow(cube_root,3,prime)==1
    gluing = [pow(cube_root,i,prime) for i in tags]
    rows = []
    for t in range(8,17):
        u,v = [local_basis(t,poles,gluing,q,prime) for q in (1,-1)]
        rows.append([a*b % prime for a,b in product(u,v)])
    return rows

def determinant(rows,p):
    a = [r[:] for r in rows]
    ans = 1
    for i in range(len(a)):
        piv = next((j for j in range(i,len(a)) if a[j][i] % p),None)
        if piv is None:
            return 0
        if piv != i:
            a[i],a[piv] = a[piv],a[i]
            ans = -ans
        ans = (ans*a[i][i]) % p
        for j in range(i+1,len(a)):
            u = a[j][i]*pow(a[i][i],-1,p)
            a[j] = [(b-u*c) % p for b,c in zip(a[j],a[i])]
    return ans

for p,z,expected in [(19,7,11),(31,5,8),(43,6,15)]:
    mat = evaluation_matrix(p,z,[1,1,1,2])
    if p==19:
        print(*mat,sep="\n")
    d = determinant(mat,p)
    print("mod",p,"root",z,"det",d)
    assert d == expected
    assert determinant(evaluation_matrix(p,pow(z,2,p),[1,1,1,2]),p) == (-d)%p
    assert determinant(evaluation_matrix(p,z,[1,1,1,1]),p) == 0
