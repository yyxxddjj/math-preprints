# Effective Periods and Exact Volume Degrees of Artin-Twisted Leading Coefficients

**Kun He** · Renmin University of China · [hekun2023@ruc.edu.cn](mailto:hekun2023@ruc.edu.cn)

**Wenjie Jian** · Beijing Institute of Technology · [1120233310@bit.edu.cn](mailto:1120233310@bit.edu.cn)

[English preprint, 23 pages](2026-12-artin-leading-periods-en.pdf) · [LaTeX](main.tex) · [Sections](sections/) · [Bibliography](refs.bib) · [Exact examples](verify.py)

## Main results

Let $A/K$ be an abelian variety, $L/K$ a finite Galois extension of number fields, and $\tau$ an actual complex representation of $G=\operatorname{Gal}(L/K)$ with rational-valued character. Put $m=\dim_{\mathbb C}\operatorname{Hom}_G(\tau,A(L)\otimes_{\mathbb Z}\mathbb C)$ and $h=[K:\mathbb Q]\dim A\dim\tau$. We include every finite Euler factor and omit the archimedean factors.

**[Theorem 1.1 and Corollary 1.2](sections/01-introduction.tex).** The first nonzero Taylor coefficient $Z_\tau=L^{(m)}(A/K,\tau,1)/m!$ is a positive effective Kontsevich–Zagier period. Its least semialgebraic volume dimension over the real algebraic numbers is $1+h+m$, attained by a compact set. For a nonzero polynomial value with real algebraic coefficients, the dimension of its absolute value is one plus the highest weight that survives evaluation, giving each input weight $h+m$.

**[The determinant](sections/03-determinant.tex).** A rational model may require several copies of $\tau$. Equations (3.2)–(3.5) correct the marked paths before forming a Schur complement for a single matrix coordinate. This gives a determinant of size $h+m$ for one copy, including the quaternion example in [Section 2](sections/02-reduction.tex).

**[Denominators](sections/05-quotients.tex) and [algebraic functions](sections/06-algebraic.tex).** Let $P$ be the effective period ring, $P^\ast=P[(2\pi i)^{-1}]$, $F=\operatorname{Frac}(P)$ and $k=\overline{\mathbb Q}$. For pairwise nonisogenous positive-rank simple factors over $\mathbb Q$, use the positive roots $u_j=Z_{B_j}^{1/d_j}$, where $d_j$ is the degree of the rational endomorphism division algebra over its center. We prove $P^\ast\cap k(u)=P\cap k(u)=k[u]$. For monomials in these coordinates, rational functions use the integral row lattice. With Rosati involutions split as transposes on each simple matrix factor, algebraic functions in $F$ use its saturation. Intersecting with either period ring retains only nonnegative exponents. Theorem 5.2 treats balanced quotients with additional coefficients, including the rank-zero constants recovered by relations between rows.

**[Applications](sections/07-applications.tex).** The untwisted degree is $1+[K:\mathbb Q]\dim A+\operatorname{rank} A(K)$. For a rational elliptic curve of rank $r$ this gives $r+2$. Theorem 7.1 combines the higher-rank elliptic coefficients with the two modular derivative families of [He and Jian, Definition 1.1](https://hexagonmath.org/pdf/2612.08421v1#page=4). The degree and intersection statements use the precise indexing restrictions there.

## Dependencies and limits

The arithmetic inputs include OpenAI's [number-field leading-coefficient theorem](https://github.com/openai/math/blob/0364b3e06d1c3b91010358658966a9ae79491f15/preprints/The-Birch-and-Swinnerton-Dyer-conjecture-for-abelian-varieties-over-number-fields-December-25-2026/paper.pdf) and [Artin twists, Theorem 6.1, §§6.2 and 10.2, and Corollary 14.4](https://github.com/openai/math/blob/0364b3e06d1c3b91010358658966a9ae79491f15/preprints/Artin-twists-and-the-equivariant-Birch-and-Swinnerton-Dyer-conjecture-December-25-2026/paper.pdf). The arithmetic roots, pure-period independence and the untwisted multiplicity rank formula are earlier results. The proofs also use [Goel, Theorem 5.2(4)](https://hexagonmath.org/pdf/2612.01785v1#page=20), [He and Jian on canonical heights](https://github.com/yyxxddjj/math-preprints/tree/97b11a8f3e055fe0512192cdcec41c9295f75ad5/2026-12-canonical-height-relations), and [twinheterodox, Proposition 2.1](https://hexagonmath.org/pdf/2612.01747v1#page=7). See [Geiger, §15](https://doi.org/10.5281/zenodo.25254738) for the earlier higher-rank elliptic implication. The relative argument in Section 7.1 still uses arithmetic comparison.

The period construction does not determine general individual complex phases. Negative exponents supported only on rank-zero factors require further analysis. The algebraic-function classification does not cover symplectic involutions or involutions interchanging matrix factors. Effectivity denotes membership in the period ring and gives no running-time bound for finding the arithmetic data.

## Reproduction

The PDF was built with TeX Live 2025, pdfLaTeX and BibTeX. A full installation includes the required packages. The following commands run from this directory. The environment variables fix the timestamp for comparisons on the same toolchain.

~~~sh
export SOURCE_DATE_EPOCH=1798358400 FORCE_SOURCE_DATE=1 TZ=UTC
latexmk -pdf -interaction=nonstopmode -halt-on-error main.tex
python3 verify.py
~~~

The build produces **main.pdf**. All illustrations are in the TeX source. The script requires only the Python 3.9+ standard library. It checks 216 rational block examples, 300 rank-one changes including singular parameters, the quaternion character identity and 640 exponent/modulus pairs. The corrected and uncorrected determinants differ in 141 of the block examples.

## AI use and verification

OpenAI Codex was used extensively for mathematical development, source checking, manuscript writing, self-review and finite computations. The cited preprints are external inputs. The finite tests do not certify the arithmetic or comparison theorems. This manuscript has no claimed independent referee review or formal verification.
