# Counterexamples to Wilkie's Analytic Continuation Properties for the Complex Exponential Field

**Kun He** · Renmin University of China · [hekun2023@ruc.edu.cn](mailto:hekun2023@ruc.edu.cn)

**Wenjie Jian** · Beijing Institute of Technology · [1120233310@bit.edu.cn](mailto:1120233310@bit.edu.cn)

[English preprint · 28 pages](2026-12-wilkie-analytic-continuation-counterexamples-en.pdf) · [LaTeX](main.tex) · [Sections](sections/) · [Bibliography](refs.bib) · [Verification script](scripts/verify_counterexample.py)

## Main theorems

Fix any countable real closed subfield $K \subseteq \mathbb{R}$, set $E_0 := K[i]$, and in the notation of A. J. Wilkie, [*Analytic continuation and Zilber's quasiminimality conjecture*](https://doi.org/10.2140/mt.2024.3.701) (*Model Theory* 3(2), 2024, 701–719; preprint [`arXiv:2306.14562v1`](https://arxiv.org/abs/2306.14562v1)), let $E_m := E_0[z_1, \dots, z_m, e^{z_1}, \dots, e^{z_m}]$, $E := \langle E_m : m \ge 0 \rangle$, and let $\mathbb{R}_K^{\mathrm{RE}}$ be the corresponding restricted elementary o-minimal structure.

* **[Theorem 1.1](sections/01-intro.tex) (Unconditional Failure of WACP and ACP):** There exists a single explicit system $F = (F_1, \dots, F_{19}) \in (\mathbb{Z}[i][b, z, w_1, \dots, w_{19}, e^{w_1}, \dots, e^{w_{19}}])^{19} \subseteq (E_{2+19})^{19}$ (independent of $K$) and an affine line segment $\lambda_{a,\omega}(t) = a + t\omega$ ($t \in [0,1]$) that is $\widetilde{D}$-generic (equivalently $\operatorname{LD}$-independent) at every $t \in [0,1]$, such that:
  1. **(Failure of WACP)** There is a continuous regular solution $\gamma : [0,1) \to \mathbb{C}^{19}$ with $\langle \lambda_{a,\omega}(t), \gamma(t) \rangle \in Z^{\mathrm{reg}}(F)$ for all $t \in [0,1)$ and $\|\gamma(t)\| \to \infty$ as $t \uparrow 1$ (and doubling $\omega$ yields an equally generic segment on $[0,1]$ blowing up at the interior time $r = 1/2$). Hence $E$ fails Wilkie's Weak Analytic Continuation Property ([Definition 5](https://doi.org/10.2140/mt.2024.3.701); preprint Definition 4) for $n = 2$ base variables and every implicit dimension $N \ge 19$.
  2. **(Failure of ACP and classical continuation)** There is a parameter-free $\mathbb{R}_K^{\mathrm{RE}}$-definable holomorphic germ $\Phi_0$ at $a = \lambda_{a,\omega}(0)$ whose pullback $\Phi_0 \circ \lambda_{a,\omega}$ admits no holomorphic continuation—definable or not—to any open neighborhood of $[0,1]$ in $\mathbb{C}$. Hence $\mathbb{R}_K^{\mathrm{RE}}$ fails Wilkie's Analytic Continuation Property (Definition 1).
* **[Corollary 1.2](sections/01-intro.tex) (Single-Base-Variable Counterexample):** Over the countable real closed extension $K' = \operatorname{rc}_{\mathbb{R}}(K(b)) \supseteq K$ of transcendence degree $1$ over $K$, specializing $b \in K'$ yields a counterexample to both WACP ($n = 1$, $N = 19$, coefficients in $\mathbb{Z}[i, b]$) and ACP ($n = 1$).

## Dependency boundaries and scope

* **100% unconditional:** Uses only elementary complex analysis (Banach contraction, Cauchy estimates, Rouché's theorem, and the holomorphic implicit function theorem) and basic o-minimality of $\mathbb{R}_K^{\mathrm{RE}}$. Completely independent of Schanuel's conjecture, Zilber–Pink, Vojta's conjecture, QEG, and OpenAI preprints.
* **Strict logical boundaries:** Negates the *premises* of Wilkie's conditional quasiminimality theorems ([Theorems 6 and 7](https://doi.org/10.2140/mt.2024.3.701)) for the complex exponential sequence $E$, while leaving those implications themselves, Wilkie's positive $N=1$ and diagonal results (Proposition 8), low-dimensional coupled regimes ($2 \le N \le 18$), and Zilber's quasiminimality conjecture / strong exponential-algebraic closedness open.
* **Relation to recent work:** Contrasts with non-quasiminimal expansions of $\mathbb{C}$ by *non-exponential* entire functions (such as Dembner [`arXiv:2610.08071v1`](https://arxiv.org/abs/2610.08071v1) and Frank [`arXiv:2612.11794v1`](https://arxiv.org/abs/2612.11794v1)), showing directly inside $\exp$ itself that Wilkie's unrestricted analytic continuation properties fail.

## Guide to the proof

* **[Section 2](sections/02-prelim.tex):** Exact definitions of $\mathbb{R}_K^{\mathrm{RE}}$, $\operatorname{LD}$, $\widetilde{D}$, ACP, WACP (including the typographic note on $t \to \infty$ vs. $t \uparrow r$ in Wilkie's Definition 5), and Wilkie's Theorems 4, 6, 7 and Proposition 8.
* **[Section 3](sections/03-alternating.tex):** Four-digit encoding $b = \sum b_j 10^{-j}$ ($b_j \in \{1,3,6,8\}$) with uniform sine margin $\sin(\pi/5)$ ([Lemma 3.1](sections/03-alternating.tex)), uniform sigmoid strip bounds ([Lemma 3.2](sections/03-alternating.tex)), and the alternating quartic-damped regular leapfrog branch on $\mathcal{U} = \bigcup_{n \ge n_0} \bigcup_{|r-n|\le 1/2} D(r, 4n/10^n)$ ([Theorem 3.3](sections/03-alternating.tex)).
* **[Section 4](sections/04-continuation.tex):** Uniform monotonicity and curvature of the readout $Y(s)$ ([Lemma 4.1](sections/04-continuation.tex)), Rouché complex inversion under quadratic imaginary drift ([Proposition 4.2](sections/04-continuation.tex)), and five-variable regular escape along the unit-circle tangent line $z(\tau) = e^{-i\alpha}(1 + i\tau)$ ([Proposition 4.3](sections/04-continuation.tex)).
* **[Section 5](sections/05-genericity-main.tex):** Full-segment $\operatorname{LD}$-independence and self-contained $\widetilde{D}$-genericity ([Proposition 5.1](sections/05-genericity-main.tex)), explicit 19-variable $\mathbb{Z}[i]$-exponential-polynomial system and Schur-complement Jacobian identity ([Proposition 5.2](sections/05-genericity-main.tex), Table 1), and proofs of Theorem 1.1 and Corollary 1.2.
* **[Section 6](sections/06-concluding.tex):** Logical boundaries, three open problems (minimal failure dimension $N_{\min} \in [2, 19]$, single base variable over $K = \mathbb{R}_{\mathrm{alg}}$, and homotopically-constrained repaired continuation criteria), and verification disclosure.

## Verification & AI assistance

AI-assisted mathematical reasoning tools (including OpenAI's Codex and independent fresh-context large language model referees) were used during proof development, primary-source literature verification, manuscript drafting, symbolic/numerical verification scripting, and separate section-by-section, full-manuscript, and post-revision technical reviews under human mathematical supervision and responsibility. The primary target papers and directly relevant preprints (`Wil24`, `Wil23`, `Dem26`, `Fra26`, `Kir23`) were verified directly against their primary texts, and bibliographic metadata were checked for the remaining references, without independently re-proving external results. This manuscript has not undergone external journal peer review or formal verification in a proof assistant.

## Rebuild and verify

With TeX Live (`pdflatex`, `bibtex`) and Python 3 (`sympy`, `mpmath`), run in this directory:

```sh
pdflatex -interaction=nonstopmode -halt-on-error main.tex
bibtex main
pdflatex -interaction=nonstopmode -halt-on-error main.tex
pdflatex -interaction=nonstopmode -halt-on-error main.tex
pdflatex -interaction=nonstopmode -halt-on-error main.tex
python3 scripts/verify_counterexample.py
```

The LaTeX build compiles cleanly with 0 errors, 0 warnings, 0 undefined references/citations, and 0 overfull boxes, producing `main.pdf` (28 pages, distributed here as `2026-12-wilkie-analytic-continuation-counterexamples-en.pdf`). The Python script symbolically verifies that all 19 equations belong to $\mathbb{Z}[i][b, z, w_1, \dots, w_{19}, e^{w_1}, \dots, e^{w_{19}}]$, confirms exact equivalence with the 5-equation analytic system and the lower-triangularity of the $12\times 12$ auxiliary Jacobian block, and checks the full 19-variable complex branch and Schur-complement Jacobian identity at 300-digit precision (normalized residuals $< 10^{-250}$, Schur identity error $< 3 \times 10^{-158}$).
