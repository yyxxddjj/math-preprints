# Relative Lang Exceptional Loci and Hyperbolicity of Projective Surfaces

> **Earlier version · December 20, 2026.** This preprint has been superseded by [*Effective Lang Exceptional Loci in Projective Families and Applications to Hyperbolicity*](../2026-12-lang-exceptional-loci/) ([53-page PDF](../2026-12-lang-exceptional-loci/lang-exceptional-loci-en.pdf)), dated December 26, 2026. Theorems 1.1–1.3 and Corollary 1.4 here correspond to Theorems 1.4–1.6 and Corollary 1.7 in the combined paper. The original PDF and source files remain available here for existing citations.

**Kun He** · Renmin University of China · [hekun2023@ruc.edu.cn](mailto:hekun2023@ruc.edu.cn)

**Wenjie Jian** · Beijing Institute of Technology · [1120233310@bit.edu.cn](mailto:1120233310@bit.edu.cn)

[English preprint (PDF, 23 pages)](relative-lang-locus-en.pdf) · [LaTeX](main.tex) · [Sections](sections/) · [Bibliography](refs.bib) · [All manuscripts](../README.md#manuscripts)

First posted 2026-12-20.

## The question

Fix a smooth quintic surface and a point on it. Does a rational curve or a curve of geometric genus one pass through that point? We ask for equations in the coefficients of the surface and the coordinates of the point simultaneously.

In arbitrary dimension, $E(T)$ denotes the union of the positive-dimensional integral subvarieties of $T$ whose smooth projective models are not of general type. The union is taken over the geometric fiber, without first taking its closure.

## Results

* [Theorem 1.1](sections/relative.tex) proves an equivalence. Nondensity of $E(M)$ for every smooth complex projective variety $M$ of general type is equivalent to the existence of one reduced closed locus in the total space of every characteristic-zero projective family, with reduced geometric fibers exactly $E(T)$. This includes singular, reducible and nonflat families. The [specialization argument](sections/specialization.tex) tracks a prescribed point on a degenerating subvariety.
* [Theorem 1.2](sections/effective.tex) reduces computation of this locus, its image on the base, its inverse image under a section and a uniform positive genus–degree coefficient off the locus to an algorithm for single smooth varieties. The reduction works over explicitly presented finitely generated fields of characteristic zero. It proves termination under the stated input, with no practical time bound.
* [Theorem 1.3](sections/surfaces.tex) identifies $E(T)$ pointwise with the union of the images of nonconstant entire curves in dimension at most two, assuming (S) below. Under the algorithmic input and (S), Brody and Kobayashi hyperbolicity are decidable. The algebraic hyperbolicity test is independent of (S).
* [Corollary 1.4](sections/applications.tex) gives the entire hyperbolic locus among smooth surfaces in projective three-space as a computable nonempty Zariski open for every degree $d\ge5$, under the stated geometric and analytic inputs. No explicit new hyperbolic quintic is exhibited. The complete-intersection applications in higher dimension concern general type and the union of lines. They use [Bastianelli and Pacienza, Corollary B and Theorem E](https://arxiv.org/abs/2602.13083v1).

## Inputs and review status

The [introduction](sections/intro.tex) and [Section 4](sections/effective.tex) state the assumptions separately.

* **Geometric nondensity (L) and numerical estimate (N).** Both follow from the assertion of [OpenAI, Theorem 14.1](https://github.com/openai/math/blob/25d68c071b4859f800ddbe07a3d51f37830104d2/preprints/Vojtas-conjecture-and-strong-Bombieri-Lang-December-11-2026/build/main.tex#L6772-L6790). Only the separate arithmetic observation uses Theorem C(i). It makes no point-listing claim.
* **Algorithm (A).** The geometric computation of [*Computing the Geometric Lang Exceptional Locus*](https://github.com/yyxxddjj/math-preprints/tree/47ad3e540ad3e718ad2cb822ead8cb3c793a7c6e/2026-12-geometric-lang-locus) is an explicit input (Theorems 1.1 and 1.2, version 47ad3e5). That companion uses a good log minimal model hypothesis for its Kodaira dimension test. Section 4 gives a second reduction from its family statement. For smooth surfaces of general type, a computable degree cutoff (D) from its Proposition 4.1 suffices for the equations of the exceptional locus.
* **Surface input (S).** We assume exclusion of Zariski dense entire curves on smooth complex projective surfaces of general type. [Guo, Hou and Xie, Theorem 1.1](https://arxiv.org/pdf/2612.24584v1#page=1) would imply this. Their manuscript is preliminary. [Xie's notice](https://xiesongyan.github.io/) states that the arguments await verification.

AI systems assisted with proof development, source checks, writing, separate section reviews and full-manuscript review. The review covered the reductions in this paper. It did not independently verify the external preprint proofs or the companion algorithm. This preprint has not undergone journal peer review or formal verification.

## Build

The source uses pdfLaTeX, BibTeX and TikZ. From this directory, run

```sh
latexmk -pdf -jobname=relative-lang-locus-en main.tex
```

All figures are generated from the source. No network access or shell escape is required.
