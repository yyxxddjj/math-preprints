# Mordell–Weil Rank Growth and Central Nonvanishing in Abelian Towers

**Kun He** · Renmin University of China · [hekun2023@ruc.edu.cn](mailto:hekun2023@ruc.edu.cn)

**Wenjie Jian** · Beijing Institute of Technology · [1120233310@bit.edu.cn](mailto:1120233310@bit.edu.cn)

Preprint · 28 December 2026

[Paper (55 pages)](2026-12-abelian-towers-growth-en.pdf) · [Main TeX file](main.tex) · [Bibliography](refs.bib) · [Source ZIP](2026-12-abelian-towers-growth-en-source.zip) · [Finite examples](verify.py)

## Main result

Let $E/\mathbf Q$ be an elliptic curve and $K$ an imaginary quadratic field. Write $\widetilde K$ for the compositum of the $\mathbf Z_p$-extensions of $K$ and $K^{\rm ac}$ for the anticyclotomic one. Suppose $p$ is odd and either good ordinary or split in $K$ and good. [Theorem 1.1](introduction.tex) gives one finite exceptional set for the entire character group of $\widetilde K/K$. Outside it, the central order of each twist equals its point multiplicity, which is zero off the anticyclotomic line and constant on it.

The constant is $(1-W(E/K))/2$ unless $E$ has CM by $K$, when it is $1-W(E/\mathbf Q)$. For every finite intermediate field $J$, the rank equals this constant times $[J\cap K^{\rm ac}:K]$ plus a uniformly bounded correction. At an ordinary prime above two the individual tower formula persists, but the full character support can include translated lines. [Section 8](imaginary.tex) gives the precise rule and an example.

## Reading guide

| Question | Result and proof |
|---|---|
| Why can only finitely many character orbits violate multiplicity one? | [The proof strategy](strategy.tex) combines [independent heights](heights.tex), [simultaneous specialization](incidence.tex), the [ordinary](ordinary.tex) or [split](local.tex) local argument and [the adjoint test](multiplicity.tex). |
| Which sign contains the norm line? | [Section 9](norms.tex) treats integral traces and ordinary heights. [Theorem 10.2](shadow.tex) gives the sign and separation of shadow lines. Theorem 10.4 gives the augmentation order for rank difference one with its additional hypotheses. |
| Can one count growing subextensions with positive coefficients? | [Section 11](support.tex) proves the minus-locus support formula in the stated range and gives a degree-twelve counterexample to [Mazur–Rubin Question 3.9](https://ems.press/content/book-chapter-files/27330#page=12). |
| How does one compute growth with real multiplication? | [Primitive functional equations](functional.tex) give [the component formula](growth.tex). [Theorem 14.3](signs.tex) uses a finite list of local signs in a fixed odd-prime direction. |
| What can go wrong under base change? | [Section 15](examples.tex) gives an example with $J_0(23)$ and eventual Selmer corank $2\cdot3^n+C$ at a real multiplication prime. It contradicts [Kundu–Lei Conjecture 1.1](https://doi.org/10.1017/S000497272510066X). Their Theorem 1.2 has additional assumptions that fail here. |
| Where do the points come from? | [Section 16](heegner.tex) gives rational spanning by Heegner traces outside a fixed layer under modularity and separation hypotheses. It also constructs fields with exactly $2^m$ growing directions, each of growth number $2^m$, for a fixed elliptic curve. |

## Inputs and scope

The multiplicity theorem uses [Price, Theorem 8.1](https://hexagonmath.org/pdf/2612.09802v1#page=16). The ordinary height arguments use [Fan–Wan, Proposition 11.3 and Lemma 13.1](https://hexagonmath.org/pdf/2612.01654v1#page=52). We use the [individual order theorem, Theorem 7.2](https://raw.githubusercontent.com/openai/math/0364b3e06d1c3b91010358658966a9ae79491f15/preprints/Artin-twists-and-the-equivariant-Birch-and-Swinnerton-Dyer-conjecture-December-25-2026/paper.pdf#page=32) and the [finiteness theorem, Theorem 1.1](https://raw.githubusercontent.com/openai/math/0364b3e06d1c3b91010358658966a9ae79491f15/preprints/Finiteness-of-Tate-Shafarevich-groups-of-abelian-varieties-over-number-fields-December-19-2026/paper.pdf) of OpenAI in the versions at commit `0364b3e06d1c3b91010358658966a9ae79491f15`. For arbitrary self-dual twists of elliptic curves and surfaces we use [He–Jian, Theorem 1.1](https://github.com/yyxxddjj/math-preprints/blob/5f99aefb56c5a609450c4d78a18ee6317aafc1d8/2026-12-artin-parity-surfaces/2026-12-artin-parity-surfaces-en.pdf). Section 15 includes a separate Selmer proof using earlier work.

The upper bound does not cover nonsplit supersingular primes in general. The exceptional set is finite without an effective conductor bound. The Heegner statement concerns rational spans after trace. The anticyclotomic $p$-adic BSD result concerns the order of vanishing in the specified range.

AI systems assisted extensively with the mathematical development, reference checks, writing and review. Separate AI readers examined sections and the assembled manuscript. The external results were checked for their statements and applicability. Their full proofs have not been independently reproduced. No human peer review or formal verification is claimed.

## Rebuilding

The ZIP contains the complete TeX and BibTeX inputs and the optional example program. All diagrams are drawn in TeX. In a clean directory containing the extracted files, a full TeX Live installation with `latexmk -pdf -halt-on-error main.tex` produces `main.pdf`. The posted PDF was built with TeX Live 2025 using pdfLaTeX and BibTeX. An equivalent sequence is pdfLaTeX, BibTeX on `main`, and two more pdfLaTeX passes, repeating if requested.

The optional command `python3 verify.py` uses only the standard library of Python 3.9 or later. It checks the elliptic curve data, the inert height residue, coefficients of the level 23 form, the unit determinant and six subspaces in the degree-twelve example, seven Gauss sum ratios and the multiquadratic sign counts through $m=4$. These finite checks do not verify an infinite-tower theorem.
