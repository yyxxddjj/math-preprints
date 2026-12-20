# Deciding Perfect Powers in General Linear Recurrence Sequences: Algorithms, Densities, and Sparse Pisot–Hadamard Theorems

**Kun He** · Renmin University of China · [hekun2023@ruc.edu.cn](mailto:hekun2023@ruc.edu.cn)

**Wenjie Jian** · Beijing Institute of Technology · [1120233310@bit.edu.cn](mailto:1120233310@bit.edu.cn)

[English preprint (PDF, 73 pages)](lrs-perfect-powers-en.pdf) · [LaTeX source](main.tex) · [Sections](sections/) · [Bibliography](refs.bib) · [All manuscripts](../README.md#manuscripts)

First posted 2026-12-20.

## Results

Given an arbitrary homogeneous integer linear recurrence sequence $(u_n)_{n \ge 0}$ with constant coefficients, we study the set of nontrivial perfect-power indices
$$
\mathcal{P}(u) = \{n \in \mathbb{Z}_{\ge 0} : \exists\, y, d \in \mathbb{Z},\ |y| > 1,\ d \ge 2,\ u_n = y^d\},
$$
with no restrictions on order, characteristic roots, simplicity, non-degeneracy, or exponent $d$.

* **Complete decision algorithm and exponent dichotomy (Theorem 1.3):** A uniform halting algorithm decides whether $\mathcal{P}(u)$ is empty or finite, lists all indices when finite, computes the exact sets of prime exponents $L_+(u) = \{\ell : H_\ell(u) \neq \varnothing\}$ and $L_\infty(u) = \{\ell : |H_\ell(u)| = \infty\}$ (both simultaneously finite or simultaneously cofinite in the primes), enumerates $H_\ell(u)$ for every $\ell \in L_+(u) \setminus L_\infty(u)$, and decides the full-exponent dichotomy including composite exponents (either all hit exponents $e \ge 2$ are bounded by a computable $B$, or $|H_\ell(u)| = \infty$ for every prime $\ell > B$).
* **Rational natural density, square-root error, and eventual periodicity (Theorem 1.4):** A halting algorithm computes a unique purely periodic set $T = \{n \ge 0 : n \bmod q \in D\}$ and $C \ge 1$ such that $\#((\mathcal{P}(u) \triangle T) \cap [0, N)) \le C\sqrt{N}$ for all $N \ge 1$, giving a computable rational natural density $|D|/q$, and decides whether $\mathcal{P}(u)$ is eventually periodic (outputting the period and exact finite symmetric difference when it is). The examples $u_n = n$ and $u_n = -2^n$ show that $O(\sqrt{N})$ cannot be improved to $o(\sqrt{N})$ and that density~$1$ does not imply eventual periodicity.
* **Effective zero sets from truncated Vojta alone (Theorem 1.5):** A logarithmic-Gauss dimension descent computes effective $S$-unit coset coverings on arbitrary proper closed subsets of $\mathbb{G}_{\mathrm{m}}^r$, finite intersections with multiplicatively independent orbits $P_m = (m, \gamma_1^m, \dots, \gamma_s^m)$, and exact effective Skolem–Mahler–Lech zero sets for arbitrary LRS over number fields—without invoking any independent Skolem or Schanuel/QEG input.
* **Sparse Pisot $d$-th root and sparse Hadamard quotients without dominant roots (Theorem 1.6):** Resolves [Goel, Question 6.1(1)](https://hexagonmath.org/pdf/2612.01119v1#page=25) in the computable sense without dominant-root, non-degeneracy, or splitting assumptions, giving exact $K^d$ index sets (simple nonzero roots), minimal monic multipliers $V$ and finite exceptions when none exists, exact $S$-integrality sets when $V = 1$ (covering all simple denominators), and uniform computable cutoffs over bounded-degree, bounded-discriminant, bounded-height families. An explicit counterexample (Proposition 7.2) shows that without a dominant root no single original denominator coefficient works uniformly across residue classes.
* **Irreducible recurrences beyond dominant roots and structural barriers (Theorem 1.7 & Proposition 1.8):** Gives a complete effective classification relaxing the dominant-root condition of [Bugeaud–Kaneko, p. 222](https://www.jstage.jst.go.jp/article/kyushujm/73/2/73_221/_pdf#page=2), proves exact simple-prime-divisor asymptotics $\sum_{p \notin S_0,\, \operatorname{ord}_p u_n = 1} \log p = nH + o(n)$ whenever a root ratio is non-torsion, exhibits the counterexample $u_0 = u_1 = 1, u_{n+2} = 2u_n$ ($u_{4m} = 4^m$), proves a polynomial-time indexwise reduction from Skolem's problem to $\mathcal{P}(W)$ increasing order by at most~$1$, and constructs fixed order-$2$ recurrences attaining a unique nontrivial perfect power at any prescribed index $N \ge 1$.

## Method and scope

* [Section 2](sections/02-overview.tex) presents the four-mechanism overview and global dependency architecture.
* [Section 3](sections/03-prelim.tex) proves unconditional torsion-free grouping with certified free bases and Galois algebraic descent.
* [Section 4](sections/04-zerosets.tex) executes the logarithmic-Gauss dimension descent to recover effective toric orbit intersections and Skolem–Mahler–Lech zero sets.
* [Section 5](sections/05-toric-valuations.tex) establishes simultaneous toric monomial-graph desingularization, a double truncated Vojta inequality with exact difference heights and locally primitive Segre contact equations, exclusive simple-valuation asymptotics, uniform local valuation slopes, and joint valuation-vector asymptotics.
* [Section 6](sections/06-perfect-powers.tex) proves Theorems 1.3 and 1.4 top-down from order-bounded exponent control, single-base rank criteria, $\mathbb{P}^1$ truncation, Pell-congruence solvers, and smooth-base power counting.
* [Sections 7–8](sections/07-sparse-pisot-hadamard.tex) prove Theorems 1.6 and 1.7 and Proposition 1.8.

All algorithms guarantee termination (computability) without claiming practical running times or elementary cutoff growth bounds. Deciding the exact $S$-integrality set in sparse Hadamard quotients when the minimal multiplier $V(t)$ is nonconstant remains open ([Section 9](sections/09-concluding.tex)).

## External inputs and review status

Every conditional theorem in this paper relies solely on:

* the fixed-number-field rational-point case ($r = 1$) of [OpenAI, *Vojta's conjecture and strong Bombieri–Lang*, Theorem A](https://github.com/openai/math/blob/25d68c071b4859f800ddbe07a3d51f37830104d2/preprints/Vojtas-conjecture-and-strong-Bombieri-Lang-December-11-2026/build/main.tex#L212-L285) (December 11, 2026, commit `25d68c07`), accepted as an external input without reproving it; and
* classical characteristic-zero weak principalization ([Temkin, *Israel J. Math.* 224 (2018), Theorem 1.1.11](https://arxiv.org/pdf/0912.2570v3#page=4)).

The proofs do **not** depend on QEG I or any separate effective Skolem oracle.

This research preprint was developed with extensive AI assistance in proof development, literature verification, drafting, separate chapter-by-chapter independent reviews, and independent full-manuscript review. It has not undergone journal peer review or formal verification.

## Build

The LaTeX project includes all sources and uses pdfLaTeX, BibTeX, and TikZ. From this directory, run:

```sh
latexmk -pdf -jobname=lrs-perfect-powers-en main.tex
```

No network connection, external figures, or shell escape are required.
