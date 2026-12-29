# Sharp Ax–Schanuel Bounds for Principal Connections via Abelian Quotients

**Kun He** · Renmin University of China · [hekun2023@ruc.edu.cn](mailto:hekun2023@ruc.edu.cn)

**Wenjie Jian** · Beijing Institute of Technology · [1120233310@bit.edu.cn](mailto:1120233310@bit.edu.cn)

[English preprint · 19 pages](2026-12-ax-schanuel-principal-connections-en.pdf) · [Source ZIP](2026-12-ax-schanuel-principal-connections-en-source.zip) · [Main TeX file](main.tex) · [Sections](sections/) · [Bibliography](refs.bib)

First posted 29 December 2026.

## What survives on a horizontal germ?

Let $X$ be a smooth irreducible complex variety of positive dimension and $P\to X$ a principal bundle with a flat algebraic connection, connected complex structure group $G$ and full differential Galois group. Let $S$ be an irreducible horizontal analytic germ whose projection is Zariski dense in $X$. Put $N=[G,G]$ and $A=G/N$. Write $V$ for the Zariski closure of $S$ in $P$ and $U$ for the closure of its image in $P_A$. Let $r(U)$ denote the generic rank of the induced connection form on $U$.

[Theorems 1.1 and 1.2](sections/introduction.tex) give

$$
\operatorname{rank}(\Omega|_V)=\dim N+r(U),\qquad
\dim V\ge \dim S+\dim N+r(U).
$$

For each realizable $U$, the smallest correction to the usual bound is $\dim A-r(U)$. The [proof](sections/rank.tex) attains it by enlarging the germ at a general point. This may increase the germ dimension. The enlarged germ has closure equal to the entire inverse image of $U$.

## Guide to the results

* [Theorem 1.3 and Section 3](sections/descent.tex) express the maximum of $\dim S+\dim G-\dim V$ for a fixed connection as the maximum of $\dim B-\operatorname{rank}(\sigma^*\Omega_B)$ over commutative quotients and rational sections for which the kernel has no nonconstant rational first integral. Example 3.4 explains why finite quotient kernels matter. Corollary 3.6 proves irreducibility over the section of the largest quotient attached to $U$.
* [Section 4](sections/examples.tex) gives the sharp uniform bound from the derived dimension and the abelianization type of a linear group. Two full connections on the same torus bundle have different maximum defects.
* [Theorem 5.1 and Corollary 5.4](sections/leaves.tex) concern linear groups and restrictions to dense leaves of rational foliations. For $\mathrm{SL}_m$, codimension below $m-1$ introduces no new algebraic relations among the entries of a fundamental matrix over the base function field. For several special linear factors the lower bounds add. The equality classification describes the inverse image subgroup in the product. [Section 6](sections/sharpness.tex) realizes the prescribed line and hyperplane stabilizers simultaneously.

## Context and scope

The argument starts from the constant-image and homogeneous-space arguments of [Blázquez-Sanz, Casale, Freitag and Nagloo, version 5, Theorem 3.6 and Lemmas 3.10–3.11](https://arxiv.org/pdf/2102.03384v5#page=12). Failure of the uncorrected inequality is already illustrated by [Bakker and Tsimerman, Remark 3.4 and Example 3.5](https://arxiv.org/pdf/2208.05182v2#page=8). The paper concerns functional transcendence and requires no quantitative exponential-geometry input. The maximum formula gives a geometric characterization. No algorithm for optimizing over all quotients and sections is asserted.

OpenAI's Codex was used extensively for mathematical development, reference checks, writing, and separate section and full-text reviews. The finite example checks are supplementary. This preprint has not undergone external peer review or formal verification.

## Building the paper

The source ZIP contains the main file, six section files and the bibliography. From the extracted directory, a standard TeX Live installation with pdfLaTeX and BibTeX can build the paper with the command below.

~~~sh
latexmk -pdf -interaction=nonstopmode -halt-on-error main.tex
~~~

The resulting file is named `main.pdf`.
