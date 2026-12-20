# Comparing Brauer Group Orders over Finite Field Extensions

**Kun He** · Renmin University of China · [hekun2023@ruc.edu.cn](mailto:hekun2023@ruc.edu.cn)

**Wenjie Jian** · Beijing Institute of Technology · [1120233310@bit.edu.cn](mailto:1120233310@bit.edu.cn)

[English preprint](brauer-orders-en.pdf) · [LaTeX source](main.tex) · [Sections](sections/) · [Bibliography](refs.bib)

## Problem

For a smooth projective geometrically integral surface $X$ over $\mathbb F_q$, write

$$
b_X(n)=\#\operatorname{Br}(X_{\mathbb F_{q^n}}),\qquad n\ge 1.
$$

How do two such orders compare as the extension degree varies? Which Frobenius data are determined by the sequence? The two base fields may differ. The results concern group orders and do not test group isomorphism.

## Results

* The order sequence satisfies a computable simple integer linear recurrence. Its formula separates an exponential rate, a positive periodic table, and the normalized degree-two Frobenius eigenvalues left after removing roots of unity.
* If the ratio of two order sequences lies between fixed positive bounds on a set of upper natural density one, their rates and remaining spectra agree, including multiplicities. The ratio is then periodic. Eventual equality implies equality in every degree.
* For any positive rational $t$, one can test $b_X(n) < t b_Y(n)$ and $b_X(n) \le t b_Y(n)$ in all degrees or in all sufficiently large degrees, and list every violation when there are finitely many. These tests use no effective Skolem theorem. The paper gives a formula for the valuation at any prime in every degree.
* For polynomial equalities among several sequences one can compute all periodic classes of solutions. Listing the remaining finitely many solutions in general has an additional arithmetic hypothesis. The paper also distinguishes effective sign tests with at most two leading monomials from the case of general Boolean combinations.

In Section 9 two products of elliptic curves over $\mathbb F_5$ have equal orders precisely in even degrees. In odd degrees their ratio is dense in the positive real line. The examples use established results for products of elliptic curves.

## Assumptions and scope

**Geometry.** Hypothesis 2.1 requires the divisor Tate rank equality over every finite extension and its Artin–Tate consequences. It suffices to know this for the input surfaces. [OpenAI's divisor Tate preprint, Corollary 14.1](https://raw.githubusercontent.com/openai/math/25d68c071b4859f800ddbe07a3d51f37830104d2/preprints/The-Tate-conjecture-for-divisors-in-positive-characteristic-December-19-2026/paper.pdf#page=74) states the input in general. The higher-dimensional application concerns the Néron–Severi group. The order formula is for surfaces.

**Exceptional zeros.** A decision procedure for the existence of a zero of a simple integer recurrence suffices. [He and Jian, QEG I, Corollary 1.12](https://raw.githubusercontent.com/yyxxddjj/math-preprints/db55493ded8ba3886159fbfaa3dc91d1ddb2b12b/2026-12-quantitative-schanuel/quantitative-schanuel-en.pdf) states a stronger effective zero-set result. Another preprint input is [Kravatskiy, Theorem 1](https://arxiv.org/pdf/2612.25347v1). Section 7 explains what can be decided without either.

**General sign conditions.** An effective noncancellation estimate suffices for cutoffs. Section 7 gives the precise specialization of QEG I, Corollary 1.3 and equation (A.1), and alternatives. The zero-set statement alone is used only for equality tests. These preprint inputs are taken as stated. The algorithms are termination results with no general complexity bound or accompanying software implementation.

## Review status

This is a research preprint. OpenAI's Codex assisted with proof development, drafting, reference checks and review of the arguments. The manuscript has not undergone journal peer review or formal verification.

## Build

Use TeX Live with pdfLaTeX, BibTeX and latexmk. The build was tested with TeX Live 2025. Run the following from this directory to reproduce the release filename.

```sh
latexmk -pdf -jobname=brauer-orders-en main.tex
```

The standard command `latexmk -pdf main.tex` instead produces `main.pdf`. All source files are included. Compilation needs no network connection.
