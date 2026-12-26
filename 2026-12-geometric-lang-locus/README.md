# Computing the Geometric Lang Exceptional Locus

> **Earlier version · December 20, 2026.** This preprint has been superseded by [*Effective Lang Exceptional Loci in Projective Families and Applications to Hyperbolicity*](../2026-12-lang-exceptional-loci/) ([53-page PDF](../2026-12-lang-exceptional-loci/lang-exceptional-loci-en.pdf)), dated December 26, 2026. Theorems 1.1–1.2, Corollary 1.3, equations (1.1)–(1.3) and Proposition 4.1 retain their numbering. The original PDF and source files remain available here for existing citations.

**Kun He** · Renmin University of China · [hekun2023@ruc.edu.cn](mailto:hekun2023@ruc.edu.cn)

**Wenjie Jian** · Beijing Institute of Technology · [1120233310@bit.edu.cn](mailto:1120233310@bit.edu.cn)

[English preprint](geometric-lang-locus-en.pdf) · [LaTeX source](main.tex) · [Sections](sections/) · [Bibliography](refs.bib)

## Problem

Given equations for a geometrically integral projective variety $X$ and a proper closed subset $D$, which points lie on a positive-dimensional geometric subvariety that fails to be of log general type relative to $D$? The locus $E(X,D)$ consists of all these points together with $D$. The definition includes subvarieties over extensions of the input field.

Even when the union is known to be closed, enumerating subvarieties does not tell us when to stop. The algorithm first produces a dense open on a smooth pair by considering entire families of hypersurface sections. It tests the discarded components recursively to determine exactly which ones belong in the answer.

## Results under the good minimal model input (GM)

* [Theorem 1.1](sections/introduction.tex) gives a single halting algorithm in arbitrary dimension over explicitly presented finitely generated fields of characteristic zero. It computes the log Kodaira dimension and the saturated radical homogeneous ideal of $E(X,D)$ over the input field. The locus commutes with algebraically closed field extension.
* For a pair of log general type and an ample line bundle $H$, the algorithm also returns a positive rational $b$. Every marked map $f:(V,S)\to(X,D)$ generically finite onto a positive-dimensional image meeting the complement satisfies

  $$K_V+S-b f^*H\quad\text{is pseudoeffective}.$$

  Here $V$ is smooth, integral and projective, and $S$ is a reduced simple normal crossings divisor containing the inverse boundary.
* [Theorem 1.2](sections/families.tex) computes a finite stratification of the admissible parameters in a projective family. The equations on each stratum give the exact reduced support in every geometric fibre. On a stratum of log general type one coefficient works for all fibres with the given relative very ample polarization. Corollary 1.3 gives uniform bounds for bounded presentations.

The result concerns computability. No practical running time or algorithm for listing arithmetic points is claimed.

## Dependencies and attribution

* **External hypothesis (GM).** The [adjoint decision procedure](sections/certificates.tex) uses the smooth reduced normal crossings case of [OpenAI, *Log abundance in characteristic zero*, Theorem 11.1](https://raw.githubusercontent.com/openai/math/25d68c071b4859f800ddbe07a3d51f37830104d2/preprints/Log-abundance-in-characteristic-zero-September-24-2026/paper.pdf#page=73) with [Lemma 2.2](https://raw.githubusercontent.com/openai/math/25d68c071b4859f800ddbe07a3d51f37830104d2/preprints/Log-abundance-in-characteristic-zero-September-24-2026/paper.pdf#page=8). This is assumed for termination. The algorithm does not require an effective minimal model program.
* **Geometric method.** [OpenAI, *Vojta’s conjecture and strong Bombieri–Lang*, Theorem 14.1](https://raw.githubusercontent.com/openai/math/25d68c071b4859f800ddbe07a3d51f37830104d2/preprints/Vojtas-conjecture-and-strong-Bombieri-Lang-December-11-2026/paper.pdf#page=82) gives the qualitative locus and positivity result. Its [discussion after Theorem C](https://github.com/openai/math/blob/25d68c071b4859f800ddbe07a3d51f37830104d2/preprints/Vojtas-conjecture-and-strong-Bombieri-Lang-December-11-2026/build/main.tex#L451-L460) distinguishes computing the intrinsic locus from computing an exceptional set for a height inequality. Sections 5–7 and Appendix A develop the required geometric estimates from that argument and [OpenAI, *The abc conjecture*, Lemma 3.4](https://raw.githubusercontent.com/openai/math/25d68c071b4859f800ddbe07a3d51f37830104d2/preprints/The-abc-conjecture-December-11-2026/paper.pdf#page=15). No arithmetic theorem from either preprint is used.

## Review status

OpenAI’s Codex assisted with proof development, literature checks, writing and revision. The manuscript received separate AI reviews of individual sections and of the full argument. It has not undergone journal peer review or formal verification.

## Build

With pdfLaTeX, BibTeX and the standard TeX Live packages installed, run the following command from this directory.

```sh
latexmk -pdf -jobname=geometric-lang-locus-en main.tex
```

All figures are typeset from source. The build requires no network access.
