# Effective Multitime Orbit Intersections for Rational Maps and Semiabelian Actions

**Kun He** · Renmin University of China · [hekun2023@ruc.edu.cn](mailto:hekun2023@ruc.edu.cn)

**Wenjie Jian** · Beijing Institute of Technology · [1120233310@bit.edu.cn](mailto:1120233310@bit.edu.cn)

[English preprint (PDF, 50 pages)](effective-multitime-orbits-en.pdf) · [LaTeX source](main.tex) · [Sections](sections/) · [Bibliography](refs.bib)

## Arithmetic results used

Theorems 1.1–1.4 use **(V)**, the rational-point case on smooth projective varieties of [OpenAI's effective truncated Vojta inequality, Theorem A, revision 25d68c0](https://github.com/openai/math/blob/25d68c071b4859f800ddbe07a3d51f37830104d2/preprints/Vojtas-conjecture-and-strong-Bombieri-Lang-December-11-2026/build/main.tex#L223-L285). This includes a computable exceptional set and a height constant. Theorem 1.4 also uses **(G)**, the number-field case on the additive group times a semiabelian variety of [He and Jian's translated-endomorphism algorithm, Theorem 1.1, revision c0f7428](https://github.com/yyxxddjj/math-preprints/blob/c0f74282bab597f70b80b94dedcd06d6c263f617/2026-12-effective-dynamical-mordell-lang/sections/01-introduction.tex#L23-L25). Corollary 3.1 supplies the arithmetic premise of that theorem, and Corollary 3.2 gives the special case we use. [Section 3](sections/inputs.tex) gives the exact statements used. Neither preprint's proof has been independently verified here.

## Results

The input field is a finite extension of a rational function field over the rationals, with an exact presentation. Targets are arbitrary closed subvarieties given by equations. The algorithms compute all hitting times, including the finite exceptions. No running-time bound is claimed.

- **Theorem 1.1** treats rational maps of degree at least two on individual projective lines. With independent times the answer is a finite union of sets $a+\sum_j\mathbb N v_j$ with nonnegative directions of pairwise disjoint support. Any prescribed groups of times may be synchronized.
- **Theorem 1.2** separates nonspecial rational times from integer coefficients of given points on a semiabelian variety, including nonsplit extensions. Each output piece is a product of a time block and an integer lattice coset.
- **Theorem 1.3** treats commuting surjections of a product of projective lines and an abelian variety when the semigroup contains an int-amplified element and the linear parts on the abelian variety have diagonalizable differentials. It computes translates $a+(H\cap\mathbb N^s)$ in the formulation of [Ghioca, Tucker and Zieve, Question 1.6](https://websites.umich.edu/~zieve/papers/lines2.pdf#page=2). [Section 13](sections/end.tex) gives counterexamples to broader statements.
- **Theorem 1.4** treats a single arbitrary morphism of a product of smooth projective curves and an abelian variety. The output is a finite prefix and a periodic tail with explicit starting index and period. After the elementary reduction in [Section 12](sections/curves.tex), [Mishra’s Theorem 1.1](https://arxiv.org/pdf/2609.15121v1#page=3) would also imply the qualitative conclusion. The algorithm does not use that preprint as an input.

## Reading guide

The [technical overview](sections/overview.tex) describes the recursion. The [projective connection estimate](sections/escape.tex) and [binary certificate dichotomy](sections/binary.tex) are geometric. The proof of the latter follows [Goel's inverse-image strategy](https://hexagonmath.org/pdf/2612.03303v1) and includes the needed [inverse-tree argument](sections/tree.tex). The arithmetic descent uses [translation quotients](sections/groups.tex) and [closed one-forms](sections/forms.tex). The [specialization argument](sections/transfer.tex) verifies whole blocks over the original field using [local interpolation](sections/local.tex).

AI assistance included proof development, drafting, source checks and separate readings of the arguments. These checks are limited to the stated reductions and do not constitute formal verification or external peer review.

## Build

With a current TeX Live installation including pdfLaTeX, BibTeX, TikZ and latexmk, run from this directory

```sh
latexmk -pdf -jobname=effective-multitime-orbits-en main.tex
```
