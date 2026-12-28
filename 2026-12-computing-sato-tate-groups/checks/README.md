# Finite check for the CM example

Run `python3 cm_example.py` with Python 3.10 or later. The script uses only the standard library.

On the curve $y^2=x^3-x$ the automorphism $J:(x,y)\mapsto(-x,iy)$ makes the $2$-adic Tate module free of rank one over $\mathbb Z_2[i]$. For each split prime in the table, Frobenius acts through a Gaussian integer $a+bi$ with $2a=a_p$ and $a^2+b^2=p$. Here $a_p$ is computed by counting points, including the point at infinity.

| $p$ | $\#E(\mathbb F_p)$ | $a_p$ | Power $r$ | Coordinates of $(\mathrm{Frob}_p^r-1)/4$ modulo $2$ in the basis $(1,i)$ |
|---:|---:|---:|---:|---|
| 17 | 16 | 2 | 1 | $(0,1)$ |
| 41 | 32 | 10 | 1 | $(1,1)$ |
| 5 | 8 | $-2$ | 2 | $(1,1)$ |

Both possible signs of $b$ give the indicated directions. The first two directions span the two-dimensional space, and the last provides a separate check using a square. This is the finite calculation in the dimension test. The upper bound and the determination of components use the proof in the [paper](../main.tex). The general algorithm does not require these primes and is not implemented by this example.

The same script compares the Laurent constant terms of the trace powers through degree 20 with their binomial formula. For the family over $\mathbb Q(t)$ it checks the rank of the four cocharacter vectors and the number of component labels generated with and without each of the three factors. The Galois identifications are proved in [Section 8](../sections/applications.tex).
