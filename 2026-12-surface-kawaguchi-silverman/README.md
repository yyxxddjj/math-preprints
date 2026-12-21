# Arithmetic Degrees of Rational Self-Maps of Surfaces in Characteristic Zero

**Kun He** · Renmin University of China · [hekun2023@ruc.edu.cn](mailto:hekun2023@ruc.edu.cn)

**Wenjie Jian** · Beijing Institute of Technology · [1120233310@bit.edu.cn](mailto:1120233310@bit.edu.cn)

[English preprint · 34 pages](surface-kawaguchi-silverman-en.pdf) · [LaTeX](main.tex) · [Sections](sections/) · [Bibliography](refs.bib)

## Main theorems

Let $f$ be a dominant rational self-map of a surface. An orbit starts at $x_0=x$ and satisfies $x_n\in\operatorname{Dom}(f)$ and $x_{n+1}=f(x_n)$ for every $n\ge 0$. For every such orbit the arithmetic degree exists. If the orbit is Zariski dense, it satisfies

$$
\alpha_f(x)=\lim_{n\to\infty}\max\{1,h(x_n)\}^{1/n}=\lambda_1(f).
$$

The two [theorems on page 2](sections/introduction.tex) give the settings for this statement.

* **Theorem 1.1** treats integral quasi-projective surfaces over the algebraic numbers, using any ample logarithmic Weil height on a projective compactification.
* **Theorem 1.2** treats normal projective surfaces over a field of characteristic zero. The height is a Moriwaki height after descent to a finitely generated field. The statement includes algebraic points, with density on the original surface.

A finite orbit has degree one. An infinite nondense orbit eventually follows a cycle of curves. For a cycle of length $l$ with return degree $d$ on the normalized curves, its arithmetic degree is $d^{1/l}$. [Example 9.1](sections/conclusion.tex) shows why the orbit convention matters. If one only evaluates each rational iterate separately at $x$, a nondense sequence can have different odd and even growth rates.

## Guide to the proof

* [Sections 2–4](sections/reductions.tex) explain the reductions, the [limiting height direction](sections/directions.tex) and the [summability and pencil arguments](sections/pencils.tex).
* [Proposition 5.1](sections/valuations.tex) proves that a single smooth model realizes all divisorial valuations of positive mass. [Section 6](sections/boundary.tex) uses reduced boundary contact to obtain a finite étale cover up to finitely many points.
* [Section 7](sections/covers.tex) constructs an equivariant projection to an algebraic group. [Section 8](sections/fibres.tex) treats the two possible geometric generic fibres when the larger degree occurs along the fibres.
* [Appendix A](sections/specialization.tex) preserves all iterates and density in one specialization for orbits of bounded geometric height. [Appendix B](sections/truncation.tex) treats the geometric height inequality by slicing.

## Literature and verification

The paper addresses existence and dense-orbit equality in [Kawaguchi–Silverman, Conjecture 6(a),(d)](https://arxiv.org/pdf/1208.0815v3), [Jia–Shibata–Xie–Zhang, Conjecture 1.5](https://arxiv.org/pdf/2104.05339v2#page=3) and [Luo–Song, Conjectures 2.11 and 3.4](https://arxiv.org/pdf/2401.11982v3#page=18) in the settings above. The numbering and orbit discussion for Luo–Song refer to arXiv v3. [Xie's Theorem 7.5](https://arxiv.org/pdf/2402.12678v2#page=35) covers the projective surface cases $\lambda_1>\lambda_2$ and $\lambda_1^2=\lambda_2$ over the algebraic numbers.

The number field input is [OpenAI, *Vojta’s conjecture and strong Bombieri–Lang*, Theorem A](https://github.com/openai/math/blob/25d68c071b4859f800ddbe07a3d51f37830104d2/preprints/Vojtas-conjecture-and-strong-Bombieri-Lang-December-11-2026/build/main.tex#L252-L285). The proof uses the rational-point case on each fixed number field and the bounded-degree case on the total space in Appendix B. [Peng, Theorem 8.1, equation (31)](https://hexagonmath.org/pdf/2612.02436v1#page=23) gives a stronger result for smooth polarized bases. [Peng, Corollary 1.3](https://hexagonmath.org/pdf/2612.02436v1#page=3) also supplies the estimate on the smooth slices. The surface topology uses [Fujino, Theorem 1.1](https://arxiv.org/pdf/1001.3902v3#page=2) and [Gachet–Liu–Moraga, Theorem A and Propositions 5.3 and 8.1](https://arxiv.org/pdf/2312.03981v2).

OpenAI's Codex assisted with proof development, reference checks, writing and revision. Separate AI readers reviewed individual arguments and the assembled manuscript. We checked the cited statements against their uses without independently re-proving the external results. This preprint has not undergone external peer review or formal verification.

## Rebuild

With a current TeX Live installation including pdfLaTeX, BibTeX and latexmk, run the following in this directory.

```sh
latexmk -pdf -halt-on-error main.tex
```

This produces `main.pdf`. The posted copy is named `surface-kawaguchi-silverman-en.pdf`. Both figures are drawn in TikZ and the bibliography is local.
