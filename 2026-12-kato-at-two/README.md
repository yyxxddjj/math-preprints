# Integral Refinements of Kato’s Cyclotomic Main Conjecture at 2

**Kun He** · Renmin University of China · [hekun2023@ruc.edu.cn](mailto:hekun2023@ruc.edu.cn)

**Wenjie Jian** · Beijing Institute of Technology · [1120233310@bit.edu.cn](mailto:1120233310@bit.edu.cn)

Preprint · 28 December 2026

[Read the paper](2026-12-kato-at-two-en.pdf) · [Main TeX file](main.tex) · [Bibliography](refs.bib) · [Source ZIP](2026-12-kato-at-two-en-source.zip) · [Finite checks](verify.py)

## The question at two

[Kato’s Conjecture 12.10, p. 224](https://www.numdam.org/article/AST_2004__295__117_0.pdf#page=109) excludes the prime above two. [OpenAI’s Theorem 17.3, p. 102](https://raw.githubusercontent.com/openai/math/0364b3e06d1c3b91010358658966a9ae79491f15/preprints/Artin-twists-and-the-equivariant-Birch-and-Swinnerton-Dyer-conjecture-December-25-2026/paper.pdf#page=102) gives a generator on each parity quotient for elliptic curves over the rationals. It asks whether the generators agree modulo two in a common integral trivialization.

For $R=\mathbb Z_2[[U]]$, the evaluations of $R[s]/(s^2-1)$ in $R\times R$ are exactly the pairs congruent modulo two. The units $1$ and $1+U$ illustrate why being a unit on each branch leaves a congruence to prove.

## Results

- [Theorem 1.1](sections/introduction.tex#L38-L52) gives a relative index formula for every stable lattice. The index is a quotient length on Kato’s canonical lattice, on all lattices when the residual representation is irreducible, and in two further cases. [Proposition 3.4](sections/lattices.tex) describes the remaining change-of-lattice obstruction.
- [Theorem 1.2](sections/introduction.tex#L65-L71) proves gluing when the field of a nonzero point of order two is cubic of signature $(1,1)$, has one dyadic prime and has odd class number. The family is closed under quadratic twists. Its lower density is **strictly greater than $3/125$** among rational isomorphism classes ordered by $\max(4|A|^3,27B^2)$ on the unique integral short equation without a simultaneous fourth and sixth power divisor.
- [Theorem 1.3](sections/introduction.tex#L90-L110) identifies the relative length with the fine Selmer $\mu$-invariant over the full cyclotomic tower. The [one-layer test](sections/selmer.tex) and [field criteria](sections/fields.tex) characterize primitivity on either branch. The universal equivalence with classical $\mu$-vanishing for cubic fields after adjoining $i$ leaves general vanishing open.
- [Theorem 1.4](sections/introduction.tex#L124-L140) obtains a basis of the full cyclotomic cohomology under stronger conditions at all bad primes. It gives a free rank-one module and fine Selmer vanishing in pro-$2$ extensions with the stated ramification. In extensions containing the cyclotomic tower, the prescribed Kato basis [lifts to a basis](sections/towers.tex). For $y^2=x^3-6x-6$ this includes $\mathbb Q(\mu_{2^\infty},3^{1/2^\infty})$. This does not provide a canonical noncommutative zeta element or prove a noncommutative main conjecture.

The [counting proof](sections/density.tex) applies to the gluing family. The stronger basis theorem has additional hypotheses at the odd primes of the support. Gluing for all curves remains open in this work.

## Sources and review

The [integral comparison](sections/comparison.tex) uses the December 25, 2026 versions of OpenAI’s [paper V, §17](https://raw.githubusercontent.com/openai/math/0364b3e06d1c3b91010358658966a9ae79491f15/preprints/The-strong-Birch-and-Swinnerton-Dyer-conjecture-for-elliptic-curves-over-Q-December-25-2026/paper.pdf#page=132) and [paper VIII, §17](https://raw.githubusercontent.com/openai/math/0364b3e06d1c3b91010358658966a9ae79491f15/preprints/Artin-twists-and-the-equivariant-Birch-and-Swinnerton-Dyer-conjecture-December-25-2026/paper.pdf#page=101) at commit `0364b3e06d1c3b91010358658966a9ae79491f15`. The class group comparison is related to [Burungale–Tian, Appendix A](https://arxiv.org/pdf/2611.11566v2#page=85). The count uses [Bhargava–Hanke–Shankar, Theorem 7(b)](https://arxiv.org/pdf/2010.15744v1#page=5) for marked cubic fields ordered by height. We treat the local trace slices explicitly, as in [Le, §2.2](https://hexagonmath.org/pdf/2612.06835v2#page=5).

AI systems were used extensively in the mathematical development, literature checks, drafting, computation and review. Separate AI readers checked individual sections and the combined paper. We checked the statements and applications of the cited results without independently reproducing their full proofs. The manuscript has not undergone external peer review or formal verification.

## Rebuilding

The source archive contains all LaTeX and BibTeX inputs and the optional Python check. In an extracted directory with a full TeX Live installation, `latexmk -pdf -halt-on-error main.tex` produces `main.pdf`. The posted build uses TeX Live 2025. An equivalent sequence is pdfLaTeX, BibTeX on `main`, then pdfLaTeX twice, with another pass if requested for references.

Run `python3 verify.py` with Python 3.9 or later. Only the standard library is used. It checks the finite norm and point calculations, height transformations, small-prime measures and two rational certificates for the strict density bound. The mathematical arguments in the paper establish the class group, cohomological and asymptotic assertions.
