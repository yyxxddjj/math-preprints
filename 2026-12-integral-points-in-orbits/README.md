# Integral Points in Orbits and Invariant Boundaries on Surfaces

**Kun He** · Renmin University of China · [hekun2023@ruc.edu.cn](mailto:hekun2023@ruc.edu.cn)

**Wenjie Jian** · Beijing Institute of Technology · [1120233310@bit.edu.cn](mailto:1120233310@bit.edu.cn)

[English preprint (PDF, 47 pages)](integral-points-in-orbits-en.pdf) · [LaTeX source](main.tex) · [Sections](sections/) · [Bibliography](refs.bib)

## Questions and results

Given a surjective endomorphism $f$ and a nonzero effective divisor $D$ over a number field, we study integral points relative to $D$ occurring on one forward orbit. In projective space the algebraic degree is at least two. The statements use different assumptions and give different outputs.

- **Density on a fixed orbit.** Assuming weak Lang–Vojta, [Theorem 1.1](sections/projective.tex) answers [Levin and Yasufuku's Question 8](https://arxiv.org/pdf/1604.00920v1#page=5) in projective space. Dense integral hits force each geometric boundary component to contain a nonempty irreducible subvariety totally invariant under some iterate. This is a necessary condition.
- **Blocks and intervals.** Without a height conjecture, [Theorem 1.2](sections/blocks.tex) gives a computable length beyond which integral blocks have finitely many starts on a dense orbit if the inverse layers have infinitely many distinct primes in total. The length depends only on the dimension and the two degrees. The count bound and [interval threshold](sections/windows.tex) also use the enlarged set of places. If, in addition, the boundary is forward periodic, its period and the explicit integrality data give a computable upper bound on every hit index on the dense orbit. These results address [Huang and Xie's Questions 5.1 and 5.2](https://arxiv.org/pdf/2612.23912v1#page=10) with exceptionality interpreted up to iteration.
- **Existence on surfaces.** For a smooth projective geometrically integral surface with an int-amplified endomorphism, [Theorem 1.4](sections/introduction.tex) characterizes existence after choosing a finite extension, a point and one finite set of places. Under the arithmetic input below, dense hits are possible exactly when the support of $D$ lies in a totally invariant curve. In that case there is a dense orbit integral at every step, unconditionally. The geometric criterion is equivalent to Campana specialness of every inverse-layer complement. The polarized case needs only weak Lang–Vojta for the qualitative arithmetic classification.
- **Sparse plane test.** [Theorem 1.5](sections/plane.tex) gives an exact deterministic polynomial-time bit algorithm for the geometric condition on promised morphisms. It allows binary exponents, signed integers, rationals and explicitly represented number fields. Under weak Lang–Vojta for surfaces this decides the existence question in the plane. The [depth bound](sections/depth.tex) concerns a predecessor of an integral point.

## Conditional inputs and limits

The effective exceptional sets, the [bounded-degree proximity theorem](sections/projective.tex) and the general int-amplified arithmetic implication assume the relevant cases of [OpenAI's proposed effective truncated Vojta inequality, Theorem A, revision 25d68c0](https://github.com/openai/math/blob/25d68c071b4859f800ddbe07a3d51f37830104d2/preprints/Vojtas-conjecture-and-strong-Bombieri-Lang-December-11-2026/build/main.tex#L223-L285). [Section 3](sections/arithmetic.tex) specifies the discriminant, truncated contact term, height presentations and computable outputs. Only [Appendix C](sections/pencil.tex) assumes [Luo and Meng's Theorem 4.2 and Corollary 4.5](https://arxiv.org/abs/2608.02114v1) on divisorial eigenvaluations and equivariant extraction. It treats the second exceptional set in the complex projective plane. [Appendix D](sections/congruence.tex) gives a separate elementary construction of dense integral sets without an orbit requirement.

Confinement to a proper closed set alone gives no bound on the number or indices of visits. [Corollary 11.3](sections/decision.tex) explains how an additional dynamical Mordell–Lang hypothesis yields finiteness, how a complete algorithm for visits to that closed set yields a finite candidate list including the prefix, and when an exact list can be filtered. No general algorithm for recognizing dense initial points is asserted.

AI assistance included proof development, drafting, source checks, separate section reviews and review of the assembled manuscript. The proposed external inputs have not been independently proved here. The manuscript has not undergone formal verification or journal peer review.

## Build

With pdfLaTeX, BibTeX, TikZ and latexmk installed, run from this directory

```sh
latexmk -pdf -jobname=integral-points-in-orbits-en main.tex
```
