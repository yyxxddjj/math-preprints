# Algebraic Independence of Semiabelian Logarithms of Dense Cyclic Generators and a Five-Dimensional Counterexample

**Kun He and Wenjie Jian** · 15 December 2026

[PDF · 25 pages](semiabelian-logarithm-independence-en.pdf) · [Main file](Algebraic-Independence-of-Semiabelian-Logarithms.tex) · [QEG III](../2026-12-semiabelian-exponential-geometry/) · [Grant–Ih](../2026-12-grant-ih-conjecture/) · [Repository index](../README.md#manuscripts)

This directory contains the English research preprint and its complete LaTeX sources. Given a $d$-dimensional semiabelian variety $G$ over $\overline{\mathbb{Q}}$ and an algebraic point $P \in G(\overline{\mathbb{Q}})$ generating a Zariski dense cyclic subgroup $\mathbb{Z} P$, Wüstholz's Analytic Subgroup Theorem rules out $\overline{\mathbb{Q}}$-linear relations among the coordinates of any complex logarithm $z = (z_1, \dots, z_d)$ in an algebraic Lie-algebra basis. We unconditionally show that nonlinear algebraic relations nevertheless arise in non-split extensions starting in dimension five, establish the general lower bound $F(p) \ge B(p) := p + \lfloor p/2 \rfloor(\lfloor p/2 \rfloor - 1)$ for all transcendence budgets $p \ge 1$, and prove under an explicit exact-point torsion-coset dimension bound (Assumption 1.3) that $F(p) = B(p)$, dimension five is minimal ($r(z) = d$ for all $1 \le d \le 4$), and $r(z) = 4$ for the five-dimensional example. The derivations in this manuscript have not been formally verified in Lean.

## Overview of the Manuscript

* **Section 1 (Introduction)** formulates Problem 1.1, separates the unconditional constructions (Theorem 1.2) from the conditional sharpness and low-dimensional exclusion results (Theorem 1.5 under Assumption 1.3), compares with Baker, Wüstholz, Schanuel, and relative semiabelian transcendence frameworks (Table 1), and outlines the mechanism and dimensional threshold $B(p)$ (Figures 1 and 2).
* **Section 2 (Preliminaries)** fixes algebraic Lie-basis conventions and records three standard textbook inputs used in the unconditional proof (Nagell–Lutz rational torsion integrality, complex abelian exponential kernels, and $\mathrm{Ext}^1(A, \mathbb{G}_{\mathrm{m}}) \cong \mathrm{Pic}^0(A)$).
* **Section 3 (Top-Down Proof of Theorem 1.2)** states three structural propositions (Proposition 3.1: explicit $\mathbb{Z}[i]$-independent base points on $E^m$ for $E : y^2 = 4x^3 - x$; Proposition 3.2: exact Weierstrass $\sigma$-cancellation in pullback line-bundle quotients; Proposition 3.3: Zariski density and non-splitting via axis divisor sums) and immediately deduces both the explicit five-dimensional cubic counterexample $2i z_1 z_2 z_5 + z_1^2 z_4 - z_2^2 z_3 = 0$ and the general lower bound $F(p) \ge B(p)$.
* **Section 4 (Proofs of the Structural Propositions)** gives self-contained proofs of Propositions 3.1–3.3 via quadratic twisting, multiquadratic Galois sign flips, Weierstrass $\sigma$/$\zeta$ identities under $[i]$, and minimal-support character elimination.
* **Section 5 (Conditional Sharp Upper Bounds and Minimality of Dimension Five)** proves Theorem 1.5 under Assumption 1.3: $F(p) = B(p)$, unconditional exclusion of counterexamples in dimensions $1 \le d \le 4$ across all logarithm branches, and $r(z) = 4$ for the five-dimensional example.
* **Section 6 and Appendix A** collect four open problems (unconditional low-dimensional exclusion, unconditional $r(z) = 4$, minimal counterexample dimension without CM, and branch/period-field dependence) and record explicit arithmetic verifications for the five-dimensional example and boundary checks for $D_{n,t}(h)$.

## Build

Run `latexmk -pdf Algebraic-Independence-of-Semiabelian-Logarithms.tex` with pdfLaTeX and BibTeX (or `pdflatex`, `bibtex`, and `pdflatex` twice). All figures use TikZ; no external graphics or shell escape are required.
