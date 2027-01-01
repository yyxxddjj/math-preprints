# Vanishing of Benois's Local $\mathcal{L}$-Invariant and Crystalline Subquotients of Semistable Representations

**Kun He** · Renmin University of China · hekun2023@ruc.edu.cn

**Wenjie Jian** · Beijing Institute of Technology · 1120233310@bit.edu.cn

[Read the paper](benois-local-l-invariant-en.pdf) · [Source ZIP](benois-local-l-invariant-en-source.zip) · [LaTeX source](main.tex) · [References](refs.bib) · [Finite checks](verify.py)

## Result and scope

This preprint resolves two foundational questions in Denis Benois's theory of local $\mathcal{L}$-invariants for semistable $p$-adic Galois representations:

1. **Local $\mathcal{L}$-invariant vanishing in pure weight $-1$ (Theorems 1.1 and 1.2).** There exists a smooth projective genus-$3$ curve $C/\mathbb{Q}$ whose Jacobian $J = \operatorname{Jac}(C)$ has $\operatorname{End}_{\overline{\mathbb{Q}}}(J) = \mathbb{Z}$ and split purely toric reduction at $7$, together with a $\mathbb{Q}_7$-rational Lagrangian splitting submodule $D \subset D_{\mathrm{st}}(V_7 J)$ having one-dimensional exceptional graded pieces for which Benois's conditions $\mathrm{S}$, $\mathrm{F1a}$, $\mathrm{F1b}$, and $\mathrm{F2a}$ all hold, condition $\mathrm{F2b}$ fails, and $\mathcal{L}(V_7 J, D) = 0$. An explicit cubic Weil-restriction threefold $A_0 = \operatorname{Res}_{F/\mathbb{Q}} E_u$ ($F = \mathbb{Q}(\theta)$, $\theta^3 - \theta + 7 = 0$, $u = 1 + 7(5 + \theta + 2\theta^2)$) exhibits the same Lagrangian vanishing. A sharp range theorem shows that dimension $g = 3$ is minimal whenever the full period logarithm matrix is invertible, whereas at $g = 3$ with distinct eigenvalues, general splittings sweep out every value in the coefficient field $E$.
2. **Restoring non-vanishing and transcendence over the pure period field (Theorem 1.3).** Whenever the image $J_0(D)$ of a splitting submodule $D$ in algebraic de Rham cohomology is defined over the pure invariant period field $P$ of OpenAI's arithmetic tensor curve preprints (including $p = 2$), condition $\mathrm{F2b}$ holds, $\mathcal{L}(V, D) \neq 0$, and whenever the exceptional dimension $e = \dim_E M_0 > 0$, every eigenvalue of the semistable ratio operator and $\mathcal{L}(V, D)$ itself are transcendental over $P$.
3. **Negative answer to Benois's Question 2.1.3 and failure of $\mathrm{C4}$ under induction (Theorems 1.4 and 1.5).** Independently of the arithmetic tensor curve, the same semistable mechanism constructs actual non-split crystalline $G_{\mathbb{Q}_7}$-subquotients $0 \to \mathbb{Q}_7(1) \to R \to \mathbb{Q}_7 \to 0$ (hence saturated Robba-ring subquotients $U_{1,0}$) for both $V_7 A_0$ and $V_7 J$, characterizes their occurrence in split purely toric models by $M^{-1}H \notin E \cdot I_g$, and produces an explicit $6$-dimensional pure weight-$0$ representation $V = \operatorname{Ind}_{G_{\mathbb{Q}(\sqrt{2})}}^{G_{\mathbb{Q}}} \operatorname{Ad}^0(V_7 E_{1 + 7\sqrt{2}})$ satisfying $\mathrm{C1}$–$\mathrm{C3}$ unconditionally and place-by-place $\mathrm{C4}$ at both split places above $7$, while violating $\mathrm{C4}$ on the direct sum at $7$.

Scope boundaries: Theorems 1.1 and 1.2 refute only the universal reading of Benois's local expectation ([Benois, Mém. SMF 167, Remark 4.3.10](https://doi.org/10.24033/msmf.475)) over all local splitting submodules $D \subset D_{\mathrm{st}}(V)$; they do not contradict any theorem assuming $\mathrm{F2b}$, do not affect the standard ordinary splitting $D = \ker N$, and make no claim about any specific analytic $p$-adic $L$-function. Theorem 1.5 refutes the specific deduction in [Harron–Jorza (2017), §1.2, p. 7](https://arxiv.org/abs/1310.6244v1) that place-by-place $\mathrm{C4}$ passes to $\operatorname{Ind}_F^{\mathbb{Q}}\rho$ via the local direct-sum decomposition at split primes, without affecting formulations that impose $\mathrm{C4}$ directly on the induced module.

## Main dependencies

Theorems 1.1, 1.2, 1.4, and 1.5 are completely classical and independent of OpenAI's arithmetic tensor curve preprints. Specifically:

- The local $\mathcal{L}$-invariant framework and conditions $\mathrm{S}$, $\mathrm{F1a}$–$\mathrm{F1b}$, $\mathrm{F2a}$–$\mathrm{F2b}$, and $\mathrm{C1}$–$\mathrm{C4}$ follow [Benois (2011 / arXiv:0906.2857v1)](https://arxiv.org/abs/0906.2857v1), [Benois (2010)](https://ftp.gwdg.de/pub/EMIS/journals/DMJDMV/vol-suslin/benois.pdf), and [Benois (Mém. SMF 167, 2020/2021)](https://doi.org/10.24033/msmf.475).
- Theorem 1.5 establishes condition $\mathrm{C1}$ unconditionally via [Newton–Thorne (JEMS 2023), Theorem 5.5(1)](https://doi.org/10.4171/JEMS/1228).
- Only **Theorem 1.3 (Section 6)** invokes OpenAI's December 30, 2026 arithmetic tensor curve preprints, pinned to the [OpenAI repository revision of December 31, 2026](https://github.com/openai/math/tree/a2bbc6fd79ca59f967fa6599169d1e688ca75185):
  - [Part XIII: Mixed reciprocity and the Bloch–Kato conjecture](https://github.com/openai/math/blob/a2bbc6fd79ca59f967fa6599169d1e688ca75185/preprints/The-arithmetic-tensor-curve-December-30-2026/XIII/paper.pdf), Proposition 2.1 (local pure string structure).
  - [Part XXIX: Periods, special values, and the choice of arithmetic tensor curve](https://github.com/openai/math/blob/a2bbc6fd79ca59f967fa6599169d1e688ca75185/preprints/The-arithmetic-tensor-curve-December-30-2026/XXIX/paper.pdf), Theorem 9.2, Definition 52.3, §63–65, and Lemma 65.1 (pure invariant period field, marked semistable comparison $J_b = J_0 \exp(-bN)$, and transcendence of $H_p^{\mathrm{Kum}}$).
- The dyadic ($p = 2$) Herr complex in Section 6.2 uses [Kedlaya–Pottharst–Xiao (JAMS 2014 / arXiv:1203.5718v3)](https://arxiv.org/abs/1203.5718v3).

## Building and checking

Use a standard TeX Live installation with `pdfLaTeX`, `BibTeX`, and `latexmk`. Run the following in the directory containing `main.tex`. No downloaded references or private files are required for compilation.

```sh
latexmk -pdf -interaction=nonstopmode -halt-on-error main.tex
```

The output is `main.pdf` (39 pages). The distributed PDF is named `benois-local-l-invariant-en.pdf`.

The optional verification script `verify.py` uses only the Python 3 standard library:

```sh
python3 verify.py
```

It independently checks the $7$-adic period matrices and isotropic vectors modulo $7^7$ for the product threefold $A_*$, the cubic Weil restriction $\operatorname{Res}_{F/\mathbb{Q}} E_u$, and the $\mathbb{Q}(\sqrt{2})$ adjoint example, as well as the finite-field point counts, Frobenius characteristic polynomials, discriminants, and auxiliary-prime factorizations at $l = 3$ and $l = 5$.

AI systems assisted with the mathematical arguments, literature verification, numerical cross-checks, and manuscript drafting. This preprint has not undergone external peer review or formal verification.
