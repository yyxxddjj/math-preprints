# Oda’s Period Ratios for Modular Elliptic Curves

**Kun He** · Renmin University of China · [hekun2023@ruc.edu.cn](mailto:hekun2023@ruc.edu.cn)<br>
**Wenjie Jian** · Beijing Institute of Technology · [1120233310@bit.edu.cn](mailto:1120233310@bit.edu.cn)

Preprint · 29 December 2026 · 28 pages

[PDF](2026-12-oda-periods-en.pdf) · [LaTeX](main.tex) · [Bibliography](refs.bib) · [Source ZIP](2026-12-oda-periods-en-source.zip) · [Finite checks](verify.py)

## The question

For a modular elliptic curve over a number field, can one recover its complex torus at a single real embedding from automorphic cohomology? The other archimedean places also contribute to the periods. Changing just one real sign isolates the desired factor.

## Results

- [Theorem 1.1](sections/introduction.tex) proves the rational period ratio in [Guitart–Molina, Conjecture 1.5](https://arxiv.org/pdf/2507.05021v2#page=3). The comparison holds in both extremal cohomological degrees for every real place at which the quaternion algebra splits and every choice of the other real signs. It includes square conductors. When the transfer has no Eichler new line, [Section 2.2](sections/comparison.tex) defines the ratio on the finite representation and checks agreement on a new line whenever one exists.
- [Theorem 1.2](sections/introduction.tex) proves [Fornea, Conjecture 5.5](https://par.nsf.gov/servlets/purl/10529363#page=16) for the newform summand of a compact quaternionic quotient in his setting. The rational plectic Hodge isomorphism intertwines every partial conjugation. At higher Eichler level the full good-Hecke summand carries the actual oldform multiplicity.
- [Corollary 1.3 and Section 7](sections/applications.tex) give the lattice and complex isogeny of [Darmon–Rotger–Zhao, Conjecture 2.1](https://www.math.mcgill.ca/~darmon/pub/Articles/Research/50.Rotger-Zhao/DRZ-bis.pdf#page=6) and the scaled lattice inclusion of [Guitart–Masdeu, Conjecture 2.2](https://arxiv.org/pdf/1204.6680v2#page=7), with their level and class-number hypotheses.

The paper does not establish an algebraic correspondence as in Oda–Hamahata, a common model over the base field as in Fornea’s Conjecture 5.6, or algebraicity of Darmon points.

## Reading guide

| Pages | Argument |
|---|---|
| 1–8 | [The results](sections/introduction.tex), [rational structures, conjugation and duality](sections/comparison.tex) |
| 8–14 | [Cyclotomic norms](sections/norms.tex) and [one rational relative class for all conjugates](sections/symbols.tex) |
| 14–20 | [Two quadratic twists](sections/twists.tex) and [Waldspurger’s formula with a common rational vector](sections/toric.tex) |
| 20–24 | [Plectic types and period lattices](sections/applications.tex), [further questions and AI disclosure](sections/conclusion.tex) |
| 24–28 | [Boundary cohomology](sections/boundary.tex), [the discriminant 509 example](sections/example.tex) and references |

## Inputs and verification

The arithmetic inputs include two OpenAI preprints of 25 December 2026, pinned to commit [0364b3e0](https://github.com/openai/math/commit/0364b3e06d1c3b91010358658966a9ae79491f15).

- [The Birch and Swinnerton-Dyer conjecture for abelian varieties over number fields, Theorem 1.1](https://raw.githubusercontent.com/openai/math/0364b3e06d1c3b91010358658966a9ae79491f15/preprints/The-Birch-and-Swinnerton-Dyer-conjecture-for-abelian-varieties-over-number-fields-December-25-2026/paper.pdf#page=1) gives the order and leading term over the fields used in the comparison.
- [Artin twists and the equivariant Birch and Swinnerton-Dyer conjecture, Theorem 14.1](https://raw.githubusercontent.com/openai/math/0364b3e06d1c3b91010358658966a9ae79491f15/preprints/Artin-twists-and-the-equivariant-Birch-and-Swinnerton-Dyer-conjecture-December-25-2026/paper.pdf#page=83) supplies simultaneous nonvanishing in the split case. The same paper supplies Theorem 1.1 on Artin twists and Lemma 10.5 on Tamagawa numbers.

AI systems contributed substantially to the mathematical arguments, literature checks, drafting and review. The manuscript cites the preprint theorems without reproducing their proofs. The calculations in the accompanying program are finite illustrations. No independent human peer review or formal verification is claimed.

## Rebuilding the paper

The [source archive](2026-12-oda-periods-en-source.zip) contains the TeX files, bibliography, this README and the Python checks. With a standard TeX Live installation, run the following from the directory containing `main.tex`.

```sh
latexmk -pdf -interaction=nonstopmode -halt-on-error main.tex
```

The output is `main.pdf`. The distributed PDF has been renamed for the repository. The source archive is self-contained for compilation and excludes the PDF.

The optional checks use only the Python 3.9+ standard library.

```sh
python3 verify.py
```

They check 168 residue-degree examples, 85,680 root-number assignments, 8,130 local identities and the discriminant and traces of the curve over the real quadratic field of discriminant 509. They make no numerical claim about the non-effective threshold in Theorem 14.1.
