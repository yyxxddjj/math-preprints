# Dynamical Mordell–Lang on surfaces in characteristic zero

**Kun He** · Renmin University of China · [hekun2023@ruc.edu.cn](mailto:hekun2023@ruc.edu.cn)

**Wenjie Jian** · Beijing Institute of Technology · [1120233310@bit.edu.cn](mailto:1120233310@bit.edu.cn)

[Revised PDF, 103 pages](surface-dynamical-mordell-lang-en.pdf) · [LaTeX source](main.tex) · [Sections](sections/) · [Bibliography](refs.bib)

**GitHub revision, 21 December 2026.** The [first version on Hexagon](https://hexagonmath.org/2612.05243v1) covered projective and affine surfaces and geometrically integral quasi-projective surfaces with a nonconstant regular function. This revision treats arbitrary quasi-projective surfaces, including those with only constant global regular functions.

## Main result

Let $X$ be a quasi-projective scheme of finite type and dimension at most two over a field $k$ of characteristic zero. For a $k$-morphism $f\colon X\to X$, an algebraically closed extension $\Omega/k$, a point $x\in X(\Omega)$ and a closed subset $V\subseteq X_\Omega$, [Theorem 1.1](sections/introduction.tex#L12-L21) gives

$$
\{n\ge 0:f^n(x)\in V\}=S\cup\bigcup_{i=1}^r (u_i+v_i\mathbb N),
\qquad |S|<\infty,\quad u_i\ge0,\quad v_i>0,
$$

where $\mathbb N$ includes zero. The surface may be singular or reducible. The map may have positive-dimensional fibres and need not be dominant. The result is qualitative. It gives no algorithm for computing the last isolated visit and makes no general claim for rational maps with indeterminacy.

## Why the extension requires more work

Consider the projective plane with $[0:0:1]$ removed. Its only regular functions are constant. The [example in the introduction](sections/introduction.tex#L23-L30) sends $[x:y:z]$ to $[x^2:y^2:xz]$. This morphism contracts the remaining part of the line $x=0$, and it fails to extend regularly across the missing point. The proof tracks what happens to a curve after its image becomes a point.

## Inputs and proof guide

The proof uses two results from OpenAI's preprint *Vojta's conjecture and strong Bombieri–Lang*. [Lemma 1.2](sections/introduction.tex#L34-L57) derives the geometric curve bounds from [Theorem 14.1](https://github.com/openai/math/blob/25d68c071b4859f800ddbe07a3d51f37830104d2/preprints/Vojtas-conjecture-and-strong-Bombieri-Lang-December-11-2026/build/main.tex#L6771-L6796). For the general case, [Proposition 16.1](sections/canonical.tex) uses [Theorem A](https://github.com/openai/math/blob/25d68c071b4859f800ddbe07a3d51f37830104d2/preprints/Vojtas-conjecture-and-strong-Bombieri-Lang-December-11-2026/build/main.tex#L252-L285) with empty boundary to bound canonical intersections on each fixed model. An alternative argument for the multisection bound uses [Dolce and Tropeano, Corollary 6.2](https://arxiv.org/pdf/2612.22835v1#page=45).

1. The [overview](sections/overview.tex) and [inverse curves](sections/chains.tex) explain how repeated visits produce a sequence of curves. The [projective](sections/projective.tex), [affine](sections/volume.tex) and [regular-function](sections/open.tex) arguments remain part of the proof.
2. The [limiting direction](sections/limitcurve.tex) and [reductions](sections/reduction.tex) lead to the [ramification comparison](sections/mass.tex). The [support argument](sections/support.tex) and [finiteness of zero curves](sections/isotropic.tex) identify the points and curves requiring local analysis.
3. For finite return maps the proof uses [equivariant modifications](sections/finite.tex) and [compatible local limits](sections/returns.tex). For germs contracting a curve it uses [exceptional divisors](sections/exceptional.tex), [finite truncations](sections/truncation.tex) and [angular estimates](sections/angular.tex). The [final argument](sections/assembly.tex) fixes the required data before choosing a place.

## Review status

OpenAI's Codex assisted with proof development, literature checks, drafting and revision. Separate AI readers examined the first version. The new arguments and their integration were checked in the drafting session. These checks do not constitute human peer review or formal verification. The proofs in the cited preprints of OpenAI and Dolce and Tropeano have not been independently verified here.

## Build

With pdfLaTeX, BibTeX and the standard TeX Live packages installed, run the following command from this directory.

```sh
latexmk -pdf -jobname=surface-dynamical-mordell-lang-en main.tex
```

All figures are typeset from source. No network access is required to build the paper.
