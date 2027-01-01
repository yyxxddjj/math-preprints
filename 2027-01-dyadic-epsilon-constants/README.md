# The local–global principle for equivariant epsilon constants at the prime two

**Kun He** (Renmin University of China, hekun2023@ruc.edu.cn) and **Wenjie Jian** (Beijing Institute of Technology, 1120233310@bit.edu.cn)

[Read the paper](dyadic-epsilon-constants-en.pdf) · [Source archive](dyadic-epsilon-constants-en-source.zip) · [LaTeX source](main.tex) · [Bibliography](refs.bib)

Breuning’s sum formula expresses the global class at a prime $p$ in terms of induced local classes. Theorem 1.1 proves the converse vanishing implication at two and gives a smaller set of global tests at every prime. Both fields may be taken totally real. The base must have a unique place above $p$, and the Galois group is a direct product of a $p$-group with a cyclic group of order prime to $p$.

Theorem 1.3 gives an injectivity criterion for induction on relative $K$-groups. Proposition 2.1 constructs global extensions satisfying it. Corollary 2.3 recovers an individual class from finitely many sums. Corollary 3.3 gives a direct application to finite abelian extensions of $\mathbf Q_p$ and their intermediate fields.

## Scope

The equivalence is independent of any general leading term theorem. Corollary 2.4 states the exact global equality that suffices to deduce universal local vanishing. [Our companion preprint, Theorem 1.1 and Corollary 5.1](https://github.com/yyxxddjj/math-preprints/blob/11f0d0289f1bb1a27cde8d643a80c5962d8c4031/2027-01-artin-leading-terms/artin-leading-terms-en.pdf) supplies the global input for every finite Galois extension of number fields. Applying the converse gives Breuning’s local conjecture at every prime in Corollary 2.5. The abelian application uses a published global result.

The argument concerns Breuning’s finite-level invariant. The all-primes application relies on the signed Artin orientation and the Leopoldt theorem used in the companion preprint.

## Build

Run the following in a fresh directory containing `main.tex` and `refs.bib`.

```sh
latexmk -pdf -interaction=nonstopmode -halt-on-error main.tex
```

The output is `main.pdf`. The distributed copy is named `dyadic-epsilon-constants-en.pdf`. The build uses pdfLaTeX and BibTeX with the standard `alpha` style. A full TeX Live 2025 installation includes the required packages, including Latin Modern, AMS-LaTeX, microtype, needspace, tikz-cd, hyperref, cleveref and thmtools. The diagram is drawn in TeX. Building requires no network access.

## Mathematical inputs

- The global sum and the local class are used in the formulations of [Bley–Debeerst, Theorem 19](https://arxiv.org/pdf/1107.2745v2#page=12) and [Johnston–Nickel, Theorem 5.1 and (5.1)](https://arxiv.org/pdf/1210.8298v5#page=19). Section 6 verifies the exact subgroup restriction formula.
- For the exceptional case of Grunwald–Wang we use [Conrad, Appendix A](https://math.stanford.edu/~conrad/papers/locchar.pdf#page=31). The abelian example uses [Breuning–Burns, Corollary 1.3](https://ftp.gwdg.de/pub/EMIS/journals/DMJDMV/vol-suslin/breuning_burns.pdf#page=2) and [their functional equation comparison](https://doi.org/10.1112/S0010437X07002874).
- The key integral logarithm is [Chinburg–Pappas–Taylor, Theorem 3.16](https://arxiv.org/pdf/0904.2563v1#page=19).
- The reduction to arbitrary finite groups uses [OpenAI, *Signed special values of Artin L-functions*, §7, especially Theorem 7.7](https://github.com/openai/math/blob/a2bbc6fd79ca59f967fa6599169d1e688ca75185/preprints/The-arithmetic-tensor-curve-December-30-2026/XV.A/paper.pdf), preprint dated December 30, 2026. This is the finite group ring argument on pp. 34–38. The arithmetic orientation theorem from that work is not an input to Theorem 1.1.

## Status

Research preprint. AI systems were used for proof development, literature searches, writing and separate reviews. No independent human peer review or formal verification is claimed.
