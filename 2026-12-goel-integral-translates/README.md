# Computing $S$-Integral Points on Subgroup Translates in Semiabelian Varieties

**Kun He** · Renmin University of China · [hekun2023@ruc.edu.cn](mailto:hekun2023@ruc.edu.cn)

**Wenjie Jian** · Beijing Institute of Technology · [1120233310@bit.edu.cn](mailto:1120233310@bit.edu.cn)

[English preprint (PDF, 15 pages)](goel-integral-translates-en.pdf) · [LaTeX source](main.tex) · [Bibliography](refs.bib) · [All manuscripts](../README.md#manuscripts)

First posted 2026-12-19.

## Problem

Given a semiabelian variety $G$ over a number field $K$, an integral model $\mathcal G$ over the ring of $S$-integers, and a translate $a+H$ of a connected algebraic subgroup, can one decide whether

$$
(a+H)\cap\mathcal G(\mathcal O_{K,S})\ne\varnothing?
$$

[Goel's Open Question 9.3](https://hexagonmath.org/pdf/2612.01979v2#page=30) asks for this decision for abelian translates arising in an integral-point decomposition. The translate may be given over a finite extension, and the integral model need not be a group scheme.

## Result and assumptions

The algorithm represents the entire solution set as a finite disjoint union of cosets of one finitely generated subgroup of $G(K)$. It decides emptiness and finiteness, produces a point in the nonempty case, and lists all points in the finite case. It allows nonsplit semiabelian extensions and restores the local conditions of the original model after temporarily enlarging $S$.

Given an explicit abelian quotient $A$ and generators of $A(K)$, the translate algorithm is unconditional. To compute them, the paper uses finiteness of the $\ell$-primary part of the relevant Tate–Shafarevich group for some prime $\ell$. The algorithm need not know the prime or the order of the primary part. [OpenAI's finiteness preprint, Theorem 1.1](https://raw.githubusercontent.com/openai/math/25d68c071b4859f800ddbe07a3d51f37830104d2/preprints/Finiteness-of-Tate-Shafarevich-groups-of-abelian-varieties-over-number-fields-December-19-2026/paper.pdf#page=1) states a stronger result. The application to general closed subvarieties additionally uses [Goel's Theorem 4(a)](https://hexagonmath.org/pdf/2612.01979v2#page=7). The paper proves termination without a polynomial running-time bound.

For instance, the paper works out why a prescribed integral model can impose both a valuation equation and a congruence, even on the two-dimensional torus. The generator of the resulting subgroup need not itself be integral on that model.

## Review status

This is a research preprint. OpenAI's Codex assisted with proof development, drafting, reference checks and review. The manuscript has not undergone journal peer review or formal verification.

## Build

Run `latexmk -pdf main.tex` in this directory with a TeX Live distribution including pdfLaTeX and BibTeX. The result is `main.pdf`. To reproduce the release filename, run `latexmk -pdf -jobname=goel-integral-translates-en main.tex`.
