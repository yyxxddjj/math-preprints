# Critical Shrinking-Window Reductions, Sufficient Criteria, and Certified Long-Waiting Instances for Multiple-Root Positivity and Continuous Skolem

**Kun He** · Renmin University of China · [hekun2023@ruc.edu.cn](mailto:hekun2023@ruc.edu.cn)

**Wenjie Jian** · Beijing Institute of Technology · [1120233310@bit.edu.cn](mailto:1120233310@bit.edu.cn)

[English preprint · 68 pages](2026-12-multiple-root-critical-window-reductions-en.pdf) · [LaTeX](main.tex) · [Sections](sections/) · [Bibliography](refs.bib) · [Reproducibility Code & Data](reproducibility/)

> **Strict scope statement:** Both **general multiple-root discrete Positivity** (already at order $6$) and **general multiple-root Continuous Skolem** on $[0,\infty)$ (already at order $9$) remain **open problems**. This paper makes no claim to decide either problem in full generality; all claims strictly stop at exact bidirectional/single-query reductions, decidable subfamilies, verifiable unconditional sufficient criteria, structural contrasts, and certified finite computational witnesses.

## Main theorems

* **[Theorem 1.1](sections/01-intro.tex) (Arbitrary-order sign-preserving encoding & $F(n) < 2^{-n}$ equivalence):** Unconditionally (via regular-representation trace encoding and [Fuchs–Heintze 2020](https://arxiv.org/abs/2006.11074)), arbitrary-order integer Positivity is uniformly Turing equivalent to deciding $\exists n \ge 0 : F(n) < 2^{-n}$ for admissible conjugate-closed non-degenerate unimodular power sums $F$ (and simultaneously to phase sign-testing plus effective $2^{-n}$ cutoffs).
* **[Theorem 1.2](sections/01-intro.tex) (Single-query order-$\le 7$ reduction to zero-free order-$6$ critical windows):** An unconditional, uniformly halting classical transformation reduces order-$\le 7$ integer Positivity (allowing zero roots, repeated roots, and degeneracies) to a single order-$\le 6$ **zero-free** integer LRS Positivity query—equivalently the negation of a single endpoint-free imaginary-quadratic one-sided shrinking-window query $0 < \arg(\lambda^n/\zeta) < 2\arctan(c/(2(n+b)))$ ($\lambda, \zeta \in \mathbb{Q}(i\sqrt{D})\cap\mathbb{T}$), preserving computability (without reducing complexity or extending to order $8$).
* **[Theorem 1.3](sections/01-intro.tex) (Order-$6$ multiple-root binary-interval search & unbounded classification):** For real-algebraic multiple-root LRS of order $\le 6$, binary-interval search for earliest negative/zero/positive indices lies in $\mathsf{P}$, and all four unbounded Positivity/Ultimate Positivity problems lie in $\mathsf{P}$ outside the exact critical branch $(n+c)(1-\cos x_n) + d\sin x_n$ ($e^{ix_n} = \eta z^n$).
* **[Theorem 1.4](sections/01-intro.tex) (Order-$\le 7$ bounded-initial-value decidability & $O(M^6\log^{O(1)}(M+2))$ table generation):** Order-$\le 7$ integer Positivity is uniformly decidable whenever any shifted block's $\gcd$-normalized max norm is $\le 15$ (with automatic extraction screening and witness bound $< 2^{17\,377}$). For arbitrary normalized bound $M \ge 1$, after checking $12$ fixed early indices, at most $O_\varepsilon(M^{5+\varepsilon})$ unresolved critical records arise ($O(M^2)$ with $R > KM$), and a deterministic $O(M^6\log^{O(1)}(M+2))$-bit-time generator attaches to each record either a certified negative tag or an endpoint-free binary-start window query with $O(\log(M+2))$-bit parameters.
* **[Theorem 1.5](sections/01-intro.tex) (Two mutually incomparable unconditional sufficient hierarchies in arbitrary order):** Establishes (i) a seven-class covering criterion (Baker–Wüstholz tubes, single-character equations, a norm-$7$ Fourier dual tube, synchronous arctangent tubes, linear angular combinations, and coprime degree-$d$ angular polynomial pairs) with effective $\exp(-J(\log n)^2)$ positive tails and a rank-$p$ ($p \ge 3$) moment-curve strict enlargement over six classes; and (ii) a complementary all-degree down-closed asymmetric-width and drift criterion with exact polynomial-thickening stability ($t^{-D}$) outputting *all* negatives and zeros, separated from both earlier drift tests and all seven classes of (i) by an explicit minimal order-$100$ integer family.
* **[Theorem 1.6](sections/01-intro.tex) (Effective density-one bit-length certification & polynomial-time late witnesses):** Over $Z_H = \{\zeta \in \mathbb{Q}(i\sqrt{D})\cap\mathbb{T} : \operatorname{den}(2\operatorname{Re}\zeta) \le H\}$, scanning to $O(\log S(\zeta))$ certifies the exact first hit on a density-one subset of centers (explicitly noting this says nothing about any prescribed fixed center such as $\zeta = 1$); on $\rho = (11+5i\sqrt{3})/14$, a deterministic $\mathrm{poly}(\log H)$-bit-time algorithm certifies exponentially late exact first negatives $H^\eta \le m \le \sqrt{H}$ simultaneously across $A \le K \le 2A$ ($A = 256\lceil\log_2 H\rceil$) for $\gg H/\log H$ mod-torsion independent centers.
* **[Theorem 1.7](sections/01-intro.tex) (Certified $1{,}309{,}551$-bit first-negative order-$6$ family):** For $u_n(K) = 14^n[Kn(1-\operatorname{Re}\rho^n) - \operatorname{Im}(\rho^n)/\sqrt{3}]$ ($\rho = (11+5i\sqrt{3})/14$, $u_0(K) = 0$), proves the exact even-convergent criterion and certifies an $18$-regime table for $1 \le K \le 2{,}101{,}917$ reaching $n_-(K) = q_{764\,710}$ ($1{,}309{,}551$ binary bits, $\approx 394{,}214$ decimal digits, $q_{764\,710} \equiv 556{,}269{,}907 \pmod{10^9+7}$) for $196{,}119 \le K \le 2{,}101{,}917$ (distinct from Wildberger's Pythagorean witness and Bacik et al. §8.3; finite witness only, leaving $K \ge 2{,}101{,}918$ and Ultimate Positivity open).
* **[Theorem 1.8](sections/01-intro.tex) (Order-$\le 9$ Continuous Skolem reductions & quadratic-irrational torsion-phase decidability):** Classifies order-$\le 9$ continuous exponential polynomials outside a single critical family (unboundedness in $\mathsf{P}$ on genuine multiple-root order-$9$ inputs outside it); proves exact bidirectional equivalences for half-line Continuous Skolem ($\mathcal{H}_\exists$) and Unbounded Zeros ($\mathcal{H}_\infty$) with polynomial-bit-time many-one reverse reductions to minimal order-$9$ ODEs; proves unconditionally via Baker (1966) that the inhomogeneous offset $(\psi - \alpha\phi)/(2\pi)$ is algebraic iff $e^{i\phi}, e^{i\psi}$ are roots of unity; resolves the quadratic-irrational torsion-phase subfamily (covering rational order-$9$ ODEs with torsion phases); and contrasts why transcendence of $\arg(\lambda)/(2\pi)$ blocks any direct transfer to discrete order $6$.
* **[Theorem 1.9](sections/01-intro.tex) (Quadratic-unit encoding & unconditional three-frequency waiting bounds):** Unconditionally proves three-way equivalence and degree-$1$ zero-growth-rate rank-$\le 3$ continuous Skolem encoding for $(3+2\sqrt{2})^k$ orbits, uniform linear $[K, B(K+1)]$ and asymptotic $o(K)$ waiting bounds below $a_* = (2-\sqrt{2})/4$ via Akiyama–Kaneko (2021) and Schmidt's Subspace Theorem, and uniform $[X, X^A]$ / $[X, X^{1+\varepsilon}]$ zero bounds for $F_\gamma(t) = (t+2)^2(4 - 2\cos t + 2\cos(\sqrt{2}t)) - 14/3 + \cos(\gamma t)$ ($\gamma \notin \mathbb{Q}(\sqrt{2})$).

## Dependency boundaries & priority attribution

* **100% classical unconditional (zero QEG, zero December 2026 Vojta/Schanuel preprints):** Theorems 1.1, 1.2, 1.4, 1.5 (except the isolated sparse-quotient remark invoking [`2026-12-simple-lrs-positivity`](../2026-12-simple-lrs-positivity/)), 1.6, 1.7, the algebraic-offset characterization in Theorem 1.8(iii) (Baker 1966), and Theorem 1.9.
* **QEG II/III and companion low-order interfaces:** Only Theorem 1.3 and Theorem 1.8(i)–(ii) (plus the finite-prefix check in Theorem 1.8(iii)) invoke [QEG II](../2026-12-quantitative-exponential-geometry/), [QEG III](../2026-12-semiabelian-exponential-geometry/), and companion low-order geometric primitives.
* **Excluded conditional result:** As detailed in [Remark 8.1](sections/08-concluding.tex), conditional order-$8$ discrete equivalences relying on an unverified curve-period Subspace hypothesis are deliberately excluded from our main theorems.
* **Priority boundaries:** We make no exclusive priority claim for arbitrary-order integer Skolem decidability, arbitrary-order simple Positivity decidability, or fixed-order integer zero sets in $\mathsf{P}/\mathsf{FP}$ (see [Bacik et al., December 22, 2026 survey, §10](https://hexagonmath.org/pdf/2612.05911v1)).

## Reproducibility package

The [`reproducibility/`](reproducibility/) subdirectory archives `first_negative_table.csv` together with two completely independent exact-arithmetic pipelines verifying all $18$ regimes of Theorem 1.7 byte-for-byte:
1. Pure-integer Machin + binary-splitting $\arctan(\sqrt{3}/5)$ + global cylinder verification (`prefix-check.py` for `python-flint`, and its standalone C/GMP port `verify_machin_gmp.c`, ~2.4 s on Apple Silicon);
2. Outward-rounded MPFR $\arccos(11/14)/(2\pi)$ + exact GMP block-Euclidean verification (`verify_top2_mpfr.c` and `verify_all18_mpfr.c`, ~7.7 s on Apple Silicon).

See [`reproducibility/README.md`](reproducibility/README.md) for exact build and `diff` commands.

## Verification & AI assistance

AI-assisted mathematical reasoning tools (including structured proving workflows and independent fresh-context LLM referees) were used during proof exploration, primary-source literature verification, manuscript drafting, and separate section-by-section, full-manuscript, and post-revision technical reviews under human mathematical supervision and responsibility. All cited external papers and preprints were checked against their primary texts without independently re-proving external preprints. All computational certificates for Theorem 1.7 (both independent pipelines) and Theorem 1.4 ($11$ Python scripts and $6$ C++ programs compiled with `-fsanitize=undefined`) were independently re-executed on local hardware prior to posting. This preprint has not undergone external journal peer review or formal verification.

## Rebuild

With TeX Live (`pdflatex`, `bibtex`), run in this directory:

```sh
pdflatex -interaction=nonstopmode main.tex
bibtex main
pdflatex -interaction=nonstopmode main.tex
pdflatex -interaction=nonstopmode main.tex
```

This builds `main.pdf` (posted here as `2026-12-multiple-root-critical-window-reductions-en.pdf`, 68 pages). Both figures are drawn in TikZ and all bibliography entries are local in `refs.bib`.
