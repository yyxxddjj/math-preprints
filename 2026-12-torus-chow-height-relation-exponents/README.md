# Linear Chow Heights of Optimal Torus Subvarieties and Sharp Integer-Relation Exponents on Exponential Graphs

**Kun He** · Renmin University of China · [hekun2023@ruc.edu.cn](mailto:hekun2023@ruc.edu.cn)

**Wenjie Jian** · Beijing Institute of Technology · [1120233310@bit.edu.cn](mailto:1120233310@bit.edu.cn)

[English preprint · 56 pages](2026-12-torus-chow-height-relation-exponents-en.pdf) · [LaTeX](main.tex) · [Sections](sections/) · [Bibliography](refs.bib) · [Verification script](scripts/verify_lower_bounds.py)

## Main theorems

We establish four quantitative theorems (organized into three pillars) in algebraic-torus Diophantine geometry and exponential geometry, together with matching lower-bound constructions. Every main result is proved unconditionally on unproven linear-separation conjectures (such as the open fixed-formula Property **L** / Property **Z** studied in our companion equivalence paper [`2026-12-ehrenpreis-closure-linear-qeg`](../2026-12-ehrenpreis-closure-linear-qeg/)).

* **[Theorem 1.1](sections/01-intro.tex) & [Corollary 1.2](sections/01-intro.tex) (Linear Chow Heights of Optimal Torus Subvarieties & Logarithmic Parameter Towers):**
  Fix $(m, N_0, D_0, d_0)$. For every locally closed algebraic subset $Y \subset \mathbb{G}_{\mathrm{m}}^m = (\mathbb{C}^\times)^m$ defined over a number field $K$ ($[K:\mathbb{Q}] \le d_0$) by a Boolean formula of length $\le N_0$ in Laurent polynomials of degree $\le D_0$ and absolute logarithmic Weil height $\le L$ ($L \ge 2$), every optimal irreducible relatively closed subvariety $W \in \operatorname{Opt}(Y)$ satisfies
  $$|\operatorname{Opt}(Y)| \le C, \qquad \deg(\overline{W}) \le C, \qquad [K_{\overline{W}} : \mathbb{Q}] \le C, \qquad h_{\mathrm{Chow}}(\overline{W}) \le C L,$$
  with a constant $C$ depending only on $(m, N_0, D_0, d_0)$ (and explicitly *not* bounding the degree of the minimal torsion coset $\langle W \rangle$, which grows with $L$). The same linear-height bound extends to optimal subvarieties over logarithmic parameter towers $T = (\pi, \theta_1, \dots, \theta_b)$ ([Theorem 4.7](sections/04-torus-chow.tex)), tightening the output height from polynomial $L^{O(1)}$ to linear $O(L)$.
* **[Theorem 1.3](sections/01-intro.tex) & [Proposition 1.4](sections/01-intro.tex) (Uniform Power Path Lifting for Arbitrarily Long Test Tables):**
  For fixed finite definable families of bounded arity in the restricted elementary structure $\mathcal{R} = (\mathbb{R}; +, \cdot, \exp|_{[0,1]}, \sin|_{[0,1]}, \cos|_{[0,1]})$ (with parameter $p \in \mathbb{R}^{d_p}$ satisfying polynomial $\mathcal{R}$-separation, unconditional for $p = \varnothing$ by [QEG III, Corollary 19.10(i)](../2026-12-semiabelian-exponential-geometry/)) and *arbitrarily long* finite lists of continuous test functions $\{f_i\}_{i \in I}$ and relatively closed constraints $\{A_j\}_{j \in J}$ of individual budget $(L, M)$, there exist fixed constants $C, D_0 \ge 1$ and $0 < \alpha < \beta < 1$—independent of $L, M, |I|, |J|$—such that at threshold $T \ge C(M + L^{D_0})$, every $z \in D$ admits a single endpoint $y \in D$ reachable from all $v \in D \cap \overline{B}_2(z, e^{-T})$ by $1$-Lipschitz paths $\gamma_v$ of length $\le e^{-\alpha T}$ that preserve every $A_j$ and every sign of $f_i$ and satisfy the uniform-exponent dichotomy $|f_i(v)| \le e^{-T} \Rightarrow f_i(y) = 0 \Rightarrow |f_i(v)| \le e^{-\alpha T}$ and $f_i(y) \neq 0 \Rightarrow \min\{|f_i(v)|, |f_i(y)|\} > e^{-\beta T}$ (with $D_0 = 1$ under linear $\mathcal{R}$-separation). The exceptional parameter set in $\mathbb{R}^{d_p}$ has Hausdorff dimension at most $d_p - 1$ (sharp).
* **[Theorem 1.5](sections/01-intro.tex) & [Corollary 1.6](sections/01-intro.tex) (Sharp Integer-Relation Exponents on Varying Varieties & Exponential Graph Lifting):**
  Fix $(n, d, N_0, D_0, d_0)$ with $1 \le d < n$ and $r := n - d$. For every closed algebraic subset $X \subset \mathbb{C}^n \times T^n$ of dimension $\le d$ defined over a number field of degree $\le d_0$ by $\le N_0$ equations of degree $\le D_0$ and coefficient logarithmic height $\le L$ ($L \ge 2$), every $(w, e^w) \in X$ satisfies $r$ linearly independent homogeneous integer relations $q_1 \cdot w = \cdots = q_r \cdot w = 0$ with
  $$\prod_{i=1}^r (2 + \|q_i\|_\infty) \le C L^{d-1}\bigl(L + 2 + \|\operatorname{Im} w\|_\infty\bigr),$$
  completely independent of $\|\operatorname{Re} w\|_\infty$ and matched up to constants in both regimes $L^d$ and $(2 + \|\operatorname{Im} w\|_\infty)L^{d-1}$. Combining Theorems 1.3 and 1.5 yields uniform-exponent ($0 < \alpha < \beta < 1$) exponential-graph path lifting with sharp short integer relations ([Corollary 1.6](sections/01-intro.tex)).
* **[Theorem 1.7](sections/01-intro.tex) (Exact Logarithm-Free Period Exponent on Fixed Varieties — Vojta-Independent):**
  For any *fixed* closed $\overline{\mathbb{Q}}$-variety $X \subset \mathbb{C}^n \times T^n$ of dimension $\le d < n$ ($r := n - d$), every $(w, e^w) \in X$ satisfies $r$ linearly independent integer relations $q_i \cdot w = 0$ with
  $$\prod_{i=1}^r (2 + \|q_i\|_\infty) \le C_X \begin{cases} 1, & d \le 1,\\ \bigl(2 + \|\operatorname{Im} w\|_\infty\bigr)^{r/(r+1)}, & d \ge 2,\end{cases}$$
  completely free of $\|\operatorname{Re} w\|_\infty$ and of all logarithmic factors. For every $d \ge 2$ and $r \ge 1$, the affine cone over the rational normal curve yields an explicit $\mathbb{Q}$-defined variety $X_{d,r}$ attaining $\prod_{i=1}^r (2 + \|q_i\|_\infty) \gg_{d,r} (2 + \|\operatorname{Im} w\|_\infty)^{r/(r+1)}$ along an infinite sequence of points $(w, e^w) \in X_{d,r}$.

## Dependency boundaries & scope

| Result | Vojta (OpenAI, Thm. B) | EZP (OpenAI, Thm. 1.1) | QEG I (Cor. 1.10) | QEG III (Cor. 19.10(i)) |
|---|:---:|:---:|:---:|:---:|
| **Theorem 1.1** (Linear Chow height) | yes | yes | — | — |
| **Corollary 1.2** (Logarithmic towers) | yes | yes | yes | — |
| **Theorem 1.3 & Prop. 1.4** (Path lifting) | — | — | — | yes (for $p = \varnothing$) |
| **Theorem 1.5** (Varying $X$) | yes | yes | yes | — |
| **Corollary 1.6** (Graph lifting) | yes | yes | yes | yes |
| **Theorem 1.7** (Fixed $X$, exact) | **no** | yes (via [`2026-12-mixed-shimura-poly-enum`](../2026-12-mixed-shimura-poly-enum/)) | yes | **no** |

* **Theorem 1.7 is completely independent of Vojta's inequality and QEG III:** it uses only polynomial height control over fixed tori from [`2026-12-mixed-shimura-poly-enum`](../2026-12-mixed-shimura-poly-enum/) (Theorem 1.1, built on OpenAI's December 11, 2026 *Effective Zilber–Pink for Mixed Shimura Varieties*, Theorem 1.1) and Schanuel's inequality ([QEG I, Corollary 1.10](../2026-12-quantitative-schanuel/)); its rational-normal-curve lower bound is completely unconditional.
* **Non-effective constants:** Multiplicative constants $C, C_X$ and exponents $D_0, \alpha, \beta$ are non-effective (via non-principal ultrapower arguments and OpenAI's truncated Vojta Theorem B).
* **Priority boundary vs. Habegger (2017):** Habegger (*Panoramas et Synthèses* 52, 2017, Theorem 1.1) proves an effective linear height bound outside the $s$-anomalous locus $X^{\mathrm{oa},[s]}$, which excludes non-torsion cosets. Theorem 1.1 bounds *all* optimal subvarieties without excluding cosets; on the $3$-prime $S$-unit curve $\{(p_1, p_2, p_3, t, t+1)\} \subset T^5$ (which is $2$-anomalous), linear Chow height recovers a fixed-support $abc$-type inequality beyond Baker's $O(L^3)$ bound, explaining why truncated Vojta Theorem B is needed.

## Guide to the proof

* **[Section 3](sections/03-prelim.tex):** Records height/Chow conventions, mixed Shimura realization of $T^m$, verified external inputs, and three reusable tools: norm-independent reduced lattice bases with complementary-minor covolumes ([Lemma 3.7](sections/03-prelim.tex)), linear-height preservation via Noetherian parameter stratification and skew-symmetric Chow equations ([Lemma 3.8](sections/03-prelim.tex)), and divisor-matrix finiteness of constant-character lattices ([Lemma 3.9](sections/03-prelim.tex)).
* **[Section 4](sections/04-torus-chow.tex):** Derives bounded-degree nondegenerate $S$-unit height bounds from truncated Vojta Theorem B ([Lemma 4.1](sections/04-torus-chow.tex)), builds the small-height non-principal ultrapower field $k \subset \Omega$ and proves the locus dimension budget ([Lemmas 4.2–4.3](sections/04-torus-chow.tex)), establishes [Theorem 1.1](sections/04-torus-chow.tex) via a flatness-free transcendence-degree enlargement, and extends both linear and polynomial height formats to logarithmic parameter towers ([Definition 4.4](sections/04-torus-chow.tex), [Corollary 4.5](sections/04-torus-chow.tex), [Lemma 4.6](sections/04-torus-chow.tex), [Theorem 4.7](sections/04-torus-chow.tex)).
* **[Section 5](sections/05-path-lifting.tex):** Proves linear dependence on dyadic exponents via Wilkie's valuation inequality ([Theorem 5.1](sections/05-path-lifting.tex)) and the sharp Hausdorff dimension bound ([Proposition 1.4](sections/05-path-lifting.tex)), eliminates arbitrary list lengths to $3^b$-arity boundary endpoints ([Lemma 5.2](sections/05-path-lifting.tex), [Theorem 5.3](sections/05-path-lifting.tex)), and proves [Theorem 1.3](sections/05-path-lifting.tex) via the pointwise radial condition and Zorn $1$-Lipschitz path extension ([Lemma 5.4](sections/05-path-lifting.tex)).
* **[Section 6](sections/06-varying-relations.tex):** Establishes character detection over logarithmic towers ([Proposition 6.1](sections/06-varying-relations.tex)), stopping-rule recording with real-part-only covolumes ([Proposition 6.2](sections/06-varying-relations.tex)), [Theorem 1.5](sections/06-varying-relations.tex) with both matching lower-bound families, and [Corollary 1.6](sections/06-varying-relations.tex).
* **[Section 7](sections/07-fixed-exponent.tex):** Reduces the fixed-variety problem to the critical one-degree-of-freedom regime $(a = r + 1, e = 1, b \ge 2)$ without Vojta ([Section 7.1](sections/07-fixed-exponent.tex)), confines $U_{\mathbb{C}}$ to finitely many fixed Grassmannian points and $\overline{\mathbb{Q}}$-curves ([Lemmas 7.1–7.2](sections/07-fixed-exponent.tex)), slices with a low-height Plücker hyperplane to prove [Theorem 1.7](sections/07-fixed-exponent.tex), and constructs the matching rational-normal-curve cone family.
* **[Section 8](sections/08-concluding.tex):** Summarizes companion interfaces to [`2026-12-ehrenpreis-closure-linear-qeg`](../2026-12-ehrenpreis-closure-linear-qeg/), open problems, and verification disclosures.

## Verification & AI assistance

AI-assisted mathematical reasoning tools (including structured proving workflows and independent fresh-context LLM referees) were used during proof development, verification of primary literature references, manuscript drafting, symbolic verification scripting, and separate section-by-section, full-manuscript, and post-revision technical reviews under human mathematical supervision and responsibility. All cited external preprints (OpenAI's December 11, 2026 preprints `25d68c07` and `0a7d702b`, QEG I, QEG III, `2026-12-mixed-shimura-poly-enum`, Habegger 2017, and Ge `hexagon:2611.01093v1`) were checked directly against their primary texts without independently re-proving external preprints. This preprint has not undergone external journal peer review or formal verification.

## Rebuild & verify lower bounds

With TeX Live (`pdflatex`, `bibtex`), run in this directory:

```sh
pdflatex main.tex && bibtex main && pdflatex main.tex && pdflatex main.tex && pdflatex main.tex
```

This builds `main.pdf` (posted here as `2026-12-torus-chow-height-relation-exponents-en.pdf`). The exact integer/rational verification script for all three sharpness constructions and the $3$-prime $S$-unit $2$-anomalous example uses only Python's standard library:

```sh
python3 scripts/verify_lower_bounds.py
```
