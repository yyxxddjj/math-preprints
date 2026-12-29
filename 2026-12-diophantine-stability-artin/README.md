# Diophantine Stability and Simultaneous Nonvanishing of Artin Twists

**Kun He** · Renmin University of China · [hekun2023@ruc.edu.cn](mailto:hekun2023@ruc.edu.cn)<br>
**Wenjie Jian** · Beijing Institute of Technology · [1120233310@bit.edu.cn](mailto:1120233310@bit.edu.cn)

Preprint · 29 December 2026 · 40 pages

[English PDF](2026-12-diophantine-stability-artin-en.pdf) · [LaTeX](main.tex) · [References](refs.bib) · [Source ZIP](2026-12-diophantine-stability-artin-en-source.zip) · [Finite checks](verify.py) · [Expected output](checks.json)

## Main results

Fix a number field $K$ and finitely many abelian varieties $A_i/K$ of arbitrary rank. [Theorem 1.1](introduction.tex) gives one bound depending only on this list and $K$. For each nontrivial finite abelian group $G$ supported on primes above the bound and each finite set of places, there are infinitely many successively linearly disjoint $G$-extensions $M/K$ split at these places with

$$
A_i(M)=A_i(K), \qquad L(A_i/K,\chi,1)\ne 0
\quad (1\ne\chi\in\widehat G).
$$

[Theorems 1.2 and 1.3](introduction.tex) give two nonabelian versions.

- Over a fixed Galois extension $F/K$ of odd degree we can add any abelian $p$-group $P$ with any prescribed action of $\mathrm{Gal}(F/K)$, for $p$ sufficiently large in terms of the fixed data including $F$. The point groups stay equal to $A_i(F)$. Every irreducible complex representation nontrivial on $P$ gives nonvanishing.
- Starting at $K$, the same bound works for any finite sequence of semidirect products by abelian primary groups at **distinct** sufficiently large primes. The point groups stay equal to $A_i(K)$ and every nontrivial irreducible Artin twist has nonzero central value.

The theorems allow compatible unramified Frobenius prescriptions at the good places specified in their statements. They address [Mazur–Rubin, Remarks 1.4 and 10.4](https://arxiv.org/pdf/1503.04642v3). Their [Question 1.11](https://arxiv.org/pdf/1503.04642v3#page=4) asks for stability in every sufficiently large prime-degree cyclic extension outside the dihedral type. That universal assertion remains open here.

## Reading guide

| Topic | Where to look |
|---|---|
| How to handle many cyclic quotients at once | [Proof overview](strategy.tex), [uniform residual data](arithmetic.tex), [two local Kummer conditions](local.tex) and [separation, especially Example 5.3](separation.tex) |
| Changing the lifting obstructions and recovering all points | [Equivariant realization](realization.tex), [the obstruction forms](obstruction.tex) and [the main proofs and the residual-image criterion](assembly.tex) |
| One ramified prime, a prescribed tower height and vanishing of the $p$-primary Tate–Shafarevich groups at every layer | [Theorem 9.1](cyclic.tex) |
| Discriminant and conductor bounds, including exact-order characters when only one prime factor is large | [Theorems 10.3, 10.4 and 10.6](counting.tex) |
| A field with prescribed finite primary factors, finite local degrees place by place, the Northcott property and finite generation over finite extensions of all subfields | [Theorem 11.1](infinite.tex) |
| A quadratic quotient with $E/K$ and $\mathrm{End}_F(E)=\mathbb Z$ | [Theorem 12.1](dihedral.tex) attains rank $r+(r\bmod 2)(\#P^--1)$ for $r=\mathrm{rank}\,E(F)$ and negative part $P^-$. [Theorem 12.2](dihedral.tex) counts the pure inversion case for non-CM curves. |
| Ring class derivatives | [Corollary 13.1 and Theorem 13.3](ring.tex) treat fixed order with varying conductor and joint algebraic independence of the nonzero derivatives over the period field $\mathcal F_0$ for a fixed non-CM curve over $\mathbb Q$. Every bad prime must split. The independence statement uses primitive characters of order greater than two and conductor prime to the curve conductor, up to inversion. |

The counting results are lower bounds for field isomorphism classes or primitive characters as specified. They do not assert that the counted fields are mutually disjoint. The quadratic case can force growth. We do not include arbitrary nonabelian $p$-groups.

## Inputs and verification

The following public OpenAI preprints are cited in the versions at [commit 0364b3e0](https://github.com/openai/math/commit/0364b3e06d1c3b91010358658966a9ae79491f15).

- [Finiteness, Theorem 1.1](https://raw.githubusercontent.com/openai/math/0364b3e06d1c3b91010358658966a9ae79491f15/preprints/Finiteness-of-Tate-Shafarevich-groups-of-abelian-varieties-over-number-fields-December-19-2026/paper.pdf) is used for the old Selmer pairing and the parity argument.
- [Artin twists, Theorem 7.2](https://raw.githubusercontent.com/openai/math/0364b3e06d1c3b91010358658966a9ae79491f15/preprints/Artin-twists-and-the-equivariant-Birch-and-Swinnerton-Dyer-conjecture-December-25-2026/paper.pdf#page=32) identifies each central order with a point multiplicity. [Theorem 14.1 and its proof](https://raw.githubusercontent.com/openai/math/0364b3e06d1c3b91010358658966a9ae79491f15/preprints/Artin-twists-and-the-equivariant-Birch-and-Swinnerton-Dyer-conjecture-December-25-2026/paper.pdf#page=83) give the earlier common prime-conductor result and a residual Frobenius estimate.
- [The Birch and Swinnerton-Dyer conjecture, Theorem 1.1](https://raw.githubusercontent.com/openai/math/0364b3e06d1c3b91010358658966a9ae79491f15/preprints/The-Birch-and-Swinnerton-Dyer-conjecture-for-abelian-varieties-over-number-fields-December-25-2026/paper.pdf) gives the untwisted rank formula used for the Heegner sign.

Other inputs include [Mazur–Rubin, Proposition 6.3](https://arxiv.org/pdf/math/0512085v2#page=13), [Cai–Shu–Tian, Theorem 1.1](https://msp.org/ant/2014/8-10/ant-v8-n10-p05-p.pdf#page=5) and [He–Jian on canonical heights, Theorem 1.1](https://raw.githubusercontent.com/yyxxddjj/math-preprints/97b11a8f3e055fe0512192cdcec41c9295f75ad5/2026-12-canonical-height-relations/2026-12-canonical-height-relations-en.pdf#page=5). See also the earlier papers on [given abelian towers](https://github.com/yyxxddjj/math-preprints/tree/b8d559ffbf7513c6b9731d56a40901c33ccb5968/2026-12-abelian-towers-growth) and [central derivatives for maximal orders](https://hexagonmath.org/pdf/2612.08421v1#page=4).

OpenAI models contributed to proof development, literature comparison, writing and review. A separate AI writing session read and checked the source arguments and self-reviewed the merged paper. The external results were checked for version, statement and applicability. The review did not reprove every input or replay formalizations. This manuscript has not received independent human peer review or formal verification.

## Rebuilding

The [build script](build.sh) needs a POSIX shell, Python 3.9 or later, and a full TeX installation with pdfLaTeX, BibTeX and latexmk. The release was built with TeX Live 2025. From the extracted source directory run

~~~sh
sh build.sh
~~~

This builds the named PDF in a fresh temporary directory and compares the examples with the recorded JSON. The repository provides the finished PDF and ZIP separately. To compile only the typeset paper or run just the examples, use

~~~sh
latexmk -pdf -halt-on-error main.tex
python3 verify.py
~~~

The standard-library program tests 2,100 compressed block systems, 192 three-group paths, seven abelian groups, the 871 hyperplanes for a nonabelian order-21 action over the field of 29 elements, stabilizer weights, parity, local lifting coefficients and eight pairs of determinant fibers. These are finite illustrations. They do not construct arithmetic primes or verify the external theorems.
