# The Parity Conjecture for Elliptic Curves and Abelian Surfaces over Number Fields

**Kun He** · Renmin University of China · [hekun2023@ruc.edu.cn](mailto:hekun2023@ruc.edu.cn)

**Wenjie Jian** · Beijing Institute of Technology · [1120233310@bit.edu.cn](mailto:1120233310@bit.edu.cn)

Preprint · 28 December 2026

[Read the paper](2026-12-artin-parity-surfaces-en.pdf) · [Main TeX file](main.tex) · [Bibliography](refs.bib) · [Source ZIP](2026-12-artin-parity-surfaces-en-source.zip) · [Finite checks](verify.py)

## Result

Let $A/F$ be an elliptic curve or an abelian surface over a number field, let $N/F$ be a finite Galois extension with group $G$, and let $\tau$ be a self-dual complex representation of $G$. [Theorem 1.1](sections/introduction.tex) gives

$$
(-1)^{\dim_{\mathbf C}\operatorname{Hom}_G(\tau,A(N)\otimes\mathbf C)}
= W(A/F,\tau).
$$

The same exponent is the multiplicity in the rational dual of the $q^\infty$-Selmer group for every prime $q$ and the order at $s=1$ of the Artin twist. The result allows arbitrary polarization type and wild ramification. A complete functional equation for all these twists over arbitrary number fields is outside its scope.

## Reading guide

- [Section 1](sections/introduction.tex) treats the dihedral group of order 42. [Section 2](sections/descent.tex) proves the main theorem from three propositions and gives the descent that keeps a representation as coefficient.
- [Section 3](sections/auxiliary.tex) specifies the analytic inputs and constructs the auxiliary fields. [Section 4](sections/local.tex) transports Kummer images and [Section 5](sections/moduli.tex) constructs complete polarized families through specified objects.
- [Section 6](sections/odd.tex) removes odd primary parts of a rotation character. [Section 7](sections/regulators.tex) treats dihedral groups of power-of-two order. [Section 8](sections/transfer.tex) transfers parity from totally real points using two Cassels–Tate pairings.
- [Section 9](sections/principal.tex) gives a separate proof for principally polarized surfaces, including the Richelot identity of Dokchitser and Maistret and the local regulator formula. [Section 10](sections/consequences.tex) treats arbitrary residually isometric orthogonal twists at odd primes.
- [Section 11](sections/symmetric.tex) proves a rank bound of $2^{n-1}$ in $S_n$-extensions of the rationals for $n\ge7$, assuming root number $-1$ and coprimality of the conductor and field discriminant.

## Mathematical inputs and review

The manuscript uses three OpenAI preprints at commit `0364b3e06d1c3b91010358658966a9ae79491f15`. These are the [finiteness theorem, Theorem 1.1](https://raw.githubusercontent.com/openai/math/0364b3e06d1c3b91010358658966a9ae79491f15/preprints/Finiteness-of-Tate-Shafarevich-groups-of-abelian-varieties-over-number-fields-December-19-2026/paper.pdf) with its [December 25 correction](https://raw.githubusercontent.com/openai/math/0364b3e06d1c3b91010358658966a9ae79491f15/preprints/Finiteness-of-Tate-Shafarevich-groups-of-abelian-varieties-over-number-fields-December-19-2026/README.md), the [leading coefficient formula, Theorem 1.1](https://raw.githubusercontent.com/openai/math/0364b3e06d1c3b91010358658966a9ae79491f15/preprints/The-Birch-and-Swinnerton-Dyer-conjecture-for-abelian-varieties-over-number-fields-December-25-2026/paper.pdf) and the [individual order theorem, Theorem 7.2](https://raw.githubusercontent.com/openai/math/0364b3e06d1c3b91010358658966a9ae79491f15/preprints/Artin-twists-and-the-equivariant-Birch-and-Swinnerton-Dyer-conjecture-December-25-2026/paper.pdf#page=32). The auxiliary functional equations use [Goel, version 2, Theorems A and C and equations (5.4)–(5.5)](https://hexagonmath.org/pdf/2612.03309v2) and are compared with [Boxer–Calegari–Gee–Pilloni, Theorem 9.3.1](https://arxiv.org/pdf/1812.09269v3#page=258).

AI systems were used extensively in the mathematical development, literature checks, drafting and review. Separate AI readers examined individual sections and the assembled manuscript. The cited results were checked for their statements and applicability. Their full proofs were not independently reproduced. No external peer review or formal verification is claimed.

## Rebuilding

The source archive contains all TeX and BibTeX inputs and the optional verification program. All figures are drawn in TeX. With a full TeX Live distribution, run `latexmk -pdf -halt-on-error main.tex` in the source directory. This produces `main.pdf`. An equivalent sequence is pdfLaTeX, BibTeX on `main`, and two further pdfLaTeX passes, repeating if requested for cross-references. The posted build uses TeX Live 2025.

The optional command `python3 verify.py` uses Python 3.9 or later with the standard library only. It checks the restrictions of the dihedral relations using fixed-point counts for all 536 subgroups in the first seven cases, including 247 noncyclic subgroups. It cross-checks hook dimensions by branching for all partitions in degrees 7 through 20 and tests the displayed bounds through degree 256. These finite checks do not verify the arithmetic theorems.
