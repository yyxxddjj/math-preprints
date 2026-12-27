# A Cycle Formula for Riemann–Roch in Synthetic Arithmetic Cohomology

**Kun He** · Renmin University of China · [hekun2023@ruc.edu.cn](mailto:hekun2023@ruc.edu.cn)

**Wenjie Jian** · Beijing Institute of Technology · [1120233310@bit.edu.cn](mailto:1120233310@bit.edu.cn)

[English preprint · 28 pages](2026-12-sac-graph-riemann-roch-en.pdf) · [LaTeX](main.tex) · [Sections](sections/) · [Bibliography](refs.bib) · [Checks](scripts/)

## The triangle

What is left after taking all unary differences of the Euler characteristic? On a triangle the unknown term is a constant in the three widths. For signed seams $p,q,r$ added on $12,23,13$, put $B(f,h)=E(f+h)-E(f)-E(h)$. In the arithmetic frame the answer is

$$
\chi=w_1w_2w_3-E(p)w_3-E(q)w_1-E(r)w_2-B(p*q,r).
$$

The last term pairs the convolution along the two-edge path with the closing seam. At unit energies and zero adjusted widths the possible values fill $[-2,2]$. On the four-edge graph $K_{2,2}$ the same variation of phase can change the middle cohomology length from zero to four while all four energies stay equal to one.

## Results and reading guide

- [Theorem 1.1](sections/01-introduction.tex) proves the cycle-cover formula for every finite nonempty set of axes in a frame on individual divisors with real widths. Singletons use full adjusted widths, pairs use negative energies, and each undirected long cycle contributes one negative cross term. The general normalization is the unit-rectangle length.
- [Proposition 4.1](sections/04-comparison.tex) compares two quotients at a common top twist. [Section 5](sections/05-interpolation.tex) uses positive interpolation to recover equality. Its last paragraph gives a shorter route for the triangle. [Section 3](sections/03-reduction.tex) and [Appendix A](sections/a-forest.tex) handle deletion and the forest cases with inactive axes.
- [Theorem 6.3](sections/06-stability.tex) proves real stability in the adjusted widths. The proof groups conjugate zeros and treats real and quaternionic central types separately.
- [Theorem 7.1 and Corollary 7.4](sections/07-rank.tex) express the middle length as a nonnegative sum over minors and give the block rank inequalities for nonvanishing when the normalization is positive and length is faithful. The rank condition can use an infinite spectrum.
- [Theorems 8.3 and 8.5](sections/08-extrema.tex) give sharp determinant and power-sum comparisons at fixed energies. Equality at orders $n-1$ and $n$ forces equality at every order for $n\ge2$.

The general formula computes an alternating sum of lengths. A zero Euler characteristic alone does not imply acyclicity. The cohomology results use degree concentration, and the deduction of object vanishing from length zero uses faithful length.

## Sources and scope

The paper uses the December 25, 2026 editions of two OpenAI Math Release preprints, pinned to commit [0364b3e06d1c](https://github.com/openai/math/commit/0364b3e06d1c3b91010358658966a9ae79491f15).

- [Synthetic arithmetic cohomology I. Construction and Riemann–Roch](https://github.com/openai/math/blob/0364b3e06d1c3b91010358658966a9ae79491f15/preprints/Synthetic-arithmetic-cohomology-I-Construction-and-Riemann-Roch-December-25-2026/paper.pdf) gives the frame axioms in Definition 11.7, the star formula in Theorem 13.1 and the forest formula in Theorem 13.17. Its discussion on pp. 10 and 111 leaves the cycle constant undetermined. The arithmetic frame has normalization one by Corollary 35.5 and the proof of Theorem 2.8.
- [Artin holomorphy and positive interpolation](https://github.com/openai/math/blob/0364b3e06d1c3b91010358658966a9ae79491f15/preprints/Artin-holomorphy-and-positive-interpolation-December-25-2026/paper.pdf) supplies the spectral and interpolation results used in Section 2 via Theorem 1.1 and Corollary 6.5.

The paper relates the finite expansion to Kassel–Lévy trace determinants and the rank formula to Schrijver's linking systems. The arithmetic identification is proved before these comparisons. See the [bibliography](refs.bib) for the editions used.

## Build and reproduce

Run the following commands from this directory with TeX Live 2025 or a compatible installation of pdfLaTeX, BibTeX and latexmk. Both figures are drawn in TikZ. The build produces the file main.pdf, distributed above under its descriptive name.

~~~sh
latexmk -pdf -halt-on-error -interaction=nonstopmode main.tex
~~~

The two Python programs use only the standard library with Python 3.10 or later. Keep assertions enabled.

~~~sh
python3 -B scripts/check_differences.py
python3 -B scripts/check_matrices.py
~~~

The first program tests the order of 36 group products and the mixed differences on 44 finite matrix examples with background edges. The second checks 512 binary matrices, 72 quaternionic block examples, three phases on the four-cycle, 90 determinant comparisons, 1,260 power sums and the equality criterion on 59,049 signed graphs with five vertices, allowing missing edges.

The optional [Lean file](scripts/GuardComparison.lean) uses only Init. It checks the subobject order and quotient-length comparison in Section 4.2, including the common forest and inactive images on both sides. With Lean 4.37.1 and elan, run

~~~sh
elan run leanprover/lean4:v4.37.1 lean scripts/GuardComparison.lean
~~~

## AI assistance and verification

OpenAI models, including Codex, assisted in proof development, source checking, writing and the finite tests. The manuscript received an AI-assisted self-review. The cited results were checked against their source statements and relevant arguments. The upstream preprints were not independently reproved in full. The scripts check local steps and finite algebraic identities. They neither compute arithmetic cohomology independently nor formalize the graph theorem. This manuscript has not undergone external peer review.
