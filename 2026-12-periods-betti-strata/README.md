# Period Specialization, Hodge-Generic Points, and Betti Strata

**Kun He** · Renmin University of China · [hekun2023@ruc.edu.cn](mailto:hekun2023@ruc.edu.cn)

**Wenjie Jian** · Beijing Institute of Technology · [1120233310@bit.edu.cn](mailto:1120233310@bit.edu.cn)

[English preprint · 33 pages](periods-betti-strata-en.pdf) · [LaTeX](main.tex) · [Sections](sections/) · [Bibliography](refs.bib)

## Abstract

Consider the equations of a multivalued period matrix in a smooth projective family over a number field. At an algebraic point the $\overline{\mathbb Q}$-Zariski closure of one value equals its component of the specialized graph closure precisely when the point is Hodge generic. The $\overline{\mathbb Q}$-Zariski closure of all continuations equals the entire fiber even at exceptional algebraic points. We bound the degree of a polynomial over the residue field detecting any exception and give exact algorithms for deciding genericity and finding points. A separate monodromy calculation proves descent of the Betti strata of geometric normal functions and gives a finite computation from the filtered connection.

## Results

- **[Theorems 1.1 and 1.2](sections/introduction.tex)** answer [Baldi, Binyamini and Urbanik, Conjectures 2.4 and 2.5](https://arxiv.org/pdf/2606.08882v3#page=9) for a chosen value. For cohomological degree $j>0$ and rank $n>0$, put $b=\max(1,\lfloor n/2\rfloor)$. Every exceptional algebraic point admits a homogeneous relation of degree at most $\max(4,\lfloor b^{b/2}j^{b-1}\rfloor)$ over the field of the point in the given frame. Its restriction is nonzero on every component. The [determinant estimate](sections/alternative.tex) refines the tensor length calculation in [Pineda Montoya, Theorem 6.2](https://hexagonmath.org/pdf/2612.03735v1#page=18). The [Legendre example](sections/periods.tex) shows how the coefficient field can affect the least possible degree.
- **[Theorem 1.3](sections/introduction.tex)** answers the [certification question preceding Theorem 1.5](https://arxiv.org/pdf/2606.08882v3#page=4). For quasi-projective families the [algorithm](sections/points.tex) first finds a good dense open, and for smooth projective families it works on the entire smooth base. In a prescribed nonempty relatively open semialgebraic set given over the real algebraic numbers it finds a certified point. For a degree-$D$ rational projection, the field degree over the ground field is at most $2D$, or $D$ at a nonreal embedding. [Appendix B](sections/cohomology.tex) gives the reduction for singular fibers.
- **[Theorems 1.4 and 1.5](sections/introduction.tex)** prove [Gao and Zhang, Conjecture 7.1](https://arxiv.org/pdf/2601.11805v2#page=22) with the family, polarization and cycles over a common number field. The conclusions apply to the whole reduced Betti locus for each threshold, and to the degeneracy loci under the finite-fiber assumption of their Section 6. Individual geometric components can be conjugate. The [leaf calculation](sections/leaves.tex) and [descent proof](sections/descent.tex) also cover singular bases with the stated local data. The equations algorithm starts from algebraic filtered connections and extension maps.
- **[Section 7](sections/boundaries.tex)** gives a blowup example for the dimension addition in Gao and Zhang v2, corrects the extrema in Theorems 4.2 and 6.4, and gives counterexamples concerning torsion at algebraic points and descent when only the underlying family is fixed over the field.

## Sources and verification

The [arithmetic inputs](sections/monodromy.tex) include [Goel's point orbit and period-relation algorithms](https://hexagonmath.org/pdf/2612.01785v1), based on [OpenAI's finite-precision comparison, Theorem 7.6](https://github.com/openai/math/blob/25d68c071b4859f800ddbe07a3d51f37830104d2/preprints/Effective-Zilber-Pink-for-mixed-Shimura-varieties-December-11-2026/build/main.tex#L2831-L2865). The explicit degree guarantee for search uses [Goel's dyadic theorem](https://hexagonmath.org/pdf/2612.04102v1#page=2). The Betti results use [mixed Ax–Schanuel](https://arxiv.org/pdf/2101.10938v3#page=2), fixed parts and geometric étale comparison, independently of arithmetic tensor geometry.

AI systems including OpenAI Codex contributed to developing arguments, checking sources, drafting and reviewing the manuscript. Separate AI readers examined the sections and the full paper. Checks of external preprints focused on their statements, hypotheses and relevant derivations. The underlying comparison theory was not independently reproved. The algorithms are theoretical, with termination arguments and no claim of practical running time. The work has no independent human peer review or end-to-end formal verification.

## Rebuild

From this directory, with TeX Live, pdfLaTeX, BibTeX and latexmk, run

```sh
latexmk -pdf -halt-on-error main.tex
```

This produces `main.pdf`, distributed here as `periods-betti-strata-en.pdf`. The diagram is drawn in TikZ. All section files and the bibliography are included.
