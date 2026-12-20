# Computing the Hyperbolicity Locus of Plane Curve Complements

**Kun He** · Renmin University of China · [hekun2023@ruc.edu.cn](mailto:hekun2023@ruc.edu.cn)

**Wenjie Jian** · Beijing Institute of Technology · [1120233310@bit.edu.cn](mailto:1120233310@bit.edu.cn)

[English preprint](plane-complement-hyperbolicity-en.pdf) · [LaTeX source](main.tex) · [Sections](sections/) · [Bibliography](refs.bib)

## Results

Fix an ordered list of positive degrees. Consider smooth, distinct plane curves of these degrees with transverse intersections and no triple points. An obstruction is an integral rational curve not contained in the boundary whose normalization loses at most two points on removing the boundary. Two branches through one boundary point can cost two punctures.

* **Plane complements.** Under the two inputs below, the parameters giving a Kobayashi hyperbolic complement form a computable Zariski open set. This is also the locus of hyperbolic embedding. It is nonempty exactly from total degree five on. Every member of total degree at most four admits a line obstruction. In degree at least five the algorithm computes equations of the full bad locus, lists all obstructions for exact input, and gives a common positive logarithmic genus coefficient away from those curves.
* **Cyclic covers.** For the degree-$m$ cover $w^m=F$ with smooth branch of degree $mk$, the locus with no curves of geometric genus zero or one is nonempty exactly when $k(m-1)>4$ or $(m,k)=(5,1)$. Section 5 includes the algebraic argument for the cyclic quintic from [Guo, Hou and Xie, Theorem 5.1 and Corollary 5.2](https://xiesongyan.github.io/papers/guo_hou_xie_hyperbolicity_cyclic_covers_projective_space_2026.pdf?v=d1b46d84bbf4#page=8). Computability of the open set and identification with analytic hyperbolicity have separate hypotheses.
* **Three very ample components.** Theorem 6.1 answers [Caporaso and Turchet, Questions 1 and 2](https://arxiv.org/pdf/2603.25477v1#page=12) without either input. For the triples in the theorem, every integral curve $C$ not contained in the boundary with at most two punctures satisfies $H\cdot C\le\max_i H\cdot B_i$ for any very ample polarization $H$. The triangle of lines is excluded. Section 6.1 gives counterexamples to the fixed-triple emptiness and degree-two assertions in Theorems 4.2 and 4.4 of the linked version. The finiteness conclusion survives.

## Conditional inputs

1. **(W)** Hypothesis A.1 specifies the logarithmic Witt jet filtration, functoriality and pole estimates used from [OpenAI, Sections 14.2–14.4](https://github.com/openai/math/blob/25d68c071b4859f800ddbe07a3d51f37830104d2/preprints/Vojtas-conjecture-and-strong-Bombieri-Lang-December-11-2026/build/main.tex#L6858-L7236). Appendix A extracts a computable surface cutoff, including a recursion from the proof of [OpenAI, Lemma 3.4](https://raw.githubusercontent.com/openai/math/25d68c071b4859f800ddbe07a3d51f37830104d2/preprints/The-abc-conjecture-December-11-2026/paper.pdf#page=15). This is the input for the general algebraic algorithms.
2. **(S)** The assertion that a smooth complex projective surface of general type has no Zariski dense entire curve is taken from [Guo, Hou and Xie, Theorem 1.1](https://arxiv.org/pdf/2612.24584v1#page=1). Their preliminary manuscript reports that full human review is pending. This assumption identifies the algebraic test with analytic hyperbolicity for each fiber.

For at least three plane components in total degree at least five, Section 4 gives the obstruction algorithm without (W), and [Ru and Wang, Theorem 1](https://arxiv.org/pdf/2506.00873v1#page=2) suffices in place of (S).

The input consists of exact coefficients in a presented finitely generated field of characteristic zero. The algorithms establish termination. The paper supplies neither a running-time bound nor an implementation of the general search.

## Review status

OpenAI's Codex assisted with proof development, drafting, source checks, separate section reviews and review of the combined manuscript. These AI reviews check deductions under the stated assumptions. They do not establish the external preprints. This research preprint has not undergone journal peer review or formal verification.

## Build

The release build uses pdfLaTeX, BibTeX and latexmk from TeX Live 2025. Run this command in the manuscript directory to reproduce the release filename.

~~~sh
latexmk -pdf -halt-on-error -jobname=plane-complement-hyperbolicity-en main.tex
~~~
