# Spectral Synthesis for Differential-Difference Systems with Algebraic Frequencies

**Kun He** · Renmin University of China · [hekun2023@ruc.edu.cn](mailto:hekun2023@ruc.edu.cn)

**Wenjie Jian** · Beijing Institute of Technology · [1120233310@bit.edu.cn](mailto:1120233310@bit.edu.cn)

[English preprint · 62 pages](2026-12-ehrenpreis-spectral-synthesis-en.pdf) · [LaTeX](main.tex) · [Sections](sections/) · [Bibliography](refs.bib)

## Main theorems

Let $\mathcal{P}_n = \widehat{\mathcal{E}'(\mathbb{R}^n)}$ denote the Paley–Wiener algebra of Fourier–Laplace transforms of compactly supported distributions on $\mathbb{R}^n$, equipped with the strong topology transported from $\mathcal{E}'(\mathbb{R}^n)$, and let $\mathcal{R} = (\mathbb{R}; +, \cdot, \exp|_{[0,1]}, \sin|_{[0,1]}, \cos|_{[0,1]})$ be the parameter-free restricted elementary o-minimal structure.

* **[Theorem 1.2](sections/01-intro.tex) (Spectral Synthesis for Algebraic Differential-Difference Systems — Resolution of Yger's Conjecture 1.3):** For every dimension $n \ge 1$ and every finite matrix $F(z) = \sum_{\nu=1}^r P_\nu(z)\,e^{i\langle \lambda_\nu, z\rangle}$ with $P_\nu \in \operatorname{Mat}_{a\times b}(\overline{\mathbb{Q}}[z])$ and real algebraic shifts $\lambda_\nu \in (\overline{\mathbb{Q}} \cap \mathbb{R})^n$,
  $$\overline{F\mathcal{P}_n^b} = I_{\mathrm{loc}}(F) := \bigl\{g \in \mathcal{P}_n^a : g_\zeta \in F_\zeta\mathcal{O}_{\mathbb{C}^n,\zeta}^b\ \forall \zeta \in \mathbb{C}^n\bigr\}$$
  in the strong topology of $\mathcal{P}_n^a$ (allowing arbitrary finite matrices, multiplicities, and non-isolated or embedded zero components). Equivalently, every smooth solution $f \in C^\infty(\mathbb{R}^n)^a$ of the corresponding homogeneous constant-coefficient differential-difference system $Tf = 0$ is a limit in $C^\infty(\mathbb{R}^n)^a$ of finite linear combinations of polynomial-exponential solutions $q(x)e^{-i\langle x,\zeta\rangle}$ of $Th = 0$.
* **[Theorem 1.3](sections/01-intro.tex) (Global Holomorphic Division with Polylogarithmic Growth):** Under the hypotheses of Theorem 1.2, every entire vector $g \in \mathcal{O}(\mathbb{C}^n)^a$ lying germwise in $F_\zeta\mathcal{O}_{\mathbb{C}^n,\zeta}^b$ everywhere and satisfying $\|g(z)\| \le \exp\bigl(C\|\operatorname{Im} z\| + C(2 + \log(2 + \|z\|))^D\bigr)$ admits a global holomorphic solution $Fv = g$ on $\mathbb{C}^n$ satisfying the same bound with possibly larger $C', D' \ge 1$ — keeping the dependence on $\|\operatorname{Im} z\|$ strictly linear.
* **[Theorem 1.5](sections/01-intro.tex) (Parametric Global Division with Arbitrary Lipschitz Plurisubharmonic Weights):** For every real parameter tuple $p \in \mathbb{R}^d$ ($d \ge 0$) satisfying the quantitative $\mathcal{R}$-definable separation property ([Definition 1.4](sections/01-intro.tex)), every finite matrix $F(z) = \sum_{\nu=1}^r P_\nu(z)e^{i\langle\lambda_\nu, z\rangle}$ with $P_\nu \in \operatorname{Mat}_{a\times b}(D_{\mathbb{C}}(p)[z])$ and arbitrary (possibly complex) shifts $\lambda_\nu \in D_{\mathbb{C}}(p)^n$ in the restricted-elementary definable closure $D_{\mathbb{C}}(p) = \operatorname{dcl}_{\mathcal{R}}(p) + i\operatorname{dcl}_{\mathcal{R}}(p)$, and every globally Lipschitz plurisubharmonic function $\psi : \mathbb{C}^n \to \mathbb{R}$, global holomorphic division preserves exact coefficient $1$ on $\psi(z)$ while isolating shift-direction growth in $\sum_\nu |\operatorname{Im}\langle\lambda_\nu, z\rangle|$ and a polylogarithmic term $(2 + \log(2 + \|z\|))^{D'}$.
* **[Theorem 1.6](sections/01-intro.tex) (Spectral Synthesis on Translation-Invariant Convex Domains and Exceptional Parameter Dimension):** For $p \in \mathbb{R}^d$ satisfying Definition 1.4, $F$ over $D_{\mathbb{C}}(p)$ with $V := \sum_{\nu=1}^r \mathbb{R}\lambda_\nu$, and any nonempty open convex domain $\Omega$ invariant under $V$ ($\Omega + V = \Omega$):
  1. For real shifts $\lambda_\nu \in D(p)^n$ and $\Omega \subseteq \mathbb{R}^n$, $\overline{T'\mathcal{E}'(\Omega)^b} = \{\ell \in \mathcal{E}'(\Omega)^a : \widehat{\ell} \in I_{\mathrm{loc}}(F;\Omega)\}$, and polynomial-exponential solutions are dense in $\ker T$ in both $C^\infty(\Omega)^a$ and the strong topology of $\mathcal{D}'(\Omega)^a$.
  2. For arbitrary complex shifts $\lambda_\nu \in D_{\mathbb{C}}(p)^n$ and $\Omega \subseteq \mathbb{C}^n$, $T'\mathcal{O}'(\Omega)^b$ is **closed** and equals $\{\ell \in \mathcal{O}'(\Omega)^a : \widehat{\ell} \in I_{\mathrm{loc}}(F;\Omega)\}$, and polynomial-exponential solutions are dense in $\ker(T : \mathcal{O}(\Omega)^a \to \mathcal{O}(\Omega)^b)$.
  3. The separation hypothesis holds automatically for $p = \varnothing$ (covering all parameter-free definable constants in $D_{\mathbb{C}}(\varnothing)$, such as $\pi$, $e$, and $\log 2$), and for every $d \ge 1$ fails only on a universal exceptional set $E_d \subset \mathbb{R}^d$ of Hausdorff dimension $\dim_{\mathrm{H}}(E_d) \le d - 1$ (sharp for the separation hypothesis itself, [Remark 9.2](sections/09-parametric-convex.tex)).
* **[Proposition 1.7](sections/01-intro.tex) (Quasi-Polynomial Univariate Zero Separation):** For any nonzero univariate exponential polynomial $f(z) = \sum_{\nu=1}^r P_\nu(z)e^{i\lambda_\nu z}$ with $P_\nu \in \overline{\mathbb{Q}}[z]$ and $\lambda_\nu \in \overline{\mathbb{Q}} \cap \mathbb{R}$, distinct zeros $z \neq z'$ satisfy $|z - z'| \ge \exp(-C|\operatorname{Im} z| - C(2 + \log(2 + |z|))^D)$.

## Honest scope, priority boundaries, and companion separation

* **Yger's four formulations ([Table 1](sections/01-intro.tex)):**
  * *Yger Conjecture 1.1* (without algebraic coefficients): **false** (already refuted in Yger 2013 via $f_\gamma(z) = \sin(z - \gamma) - \sin(\sqrt{2}z - \gamma)$, noting the misprint in the 2011 preprint text).
  * *Yger Conjecture 1.2* (ideal closedness $I = I_{\mathrm{loc}}$ and slow decrease in $\mathcal{P}_n$): **open / not proved here.** Its bidirectional equivalence with linear-precision separation in $\mathcal{R}$ is studied separately in companion preprint [`2026-12-ehrenpreis-closure-linear-qeg`](../2026-12-ehrenpreis-closure-linear-qeg/) and is neither assumed nor claimed here.
  * *Yger Conjecture 1.3* (spectral synthesis $\overline{I} = I_{\mathrm{loc}}$): **proved in full generality** (Theorems 1.2 and 1.6).
  * *Yger Conjecture 1.4* (Ehrenpreis–Montgomery polynomial zero spacing $|z - z'| \ge c\,e^{-A|\operatorname{Im} z|}(1+|z|)^{-p}$): **open / not proved here**; Proposition 1.7 yields only the weaker polylogarithmic-exponent bound with $D \ge 1$.
* **Additional boundaries:** Failure of quantitative parameter separation at $p \in E_d$ does not imply failure of spectral synthesis over $D_{\mathbb{C}}(p)$; we do not claim that Theorem 1.2 logically requires quantitative exponential geometry; all growth constants and exponents are non-effective (compactness/ultraproduct arguments).
* **Prior work credited:** Schwartz (1947, $n = 1$), Malgrange (1956, single equation), Ehrenpreis (1970, pure PDEs), Gurevich (1975, counterexample for general multivariate convolution pairs), Berenstein–Taylor–Yger (1980–2013, complete intersections, low-rank Baker bounds, formal Ax–Schanuel, cubic rank 3), and Matsubara-Heo (2018, single commensurate shift direction $\Omega + \mathbb{R}e_1 = \Omega$ over generalized rings $\mathcal{H}$, including $\operatorname{Ext}^i = 0$ and hyperfunctions).

## Upstream arithmetic and model-theoretic inputs

* **Schanuel's inequality:** [OpenAI, *Schanuel's Conjecture*, Theorem 1.1](https://github.com/openai/math/blob/0a7d702ba75db81ba09de7600adeefcd637588c1/preprints/Schanuels-conjecture-December-11-2026/build/main.tex) (December 11, 2026, commit `0a7d702b`), together with [QEG I, Corollary 1.10](../2026-12-quantitative-schanuel/).
* **Quantitative definable-constant separation & Noetherian stratification:** [QEG III, Propositions 19.1(ii) and 19.4(ii), Corollary 19.10(i)](../2026-12-semiabelian-exponential-geometry/) (`2026-12-semiabelian-exponential-geometry`).
* **Effective Zilber–Pink & polynomial Chow height enumeration on mixed Shimura varieties:** [OpenAI, *Effective Zilber–Pink for Mixed Shimura Varieties*, Theorem 1.1 and Lemma 2.3](https://github.com/openai/math/blob/0a7d702ba75db81ba09de7600adeefcd637588c1/preprints/Effective-Zilber-Pink-for-mixed-Shimura-varieties-December-11-2026/paper.pdf) (December 11, 2026, commit `0a7d702b`) and [He–Jian, *Deterministic Polynomial-Time Enumeration for Zilber–Pink and André–Oort on Fixed Mixed Shimura Varieties*, Theorem 1.1](../2026-12-mixed-shimura-poly-enum/) (`2026-12-mixed-shimura-poly-enum`).
* **Classical inputs:** van den Dries–Lewenberg (1995), van den Dries (1997, Wilkie's valuation inequality; 1998), Kaplan (2021, Fact 5.19), Buchsbaum–Eisenbud (1973), Pink (1990/2005), Hörmander (1990), Valette (2025).

## Guide to the proof

* **[Section 2](sections/02-overview.tex):** Technical overview with modular dependency diagram (Figure 1), hyperplane normal-jet lifting diagram (Figure 2), and top-down proof assembly of Theorems 1.2 and 1.3.
* **[Section 3](sections/03-prelim.tex):** Function-space notation, restricted elementary structure $\mathcal{R}$, and exact statements of imported upstream theorems.
* **[Section 4](sections/04-two-scale-local.tex):** Two-scale separation via $T$-convex valuations and Wilkie's valuation inequality (Theorem 4.3), definable Weierstrass local matrix division (Lemmas 4.4–4.5), local linear systems, and uniform Artin–Rees stabilization (Corollary 4.9).
* **[Section 5](sections/05-cohomology.tex):** Lipschitz-ball controlled-growth Čech complexes, exactness and prism-homotopy re-indexing (Lemma 5.3, Remark 5.4), finite cohomological dimension (Lemma 5.5), and a self-contained proof of weighted $\bar\partial$-vanishing via Hörmander $L^2$ estimates and elliptic Sobolev regularity (Theorem 5.6).
* **[Section 6](sections/06-arithmetic-hyperplanes.tex):** Logarithmic parameter towers and adjoining one logarithm (Lemma 6.4), split tori as connected mixed Shimura varieties at congruence level $\equiv 1 \pmod 3$ (Proposition 6.5), transcendental parameter spreading for optimal subvarieties (Theorem 6.6), DVR-residue Ax–Schanuel confinement to periodic hyperplanes (Theorem 6.7), and Buchsbaum–Eisenbud analytic kernel generation off finite periodic hyperplane families (Proposition 6.8).
* **[Section 7](sections/07-hyperplane-induction.tex):** Single-hyperplane normal-jet lifting (Lemma 7.3), finite-union filtrations (Lemma 7.4), downward dimension shifting, and vanishing of controlled-growth cohomology $H^q_g(P/Q) = 0$ for all $q > 0$ uniformly across countable copies of $\mathbb{C}^n$ (Theorem 7.1, Corollary 7.2).
* **[Section 8](sections/08-global-synthesis.tex):** Frequency lifting for Theorem 1.3, the explicit Gevrey-class smooth compactly supported multiplier $B(z) = \prod_{j=1}^n\prod_{k=1}^\infty \frac{\sin(z_j/k^2)}{z_j/k^2}$ (Lemma 8.1), Hahn–Banach duality completing Theorem 1.2, and proof of Proposition 1.7.
* **[Section 9](sections/09-parametric-convex.tex):** Shifted-grid Hausdorff dimension bound $\dim_{\mathrm{H}}(E_d) \le d - 1$ (Theorem 9.1, Remark 9.2), self-contained regular witness extraction and relative Schanuel over $D_{\mathbb{C}}(p)$ (Proposition 9.3, Theorem 9.4), pure-polynomial/exponential splitting with external Lipschitz PSH weights $\psi(z)$ (Theorem 1.5), and translation-invariant convex-domain spectral synthesis for $C^\infty$, $\mathcal{D}'$, and $\mathcal{O}$ (Theorem 1.6).
* **[Section 10](sections/10-concluding.tex):** Open problems (Yger's Conjectures 1.2 and 1.4, non-invariant convex domains and hyperfunctions) and verification disclosure.

## Verification & AI assistance

AI-assisted mathematical reasoning tools (including OpenAI's Codex and independent fresh-context large language model referees) were used during proof development, primary-source literature verification, manuscript drafting, and separate section-by-section, full-manuscript, and post-revision technical reviews under human mathematical supervision and responsibility. All cited December 2026 preprints and preprints, theses, surveys, and published articles were checked directly against their primary texts (with explicit versions, commit hashes, and theorem numbers recorded), and classical results were cited from standard published references, without independently re-proving external preprints. This manuscript has not undergone external journal peer review or formal verification in a proof assistant.

## Rebuild

With TeX Live (`pdflatex`, `bibtex`), run in this directory:

```sh
pdflatex -interaction=nonstopmode -halt-on-error main.tex
bibtex main
pdflatex -interaction=nonstopmode -halt-on-error main.tex
pdflatex -interaction=nonstopmode -halt-on-error main.tex
pdflatex -interaction=nonstopmode -halt-on-error main.tex
```

The LaTeX build compiles cleanly with 0 errors, 0 warnings, 0 undefined references/citations, and 0 overfull boxes, producing `main.pdf` (62 pages, distributed here as `2026-12-ehrenpreis-spectral-synthesis-en.pdf`).
