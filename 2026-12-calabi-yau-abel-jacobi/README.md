# Abel–Jacobi Orbits and Griffiths Groups on Fixed Threefolds with Trivial Canonical Bundle

**Kun He** · Renmin University of China · [hekun2023@ruc.edu.cn](mailto:hekun2023@ruc.edu.cn)

**Wenjie Jian** · Beijing Institute of Technology · [1120233310@bit.edu.cn](mailto:1120233310@bit.edu.cn)

[English preprint · 29 pages](calabi-yau-abel-jacobi-en.pdf) · [LaTeX](main.tex) · [Sections](sections/) · [Bibliography](refs.bib)

## Abstract

Fix a smooth connected complex projective threefold $X$ with trivial canonical bundle. We prove that the reduced Abel–Jacobi image and the rational Griffiths group of one-cycles on $X$ have countably infinite dimension. For each prescribed subfield of $\mathbb C$ of finite transcendence degree over $\mathbb Q$, we construct a sequence of integrally null-homologous cycles with jointly algebraically independent real Betti coordinates. As $n$ ranges over $\mathbb Z$, simultaneous multiplication by $n$ of any finite tuple of distinct terms gives a dense orbit in the product of the full intermediate Jacobians. The construction applies to rigid and irregular threefolds. It uses the cohomology of open complements of moving surfaces, the tube mapping, and period comparison for a family and its conjugate.

## Results and scope

- **[Theorem 1.1 and Corollaries 1.2–1.3](sections/01-introduction.tex)** give all $r b_3(X)$ independent coordinates for every finite initial segment of the same sequence. For any chosen finite length, the cycles may be differences of pairs of smooth connected curves, all of the same degree. For $X$ over $\overline{\mathbb Q}$ they can be defined over $\overline{\mathbb Q}$. The number fields may vary. In particular the Fermat quintic admits a pair with 204 independent coordinates.
- **[Theorems 1.5 and 4.4](sections/04-specialization.tex)** concern independence modulo algebraic equivalence, detected after removing the largest level-one Hodge substructure. A single exceptional subset of each power of the linear system works for every choice of nonzero rational vanishing Hodge classes. **[Theorem 5.1](sections/05-coordinates.tex)** controls real splitting matrices on a product with the conjugate parameter space.
- **[Corollary 6.2](sections/06-cycles.tex)** gives infinite rational dimension for zero-cycles modulo constants on a projective K3 surface over the function field of any given elliptic curve, with base field $\mathbb C$ or $\overline{\mathbb Q}$.
- **[Theorem 7.1](sections/07-joins.tex)** identifies the invariant rational Griffiths groups in codimension four for three-block cubic sevenfolds and in codimension three for split quartic double fivefolds. We use relative block scalars $\mu_3^3/\mu_3^{\mathrm{diag}}$ and $\mu_4$, respectively. Both groups have countably infinite dimension, as do the invariants for the order-two subgroup of $\mu_4$. These are coordinate versions of [Favero–Iliev–Katzarkov, Conjecture 8.5](https://intlpress.com/site/pub/files/_fulltext/journals/pamq/2014/0010/0001/PAMQ-2014-0010-0001-a001.pdf#page=52). The printed grading in Example 8.4 does not admit the stated sum map. The covering involution has zero invariant rational Griffiths group. The paper treats the two-block cubic related to a K3 surface separately.
- **[Theorem A.1](sections/09-search.tex)** is a terminating search over algebraic numbers with specified embeddings. Its test uses the complement of the two curves and computes their joint coordinate relations. The paper gives no practical time bound, software implementation or explicit numerical curve search.

## Proof and sources

[Section 3](sections/03-surfaces.tex) uses [Schnell, Theorem 1](https://arxiv.org/pdf/0711.3927v2#page=4) to determine the translation kernel and [Khelifa–Urbanik, Theorem 1.9(i)](https://arxiv.org/pdf/2303.16179v2#page=3) for density at equality. [Section 4](sections/04-specialization.tex) shows that the pure Hodge conditions already account for the entire allowed loss in flag dimension. [Sections 5](sections/05-coordinates.tex) and [6](sections/06-cycles.tex) recover the real coordinates from two filtrations and restore the directions from first cohomology.

The two geometric comparison inputs in [Section 2](sections/02-comparison.tex) are [Goel, v2, Theorem 2.2](https://github.com/david44hello/paper_mixed-hodge-zilber-pink-conjecture/blob/cc69c446f1bc112a987a154cf6053c1bb8fb1c65/paper/mixed_hodge_zilber_pink_conjecture_v2.tex#L274-L297) and [Long–Le Blanc, Proposition 3.1](https://hexagonmath.org/pdf/2612.01663v1#page=5), both using [OpenAI, Theorem 7.6](https://github.com/openai/math/blob/25d68c071b4859f800ddbe07a3d51f37830104d2/preprints/Effective-Zilber-Pink-for-mixed-Shimura-varieties-December-11-2026/build/main.tex#L2831-L2865). Goel's Theorem 8.1(ii) already proves infinite rank for every abelian threefold. For algebraic points and exact computation we use [Goel, Theorems 5.2(4) and 7.3](https://hexagonmath.org/pdf/2612.01785v1). The two-block cubic application uses the inverse formulas [Fu–Vial, (30)–(32)](https://ems.press/content/serial-article-files/29184#page=26). It avoids identifying the inverse with the ordinary transpose, for the sign reason explained in the paper.

## Verification and AI assistance

OpenAI's Codex was used extensively for mathematical research, checking arguments and references, drafting, and separate AI reviews of sections and of the assembled manuscript. The recent comparison and computability preprints are cited as literature results. Their proofs have not been independently reconstructed in full. This preprint has not undergone external peer review or formal proof verification.

## Rebuild

With TeX Live, pdfLaTeX, BibTeX and latexmk installed, run the following command in this directory.

```sh
latexmk -pdf -halt-on-error main.tex
```

The output is `main.pdf`, distributed as `calabi-yau-abel-jacobi-en.pdf`. The diagrams use TikZ and tikz-cd. No external data files are required.
