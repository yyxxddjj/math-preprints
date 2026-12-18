# Counterexamples to Lück's Torsion Approximation Conjectures on Closed Seven-Manifolds and Equivalence with Determinant Approximation

**Kun He and Wenjie Jian** · First posted: 2026-12-18

[PDF · 44 pages](luck-torsion-counterexample-en.pdf) · [Main file](main.tex) · [Repository index](../README.md#manuscripts)

This directory contains the English research preprint and its complete LaTeX sources.
The paper is **completely unconditional** (relying solely on classical published results—Burghelea–Friedlander–Kappeler–McDonald 1996, Wall 1966 / Bokor et al. 2021, and Whitehead 1940 / Martelli—with zero QEG, $abc$, or other conjectural inputs).

## Summary of Main Results

* **Closed $7$-manifold counterexamples to Lück's Conjectures 8.2, 8.3, and 8.9 (Theorem 1.3):** For every integer $m \ge 2$, constructs an $L^2$-acyclic closed, connected, oriented, smooth $7$-manifold $M$ with $\pi_1(M) \cong H_3(\mathbb{Z})$ whose dyadic principal congruence covers $M_a$ ($n = 2^a$, degree $n^3$) exhibit persistent parity oscillation: $n^{-3}\log|\operatorname{Tor}_{\mathbb{Z}} H_2(M_a;\mathbb{Z})|$ converges to $\frac{11}{15}\log m$ along even $a$ and $\frac{3}{5}\log m$ along odd $a$, while normalized integral torsion $n^{-3}\rho^{\mathbb{Z}}(M_a)$, analytic torsion $n^{-3}\log T_{\mathrm{an}}(M_a)$, and metric topological torsion $n^{-3}\log T_{\mathrm{top}}(M_a)$ converge to $\frac{22}{15}\log m$ along even $a$ and $\frac{6}{5}\log m$ along odd $a$ (even-minus-odd gap $\frac{4}{15}\log m > 0$), simultaneously refuting Lück (2016) Conjectures 8.2, 8.3, and 8.9.
* **Strict scope boundary (non-asphericity):** The manifold $M$ is $L^2$-acyclic and of determinant class, but **not aspherical** (since $H_7(M;\mathbb{Z}) \cong \mathbb{Z} \neq 0 = H_7(H_3(\mathbb{Z})\backslash H_3(\mathbb{R});\mathbb{Z})$). Lück's conjecture for closed aspherical manifolds (Conjecture 11.1(5)) remains open.
* **Removal of $L^2$-acyclicity and exact $7$-manifold equivalence (Theorem 1.5, Theorem 5.1, Corollary 5.2):** Introduces a two-sided operator-logarithm sandwich via local finite-sum de Rham maps and monotone harmonic upper approximants to prove convergence of the BFKM de Rham metric volume regulator along every Farber sequence without $L^2$-acyclicity, unconditionally resolving Lück (2016) Remark 8.6. Coupled with a local-homology flag-chain splitting of smooth thickening boundaries (Theorem 4.1) and degreewise spectral minimax invariance (Proposition 7.1), this establishes that rational matrix determinant approximation along any fixed Farber sequence of a finitely generated group $G$ is equivalent to analytic (equivalently, metric topological) torsion approximation for all closed connected oriented Riemannian manifolds—and already for all closed oriented smooth $7$-manifolds (restricted further to $\pi_1(M) \cong G$ and universal covers when $G$ is finitely presented).
* **Dyadic parity oscillator in $H_3(\mathbb{Z})$ and $\mathrm{SL}_k(\mathbb{Z})$ (Theorem 1.6):** Evaluates $\mathcal{L}_n$ and $\mathcal{T}_n = \mathcal{L}_n - n^{-1}\log n$ in exact closed form for $A = (1 - x^3 z^{-1})(m - t)(1 - x)$ along the single $2$-adic principal congruence tower, yielding parity limits $\frac{11}{15}\log m$ and $\frac{3}{5}\log m$.

## Overview of the Manuscript

* **Section 1 (Introduction)** states Lück's Conjectures 8.2, 8.3, 8.9 and Remark 8.6, presents Theorems 1.3, 1.5, and 1.6 with the non-asphericity scope boundary, gives a four-step Technical Overview with dependency diagram (Figure 1), and compares with prior work (Table 1).
* **Section 2 (Preliminaries and Classical Inputs)** fixes sign and trace conventions matching Lück (2016) and BFKM (1996), collects the three classical inputs (Theorems 2.1–2.3), and proves the shared spectral convergence and determinant-class lemma (Lemma 2.4).
* **Section 3 (Dyadic Parity Oscillation)** proves Theorem 1.6 via orthogonal Fourier block decomposition, forced unique matchings in degenerate bidiagonal shift blocks (Figure 2), exact integer-kernel covolumes, and dyadic limit evaluation.
* **Section 4 (Smooth Thickening Boundary Splitting)** proves Theorem 4.1 ($C(\bar{M}) \simeq C(\bar{K}) \oplus C(\bar{K})^{(k-1)-*}$) via local homology of interior and boundary links and equivariant relative flag-chain Poincaré duality (Proposition 4.2).
* **Section 5 (Convergence of the de Rham Metric Regulator)** constructs local finite-sum bidirectional de Rham maps and monotone harmonic upper approximants (Proposition 5.3) and executes the two-sided operator-logarithm sandwich (Theorem 5.1 and Corollary 5.2, resolving Remark 8.6).
* **Section 6 (Chain-Homotopy Transfer and Proof of Theorem 1.3)** proves finite-level chain-homotopy torsion transfer with $L^2$-acyclic vanishing (Proposition 6.1), odd-dimensional doubling transfer (Proposition 6.2), and the Heisenberg $3$-nilmanifold bound $T(N_a) = O(\log n)$ (Lemma 6.3), completing Theorem 1.3.
* **Section 7 (Exact Equivalence in Dimension Seven)** proves degreewise spectral minimax error invariance (Proposition 7.1) and completes Theorem 1.5.
* **Section 8 (Concluding Remarks and Open Problems)** discusses the asphericity barrier (Open Problem 8.1), minimal counterexample dimension (Open Problem 8.2), and unconditional determinant approximation for $\mathbb{Z}^d$ (Open Problem 8.3).

## Build

Run `pdflatex main`, `bibtex main`, and `pdflatex main` three times (or `latexmk -pdf main.tex`). Compiles cleanly with zero LaTeX errors, zero warnings, zero BibTeX warnings, and zero overfull `\hbox`es. All figures use TikZ; no external graphics or shell escape are required.
