# Computing Isolated Points and Degree Sets on Curves over Number Fields

**Kun He** · Renmin University of China · [hekun2023@ruc.edu.cn](mailto:hekun2023@ruc.edu.cn)

**Wenjie Jian** · Beijing Institute of Technology · [1120233310@bit.edu.cn](mailto:1120233310@bit.edu.cn)

[English preprint (PDF, 20 pages)](isolated-points-degree-sets-en.pdf) · [LaTeX source](main.tex) · [Bibliography](refs.bib)

## Problem

Let $C/K$ be a smooth projective geometrically integral curve of genus $g\ge 2$ over a number field, with Jacobian $J$. Which degrees occur among closed points? In which degrees are there infinitely many points? Even in a degree of infinite occurrence, there may be isolated points.

[Goel's Conjecture 7.2](https://hexagonmath.org/pdf/2612.00905v2#page=31) asks for the exact list of all $K$-isolated closed points of degree at most a given $d\ge 1$, with no exclusion of positive-dimensional abelian translates in the Abel images. The paper gives two conditional reductions.

## Results and assumptions

* **Selection from a finite list.** Theorem 1.1 takes a list meeting every target orbit. It computes the maximal abelian subvarieties through each candidate in the translated Abel image and tests their ranks. The covering assertion of [Goel, Corollary 4.8](https://hexagonmath.org/pdf/2612.00905v2#page=19) supplies such a list. The test on a single point needs no covering list.
* **Degree sets and point lists.** Theorem 1.2 uses effective Mordell–Lang in the precise form of equation (1.2), supplied by the number-field abelian case of [Goel, Theorem 1](https://hexagonmath.org/pdf/2612.01979v2#page=5). It computes the degree set, density degree set, both parametrization degree sets, index, gonality, all closed points in every degree of finite occurrence, and all sporadic and isolated points. It uses no isolated-point height bound.
* **Common arithmetic input.** Either algorithm can start with points generating a finite-index subgroup of $J(K)$, with no known index bound. Alternatively, it suffices that a single primary part of the Tate–Shafarevich group of $J/K$ be finite. The prime need not be given. [OpenAI, Theorem 1.1](https://raw.githubusercontent.com/openai/math/25d68c071b4859f800ddbe07a3d51f37830104d2/preprints/Finiteness-of-Tate-Shafarevich-groups-of-abelian-varieties-over-number-fields-December-19-2026/paper.pdf#page=1) states a stronger result. Neither algorithm requires a rational point on the curve or generators over a field extension.

The geometric algorithm of Theorem 3.2 and the torsion bound of Proposition 3.3 are unconditional. For a projective family of closed subsets of a fixed abelian variety, the algorithm computes the maximal abelian directions and the parameter loci where they occur. Appendix A explains finite descent and saturation. Appendix B records consequences of earlier results on zero-cycles and smooth intersections of two quadrics under the separate hypotheses stated there.

These are termination results. No running-time bound or software implementation is claimed.

## Review status

This is a research preprint. OpenAI's Codex assisted with proof development, drafting, reference checks and review. The reductions use the indicated preprint statements and their upstream hypotheses conditionally. The manuscript has not undergone journal peer review or formal verification.

## Build

Use a TeX Live distribution with pdfLaTeX, BibTeX and latexmk. From this directory, run `latexmk -pdf main.tex` to produce `main.pdf`. To reproduce the release filename, run

```sh
latexmk -pdf -jobname=isolated-points-degree-sets-en main.tex
```

All inputs are in this directory. No shell escape or external data files are needed.
