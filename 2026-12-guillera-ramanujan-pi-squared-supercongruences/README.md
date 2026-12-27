# A Geometric Proof of Guillera's $(3n)!(4n)!$ Formula for $1/\pi^2$ and Quintic-Precision $p$-Adic Supercongruences

**Kun He** · Renmin University of China · [hekun2023@ruc.edu.cn](mailto:hekun2023@ruc.edu.cn)

**Wenjie Jian** · Beijing Institute of Technology · [1120233310@bit.edu.cn](mailto:1120233310@bit.edu.cn)

[Read the manuscript (PDF, 64 pages)](2026-12-guillera-ramanujan-pi-squared-supercongruences-en.pdf) · [Source ZIP](2026-12-guillera-ramanujan-pi-squared-supercongruences-en-source.zip) · [LaTeX source](main.tex) · [References](refs.bib) · [Verification scripts](code/)

## Main results

This paper resolves unconditionally the $(3n)!(4n)!$ Ramanujan-type $1/\pi^2$ identity discovered experimentally by Jes{\'u}s Guillera in 2003 (*Experiment. Math.* 12(4):507–510, eq. (2-3); entry #5 in Cohen–Guillera, `arXiv:2101.12592`; entry $\widetilde{11}$ in Almkvist–Guillera, `arXiv:1009.5202`), together with its five-column vanishing-sphere period relation, its $p$-adic supercongruence tower, and an explicit rational three-term differential form realization:

1. **Guillera's $1/\pi^2$ formula and five-column period identity** ([Theorem 1.1](sections/01-intro.tex), [Sections 3–5](sections/05-integral-periods.tex)):
   $$\sum_{n=0}^{\infty} \frac{(3n)!\,(4n)!\,(252n^2+63n+5)}{(-24^4)^n\,(n!)^7} = \frac{48}{\pi^2},$$
   derived as the fourth finite difference of the five-column vanishing-sphere period equation $(H(D)p)(u_*) = -864(2\pi\mathrm{i})^2 G h$ at $u_* = -1/48$, where $h = (215,-482,552,-302,65)^{\mathsf t}/216$ ($h^{\mathsf t} G h = 1$) and $G = (c_{|i-j|})_{0 \le i,j \le 4}$ with $(c_0,\dots,c_4) = (2,7,28,83,202)$. The proof constructs an explicit $\mathbb{Q}$-rational algebraic surface $Z \subset V_{u_*}$ (establishing the rational Hodge conjecture in all codimensions for every smooth projective compactification of $V_{u_*}$, [Corollary 1.2](sections/01-intro.tex)), establishes an *a priori* common denominator bound $D_{AB} < 10^{72}$ via Beilinson's integral derived de Rham comparison (*J. Amer. Math. Soc.* 25 (2012), 715–738) and an equivariant $\mathbb{Z}$-model with boundary-tangent integral vector fields without inverting $2$ or $3$, and locks $A = 5, B = 63$ against a certified outward-rounded integer interval residual $< 10^{-197}$ (leaving over 125 orders of magnitude of margin).
2. **Exact $p$-adic endpoint formula and quintic-precision Dwork-type supercongruences** ([Theorem 1.3](sections/01-intro.tex), [Sections 6–7](sections/07-supercongruences.tex)): Setting $b_n := (3n)!(4n)!/(n!)^7$ and $S(N) := \sum_{n=0}^{N-1} b_n(252n^2+63n+5)(-24^4)^{-n}$, there exists a non-explicit threshold $p_0$ (independent of $m, r, N$) such that for every prime $p > p_0$, there is a power series $J_p(Z) = \sum_{i \ge 0} a_i Z^i \in p^5\mathbb{Z}_p[[Z]]$ with $v_p(a_i) \ge \max(5, (i+5)/2)$ satisfying for all $N \ge 1$:
   $$S(pN) - p^2 S(N) = -N^5\,b_N\,(-24^4)^{-N}\,J_p(N),$$
   yielding $v_p(S(m p^r) - p^2 S(m p^{r-1})) \ge 5r + 5v_p(m) + v_p(b_m)$ for all $m, r \ge 1$ and exact valuations $v_p(S(p^r)) = 2r$ with $p^{-2r} S(p^r) \equiv 5 \pmod{p^3}$ (resolving Zudilin's 2009 conjecture *J. Number Theory* 129:1848–1857, eq. (28) for all $p > p_0$). The proof lifts the algebraic surface class via Grothendieck–Riemann–Roch to a rational matrix $5$-form, bounds logarithmic de Rham denominators, establishes the Cartier eigenvalue $\lambda(C_p\omega_H) = p^2\lambda(\omega_H)$ via an integral Koszul representation identity and overconvergent homotopy, and combines it with an exact fifth-order simplex-product telescoping identity and $p$-adic factorial interpolation.
3. **Explicit rational three-term differential form representation and exact sign $m = -2$** ([Theorem 1.4](sections/01-intro.tex), [Section 8](sections/08-three-term.tex)): Realizes $Z|_Y = \{A_1 = A_2 = A_3 = 0\} \subset Y = \{F = 0\} \subset \mathbb{A}^5$ with explicit vectors $A \cdot B' = 1$ on $O = \{F \neq 0\}$, determines the exact signed torus intersection multiplicity $Z \cdot \mathcal{T}_0 = -2$ (giving $m = -2$ and vanishing-sphere coordinates $-a_0/24$), and proves $96\,\Psi(A,B') = \Theta + \mathrm{d}\eta$ for a regular algebraic $4$-form $\eta \in \Omega^4_{O/\mathbb{Q}}$ via fiber integration, a relative Thom lift, Stokes's theorem on the affine quadric $Q_5 = \{u \cdot v = 1\}$, and Grothendieck's algebraic de Rham theorem.

## Verification and reproducibility

All theorems are completely unconditional and rely solely on classical published literature and standard references (Serre, Grothendieck, Griffiths, Deligne, Beukers–Heckman, Saito, Weibel, Fulton, Voisin, Włodarczyk, Peters–Steenbrink, Beilinson, Milne, Fujino–Fujisawa, Fedorov, Stacks Project) together with two short, self-contained outward-rounded integer interval arithmetic scripts.

All three Python scripts in [`code/`](code/) use **only Python's standard library** (no third-party packages required):

```bash
python3 code/cert_vanishing_interval.py   # Certificate 1 (scale 10^75, N_cut = 40)
python3 code/cert_period_residual.py      # Certificate 2 (scale 10^250, N_cut = 135)
python3 code/verify_supercongruences.py   # 100-digit pi check & exact p-adic checks for 5 <= p <= 101
```

## AI disclosure

AI-assisted mathematical reasoning tools and independent fresh-context LLM referees were used extensively in mathematical exploration, proof drafting, line-by-line verification, primary-source literature checking, reproducible script verification, and separate section-by-section and full-manuscript technical reviews under human mathematical supervision. This manuscript has not undergone external journal peer review or formal verification in a proof assistant.

## Building the manuscript

The source uses pdfLaTeX and BibTeX. With a standard TeX Live installation, run:

```bash
latexmk -pdf main.tex
```

The generated `main.pdf` is distributed as `2026-12-guillera-ramanujan-pi-squared-supercongruences-en.pdf`.
