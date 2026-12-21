# Adelically Open Sets of Generic Orbits

**Kun He** · Renmin University of China · [hekun2023@ruc.edu.cn](mailto:hekun2023@ruc.edu.cn)

**Wenjie Jian** · Beijing Institute of Technology · [1120233310@bit.edu.cn](mailto:1120233310@bit.edu.cn)

[English preprint · 36 pages](adelic-open-generic-orbits-en.pdf) · [LaTeX](main.tex) · [Sections](sections/) · [Bibliography](refs.bib)

## Main theorems

Let $K$ be a finitely generated field of characteristic zero with algebraic closure $k = \overline{K}$, and let $X$ be a geometrically integral projective $K$-variety of dimension $n \ge 2$ equipped with a dominant rational self-map $f : X \dashrightarrow X$ of dynamical degrees $\lambda_0(f), \dots, \lambda_n(f)$ and topological degree $D = \lambda_n(f)$. We equip $X(k)$ with Xie's adelic topology.

* **[Theorem 1.1](sections/01-intro.tex) (Goel's Open Question 9.2):** Whenever $D > \max_{0 \le i < n} \lambda_i(f)$ (and simultaneously for any finite family of such maps $f_1, \dots, f_b$ and dense open subsets $U_1, \dots, U_b \subseteq X_k$), there exists a nonempty adelic open subset $\Omega \subseteq X(k)$ on which every point has a stepwise well-defined, generic forward $f_j$-orbit contained in $U_j$.
* **[Theorem 1.2](sections/01-intro.tex) & [Corollary 1.3](sections/01-intro.tex) (Surface Adelic Zariski Dense Orbit Conjecture):** Under $k(X_k)^f = k$, the degree threshold weakens to $D > \max_{1 \le i \le n-2} \lambda_i(f)$. In dimension $n = 2$ this condition is vacuous, unconditionally resolving [Xie, Conjecture 1.10](https://arxiv.org/pdf/1905.07021v3#page=5) and [Jia–Shibata–Xie–Zhang, Conjecture 1.4](https://arxiv.org/pdf/2104.05339v2#page=2) for arbitrary dominant rational self-maps (including birational maps and maps with indeterminacy) of arbitrary integral algebraic surfaces (possibly singular or non-projective), with open-set avoidance, genericity, and simultaneous finite families.
* **[Theorem 1.4](sections/01-intro.tex) (Galois transitivity beyond large topological degree):** When $k(X_k)^f = k$ and $D > \max_{0 \le j \le n-2} \lambda_j(f)$—covering in particular the entire boundary regime $D = \lambda_{n-1}(f) > \max_{0 \le j \le n-2} \lambda_j(f)$ in [Goel, Open Question 9.1](https://hexagonmath.org/pdf/2612.03021v1#page=15) as well as all non-birational surface maps ($D \ge 2$) without invariant rational functions—for any generically finite rational projection $\pi : X \dashrightarrow \mathbb{A}^n_K$ of degree $e$, after a fixed finite extension $E/K$ there exist $a \in E^n$ and $M, m \ge 1$ such that for every $t \in a + M\mathbb{Z}^n$, $\pi^{-1}(t)$ is a single reduced closed point of degree $e$ over $E$ whose geometric points $x$ have generic orbits in $U$ and full geometric $f^m$-backward fibers forming a single $\operatorname{Gal}(k/E(x))$-orbit.
* **[Corollary 1.5](sections/01-intro.tex) & [Theorem 1.6](sections/01-intro.tex) (Simultaneous maximal arithmetic degrees on surfaces):** For any finite family of dominant rational self-maps $f_1, \dots, f_b$ of an integral quasi-projective surface $X$ over $k = \overline{K}$ (with or without nonconstant invariant rational functions) and dense open subsets $U_1, \dots, U_b \subseteq X$, there exists a common nonempty adelic open subset $\Omega \subseteq X(k)$ on which every $x \in \Omega$ has stepwise well-defined forward $f_j$-orbits in $U_j$ attaining $\alpha_{f_j}(x) = \lambda_1(f_j)$ simultaneously (with generic orbits when $k(X)^{f_j} = k$), answering the surface case of the question preceding [Matsuzawa–Xie, Theorem 1.2](https://arxiv.org/pdf/2409.06160#page=3).

## Dependency boundaries

* **Completely unconditional (independent of Vojta's inequality, OpenAI preprints, and QEG):** Theorems 1.1, 1.2, Corollary 1.3, Theorem 1.4, and every branch of Theorem 1.6 with $\lambda_1(f_j) = 1$ or $k(X)^{f_j} \neq k$ rely solely on classical algebraic geometry and dynamics: Xie's adelic topology and $p$-adic interpolation ([arXiv:1905.07021v3](https://arxiv.org/pdf/1905.07021v3)), Bell–Moosa–Topaz ([J. Inst. Math. Jussieu, 2022](https://arxiv.org/abs/1812.08346)), Dinh–Nguyên–Truong ([arXiv:1108.4792](https://arxiv.org/pdf/1108.4792)), Luo–Song ([arXiv:2401.11982v3](https://arxiv.org/pdf/2401.11982v3)), Fulton's intersection theory, and Goel's congruence specialization lemma ([hexagon:2612.03021v1, Lemma 6.1](https://hexagonmath.org/pdf/2612.03021v1#page=11)) for Theorem 1.4.
* **Companion arithmetic input:** Only Corollary 1.5 and the branch $k(X)^{f_j} = k$, $\lambda_1(f_j) > 1$ of Theorem 1.6 additionally invoke our companion two-dimensional Kawaguchi–Silverman preprint ([`2026-12-surface-kawaguchi-silverman`](../2026-12-surface-kawaguchi-silverman/), Theorems 1.1 and 1.2, which cites OpenAI's December 11, 2026 truncated Vojta inequality, Theorem A, with zero circularity).

## Guide to the proof

* **[Section 3](sections/03-fibers.tex):** Proves Ordered Finite-Fiber Descent (Lemma 3.1) on a connected component of the diagonal complement $Y^{\times_V d} \setminus \bigcup_{a<b} \Delta_{ab}$, derives explicit $p$-adic residue-shift open avoidance from projective interpolation (Proposition 3.3), and constructs the master adelic open set $A$ with complete predecessor fibers (Proposition 3.4).
* **[Section 4](sections/04-degree.tex):** Establishes smoothness at $x$ and $\deg_{\mathrm{top}}(g|_Z) = D^m$ (Proposition 4.1), gives a self-contained projective-join proof of the refined B\'ezout inequality (Lemma 4.3), and isolates each intermediate dynamical degree $D \le \lambda_r(f)$ via target linear slices (Proposition 4.2), proving Theorem 1.1.
* **[Section 5](sections/05-hypersurfaces.tex):** Proves total invariance $g^*(Z) = Z$ of hypersurface orbit closures (Lemma 5.1) and excludes them via Bell–Moosa–Topaz (Lemma 5.2), proving Theorem 1.2 and Corollary 1.3.
* **[Section 6](sections/06-arithmetic.tex):** Proves Corollary 1.5 and Theorem 1.6 using our Birational Height Comparison Lemma (Lemma 2.2) and an unconditional fibration reduction via Dinh–Nguyên–Truong and Luo–Song when $k(X)^f \neq k$.
* **[Section 7](sections/07-galois.tex):** Proves Theorem 1.4 by combining pre-deletion of the finite totally invariant hypersurface list $\mathcal{H}_g$, the $p$-adic inverse function theorem over $\mathbb{C}_p$, and Goel's Lemma 6.1 in shifted coordinates.

## Verification & AI assistance

AI-assisted mathematical reasoning tools (OpenAI's Codex and independent fresh-context LLM referees) were used during proof development, verification of external references, manuscript drafting, and separate section-by-section and full-manuscript reviews under human mathematical supervision and responsibility. All cited literature statements and hypotheses were checked against primary texts without independently re-proving external preprints. This preprint has not undergone external journal peer review or formal verification.

## Rebuild

With TeX Live (`pdflatex`, `bibtex`, `latexmk`), run in this directory:

```sh
latexmk -pdf -halt-on-error main.tex
```

This builds `main.pdf` (posted here as `adelic-open-generic-orbits-en.pdf`). Both diagrams are drawn in TikZ and all bibliography entries are local in `refs.bib`.
