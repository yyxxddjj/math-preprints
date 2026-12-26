# Integral division points on semiabelian varieties

**Kun He** · Renmin University of China · [hekun2023@ruc.edu.cn](mailto:hekun2023@ruc.edu.cn)

**Wenjie Jian** · Beijing Institute of Technology · [1120233310@bit.edu.cn](mailto:1120233310@bit.edu.cn)

[Read the revised manuscript](grant-ih-conjecture-en.pdf) · [Source ZIP](grant-ih-conjecture-en-source.zip) · [LaTeX source](main.tex) · [References](refs.bib)

## The result

The paper addresses [Grant and Ih, *Integral division points on curves*, Conjecture 1.1](https://math.colorado.edu/~grant/publications/compositio.pdf#page=3).

Let $G$ be a semiabelian variety over a number field and let $\Gamma$ be the entire division group of a finitely generated subgroup of its geometric points. Fix a nonzero effective divisor $D$, a completion with an integral model and a finite set $S$ of places containing the archimedean places. Integrality requires avoidance of the closure of the support and the boundary at every extension of every place outside $S$.

Theorem 1.1 states that Zariski density of these integral division points forces a **single** $Q\in\Gamma$ such that every geometric component of $D-Q$ is a torsion translate of a semiabelian subvariety. Conversely, in that exceptional case, one fixed enlargement of $S$ suffices for density.

Theorem 1.2 gives the separation estimate in a fixed finite extension of a local field. Section 2 explains how the estimate enters the global argument and how it is proved by comparing the costs of jets at two centers.

## Revision and verification

The earlier version was withdrawn. Its argument for a common direction in a Galois orbit and its passage from separate local estimates to a joint comparison were insufficient. This manuscript replaces those arguments. It uses a decomposition with a direction for each conditional distribution, keeps the original height in the tail estimates and selects a single replication level for each finite comparison. The proof specifies the common kernel length and the order of the limits at the receiving place.

The direct Hodge systems are presented on independent columns before the auxiliary prime is chosen. Excluding the prime divisors of finitely many lattice indices gives the required changes of basis at every division level. The moving systems retain their finite kernels. The manuscript also specifies the common bands in the Smith calculation, the choice of analytic branches in the transport matrices and the order of averaging and determinant corrections.

The paper uses published results and preprints. The bibliography links to the versions used, including the December 11, 2026 editions in the [OpenAI mathematics repository](https://github.com/openai/math/tree/0a7d702ba75db81ba09de7600adeefcd637588c1/preprints). AI systems were used extensively in mathematical development, informal checking, writing and revision. This manuscript has not undergone external peer review or formal verification.

## Building the manuscript

The source uses pdfLaTeX and BibTeX. With a full TeX Live installation, run `latexmk -pdf main.tex` in the source directory. The source includes `macros.tex`, `sections/`, `figures/`, `refs.bib` and `main.bbl`. Both diagrams use TikZ. The generated file `main.pdf` is distributed as `grant-ih-conjecture-en.pdf`.
