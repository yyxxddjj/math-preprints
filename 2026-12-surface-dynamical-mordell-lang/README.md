# Dynamical Mordell–Lang on surfaces in characteristic zero

**Kun He** · Renmin University of China · [hekun2023@ruc.edu.cn](mailto:hekun2023@ruc.edu.cn)

**Wenjie Jian** · Beijing Institute of Technology · [1120233310@bit.edu.cn](mailto:1120233310@bit.edu.cn)

[English preprint](surface-dynamical-mordell-lang-en.pdf) · [LaTeX source](main.tex) · [Sections](sections/) · [Bibliography](refs.bib)

## Main result

For a regular self-map $f$ of a surface $X$ over a field $k$ of characteristic zero, take any algebraically closed extension $\Omega/k$, any $x\in X(\Omega)$ and any closed subset $V\subseteq X_\Omega$. The [main theorem](sections/introduction.tex) gives

$$
\{n\ge 0:f^n(x)\in V\}=S\cup\bigcup_{i=1}^r (u_i+v_i\mathbb N),
\qquad |S|<\infty,\quad u_i\ge0,\quad v_i>0,
$$

where $\mathbb N$ includes zero.

The theorem covers projective surfaces, affine surfaces and geometrically integral quasi-projective surfaces admitting a nonconstant global regular function over $\bar k$.

The projective and affine statements allow geometric reducibility. All three allow singularities, nonnormality, ramification and nondominant morphisms. They include the two cases in [Xie's survey, §9.1 (1) and (4)](https://arxiv.org/pdf/2307.05885v2#page=25). The result is qualitative. It gives no algorithm for the last isolated hit and does not cover all quasi-projective surfaces or rational maps with indeterminacy.

## Geometric results used in the proof

* **(G)** On any smooth integral complex projective surface of general type, curves of bounded geometric genus have bounded degree for a fixed ample class.
* **(L)** On a smooth integral complex projective surface with reduced simple normal crossings boundary $D$ and big $K_X+D$, there are finitely many integral curves outside the boundary in the sense $C\not\subset D$ whose normalization $\nu:L\to C$ satisfies $2g(L)-2+\#\nu^{-1}(D)\le0$.
* **(D)** For a complex curve function field $F$, an abelian variety $J/F$ and $u\in F^\times$, there is an integer $M\ge1$ such that $J(F(u^{1/n}))=J(F(u^{1/\gcd(n,M)}))$ for every $n\ge1$.

The first two statements are consequences of [OpenAI, *Vojta's conjecture and strong Bombieri–Lang*, Theorem 14.1](https://github.com/openai/math/blob/25d68c071b4859f800ddbe07a3d51f37830104d2/preprints/Vojtas-conjecture-and-strong-Bombieri-Lang-December-11-2026/build/main.tex#L6771-L6796). The third is [Dolce and Tropeano, Corollary 6.2](https://arxiv.org/pdf/2612.22835v1#page=45). We derive (G) and (L) in [Lemma 1.2](sections/introduction.tex). The bound (G) suffices for all three cases. For the affine and regular-function cases we also give alternative arguments via (L) or (D). We have not independently verified the proofs in these preprints.

## Guide to the proof

* [Strategy and reductions](sections/overview.tex) and [inverse curves](sections/chains.tex) reduce infinitely many visits to a chain of distinct curves with controlled genus. The [incidence argument](sections/incidence.tex) excludes bounded degree.
* [First collisions](sections/collisions.tex) develops a semilinear version of [Goel's constant-coefficient method](https://hexagonmath.org/pdf/2612.03303v1#page=2). The [multisection argument](sections/fibres.tex) shows how one fixed cyclic cover permits (G) in place of (L). Only the multiplicative base requires a multisection test in the open cases.
* The [projective reduction](sections/projective.tex) separates [preperiodic critical divisors](sections/pcf.tex), where the polarized case uses classical inputs, from [wandering ramification](sections/tuples.tex), where fixed surfaces of ordered tuples require (G).
* [Fibrations over affine curves](sections/open.tex) lead to a [constant quotient in equal degrees](sections/rigidity.tex) using [Vojta's 1991 function-field theorem](https://www.numdam.org/article/CM_1991__78_1_29_0.pdf#page=2). The larger fibre degree case is handled in [Section 12.6](sections/boundary.tex).
* For affine surfaces the proof uses [interpolation near singularities](sections/volume.tex), [limits of branches](sections/boundary.tex), [local valuation tests](sections/local.tex) and the two cases of [distinct](sections/hyperbolic.tex) and [equal](sections/equal.tex) dynamical growth rates.

## Review status

OpenAI's Codex assisted with proof development, literature checks, writing and revision. Separate AI readers examined individual sections and the full argument. These checks do not constitute human peer review or formal verification.

## Build

With pdfLaTeX, BibTeX and the standard TeX Live packages installed, run the following command from this directory.

```sh
latexmk -pdf -jobname=surface-dynamical-mordell-lang-en main.tex
```

All figures are typeset from source. No network access is required to build the paper.
