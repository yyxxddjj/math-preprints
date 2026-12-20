# Effective Dynamical Mordell–Lang for Translated Endomorphisms of Algebraic Groups

**Kun He** · Renmin University of China · [hekun2023@ruc.edu.cn](mailto:hekun2023@ruc.edu.cn)

**Wenjie Jian** · Beijing Institute of Technology · [1120233310@bit.edu.cn](mailto:1120233310@bit.edu.cn)

[English preprint (PDF, 30 pages)](effective-dynamical-mordell-lang-en.pdf) · [LaTeX source](main.tex) · [Sections](sections/) · [Bibliography](refs.bib) · [All manuscripts](../README.md#manuscripts)

First posted 2026-12-20.

## Result and arithmetic assumption

**The main results are conditional.** We assume the rational-point case of [OpenAI's effective truncated Vojta inequality, Theorem A, revision 25d68c0](https://github.com/openai/math/blob/25d68c071b4859f800ddbe07a3d51f37830104d2/preprints/Vojtas-conjecture-and-strong-Bombieri-Lang-December-11-2026/build/main.tex#L223-L285). [Section 2.3](sections/02-inputs.tex) states the input used, called Input V. The proofs require no separate Skolem algorithm or exponential lifting theorem.

Let $G$ be a finite-type algebraic group over an explicitly presented finitely generated field $F$ of characteristic zero. Given a group endomorphism $\psi$, points $a,x\in G(F)$ and a closed target $X$, put $f(g)=a\psi(g)$. [Theorem 1.1](sections/01-introduction.tex) gives a uniform halting algorithm computing

$$
\{n\ge 0:f^n(x)\in X\}=A\sqcup\bigsqcup_{r\in R}(N+r+d\mathbb N).
$$

It outputs the full list of hits $A$ before $N$, a positive period $d$ and the residue offsets $R$ for the tail. The group may be disconnected or noncommutative and the endomorphism may have positive-dimensional kernel. Constructible targets follow by Boolean operations.

- **Theorem 1.2** treats sequences formed from fixed points with integral linear recurrence coefficients and an additional vector term with recurrence coordinates over $F$. It allows nonsplit extensions and arbitrary vector rank.
- **Theorem 1.3** treats regular self-maps of quasi-projective varieties admitting a given quasi-finite morphism to a semiabelian variety. When the base is abelian, it also handles rational self-maps on a specified domain and decides whether the orbit stops.

The problem has one iteration index. On a vector group the maps of Theorem 1.1 are affine linear. We give no running-time bound.

## Proof guide

[Section 3](sections/03-groups.tex) reduces a general orbit to sequences on commutative groups. [Section 4](sections/04-heights.tex) controls the height at vector infinity by choosing charts separately at each place. [Sections 5](sections/05-affine.tex) and [6](sections/06-descent.tex) give the affine algorithm and the number-field descent. [Section 7](sections/07-specialization.tex) proves termination over finitely generated fields, using the finite-cover argument in [Appendix B](sections/11-specialization.tex). [Section 8](sections/08-lifting.tex) tracks the chosen lift over a base orbit.

## Verification and build

AI assistance included proof development, drafting, source checks, separate section reviews and a review of the assembled manuscript. These checks concern the deductions from Input V. They do not independently verify that preprint's proof. This manuscript has not undergone journal peer review or formal verification.

From this directory, with pdfLaTeX, BibTeX and TikZ installed, run

```sh
latexmk -pdf -jobname=effective-dynamical-mordell-lang-en main.tex
```
