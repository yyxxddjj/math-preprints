# Algebraic Independence of Central Derivatives of Modular $L$-Functions

**Kun He** · Renmin University of China · [hekun2023@ruc.edu.cn](mailto:hekun2023@ruc.edu.cn)

**Wenjie Jian** · Beijing Institute of Technology · [1120233310@bit.edu.cn](mailto:1120233310@bit.edu.cn)

[English preprint · 46 pages](2026-12-modular-central-derivatives-en.pdf) · [LaTeX](main.tex) · [Sections](sections/) · [Bibliography](refs.bib) · [Verification script](verify_examples.py)

## Main theorems

Fix $k = \overline{\mathbb{Q}} \subset \mathbb{C}$, write $\mathcal{P}_{\mathrm{KZ}} \subset \mathbb{C}$ for the ring of effective Kontsevich–Zagier periods, $\mathcal{P}_{\mathrm{KZ}}^* = \mathcal{P}_{\mathrm{KZ}}[1/(2\pi i)]$, and $F_{\mathrm{KZ}} = \operatorname{acl}_{\mathbb{C}}(\operatorname{Frac}(\mathcal{P}_{\mathrm{KZ}}))$. Let $F_0 \subset F_{\mathrm{KZ}}$ denote the period base field generated (up to algebraic closure) by all comparison matrix entries of pure polarizable realizations, two-weight mixed realizations, and realizations whose nonzero weights are all even (in particular containing $K_{\mathrm{pure}}$, $K_{\mathrm{MT}}$, all logarithms of nonzero algebraic numbers, and all non-critical modular $L$-values).

Define two deduplicated families of central first derivatives (normalized so the center is $s=1$):

* **$\mathcal{D}_2$ (Ordinary simple-zero central derivatives):** $L'(f,1)$ for all normalized cuspidal Hecke newforms $f \in S_2^{\mathrm{new}}(\Gamma_0(N))$ (arbitrary level $N \ge 1$, counted by distinct complex Fourier expansions, including distinct Galois conjugates $f \neq f^\sigma$) with $\operatorname{ord}_{s=1} L(f,s) = 1$.
* **$\mathcal{D}_3$ (Gross–Zagier class group derivatives):** all nonzero $L'(f,\chi,1)$ as $f$ ranges over all normalized weight-$2$ trivial-character newforms (without requiring $L(f,1)=0$), $D < 0$ ranges over negative odd fundamental discriminants in which every prime dividing $N$ splits, and $\chi : \operatorname{Cl}_{\mathbb{Q}(\sqrt{D})} \to \mathbb{C}^\times$ satisfies $\chi^2 \neq 1$, modulo inversion $\{\chi, \chi^{-1}\}$.

Main results:

* **[Theorem 1.2](sections/01-intro.tex) (Joint Algebraic Independence of Central Derivatives and Exponentials):**
  1. The indexed family $\mathcal{D}_2 \cup \mathcal{D}_3$ is jointly algebraically independent over $F_0$.
  2. Every element of $\mathcal{D}_2 \cup \mathcal{D}_3$ belongs to $\mathcal{P}_{\mathrm{KZ}} \subset F_{\mathrm{KZ}}$, and the exponentials $\{\exp(z) : z \in \mathcal{D}_2 \cup \mathcal{D}_3\}$ are jointly algebraically independent over $F_{\mathrm{KZ}}$.
* **[Corollary 1.3](sections/01-intro.tex) (Analytic-Rank-One Elliptic Curves over $\mathbb{Q}$):** Choosing one representative $E$ per $\mathbb{Q}$-isogeny class of elliptic curves over $\mathbb{Q}$ with $\operatorname{ord}_{s=1} L(E,s) = 1$ (including non-$\mathbb{Q}$-isogenous quadratic twists and CM curves), the raw central derivatives $\{L'(E,1)\}$ are jointly algebraically independent over $F_0$, and $\{\exp(L'(E,1))\}$ are jointly algebraically independent over $F_{\mathrm{KZ}}$.
* **[Theorem 1.4](sections/01-intro.tex) (Unification with Non-Critical Modular $L$-Values):** Combining Theorem 1.2 with [Goel, Theorem 1.1](https://hexagonmath.org/pdf/2612.01963v1), the disjoint union $\mathcal{N} \sqcup \mathcal{D}_2 \sqcup \mathcal{D}_3$ of all non-critical modular $L$-values ($w \ge 2$, $m \ge w$) and our central derivatives is jointly algebraically independent over $K_{\mathrm{pure}} \cdot K_{\mathrm{MT}}$.
* **[Theorem 1.5](sections/01-intro.tex) (Exact Weighted Semialgebraic Volume Dimension):** Assigning weight $2$ to $\mathcal{D}_2$ and weight $3$ to $\mathcal{D}_3$, for every finite subset and every nonzero real-algebraic polynomial $P$, $|P(\mathcal{D}_2,\mathcal{D}_3)| \in \mathcal{P}_{\mathrm{KZ}}$ is realized as a compact $\mathbb{R}_{\mathrm{alg}}$-semialgebraic volume of exact dimension $\operatorname{vdeg}(|P(\mathcal{D}_2,\mathcal{D}_3)|) = 1 + \deg_{(2,3)} P$. In particular, $\operatorname{vdeg}(|L'(f,1)|) = 3$ and $\operatorname{vdeg}(L'(f,\chi,1)) = 4$ (the single-value formula $\operatorname{vdeg} = 4$ also holds when $\chi^2 = 1$).
* **[Theorem 1.6](sections/01-intro.tex) (Normalized Central Derivatives, Petersson Norms, and $\pi$-Powers):** For $L'(f,1) \in \mathcal{D}_2$ with positive eigenperiod $\Omega_{+,f}$, $L'(f,1)/\Omega_{+,f} \notin \mathcal{P}_{\mathrm{KZ}}$, and $L'(f,1)/\Omega_{+,f} \in \mathcal{P}_{\mathrm{KZ}}^*$ iff $f$ has CM; in the CM case $\pi^n L'(f,1)/\Omega_{+,f} \in \mathcal{P}_{\mathrm{KZ}} \iff n \ge 1$ with exact volume degree $n+2$. For every nonzero $L'(f,\chi,1)$ (allowing $\chi^2=1$), $L'(f,\chi,1)/(8\pi^2(f,f)) \notin \mathcal{P}_{\mathrm{KZ}}$, and $L'(f,\chi,1)/(8\pi^2(f,f)) \in \mathcal{P}_{\mathrm{KZ}}^*$ (equivalently $L'(f,\chi,1)/(f,f) \in \mathcal{P}_{\mathrm{KZ}}^*$) iff $f$ has CM; in the CM case $L'(f,\chi,1)/(f,f) \in \mathcal{P}_{\mathrm{KZ}}$ has exact volume degree $4$, whereas in the non-CM case it lies outside $\mathcal{P}_{\mathrm{KZ}}^*$.

## Honest scope and priority boundaries

* **Prior work credited:** The single-curve specialization to one analytic-rank-one elliptic curve $E/\mathbb{Q}$ ($\operatorname{vdeg}(|L'(E,1)|)=3$, $L'(E,1)/\Omega_E \notin \mathcal{P}_{\mathrm{KZ}}$, and the $\mathcal{P}_{\mathrm{KZ}}^*$ CM dichotomy) is already due to [Geiger (Dec 15, 2026, Theorems A–B and §15)](https://doi.org/10.5281/zenodo.25254738). Joint algebraic independence across curves, arbitrary-level weight-$2$ newforms and Galois conjugates, Gross–Zagier class group derivatives, Galois separation across discriminants, joint exponential independence, unification with Goel's non-critical $L$-values, and the weighted $(2,3)$ volume-degree law are new.
* **Boundaries:** These results are new consequences of canonical height relations and the Gross–Zagier formula, not a repackaging of a numbered classical conjecture. In particular, this paper does **not** prove the Birch–Swinnerton-Dyer leading-term formula in analytic rank $\ge 2$, nor does it treat higher-order derivatives $L^{(r)}(f,1)$ ($r \ge 2$) or higher-weight central derivatives ($w \ge 4$).

## Dependency boundaries

* **Companion height-relations inputs:** Theorems 1.2 and 1.6 import the canonical height relations and $\mathcal{P}_{\mathrm{KZ}}^*$/$\pi$-power classification from our companion paper *Algebraic Relations among Canonical Heights on Abelian Varieties* (`2026-12-canonical-height-relations`), which builds on [OpenAI's finite-precision comparison theorem (Dec 11, 2026, Theorem 7.6)](https://github.com/openai/math/blob/25d68c071b4859f800ddbe07a3d51f37830104d2/preprints/Effective-Zilber-Pink-for-mixed-Shimura-varieties-December-11-2026/build/main.tex#L2831-L2865) and [Goel's Hodge-theoretic period orbit equality (Theorem 5.2(4))](https://hexagonmath.org/pdf/2612.01785v1#page=20), with zero circularity.
* **Additional period-theoretic inputs:** Theorem 1.2(ii) invokes [Long–Le Blanc, Theorem 8.2](https://hexagonmath.org/pdf/2612.01535v1#page=19) (without Hypothesis G); Theorem 1.4 invokes [Goel, Theorem 1.1](https://hexagonmath.org/pdf/2612.01963v1); Theorem 1.5 uses [Goel, Theorem 5.2(4)](https://hexagonmath.org/pdf/2612.01785v1#page=20) and [twinheterodox, Proposition 2.1](https://hexagonmath.org/pdf/2612.01747v1#page=7).
* **Classical arithmetic inputs:** Gross–Zagier (Invent. Math. 1986), Bump–Friedberg–Hoffstein (Invent. Math. 1990), Atkin–Lehner (1970), Li (1975), Atkin–Li (1978), Shimura (1971, 1976, 1977), Faltings (1983), Wiles / Taylor–Wiles / Breuil–Conrad–Diamond–Taylor (1995–2001), Manin–Drinfeld (1972–1973), Deligne (1974).

## Guide to the proof

* **[Section 3](sections/03-projection.tex):** Proves the Projection Height Independence Lemma (Proposition 3.1), transferring disjointness of irreducible $\overline{\mathbb{Q}}_\ell[G_{\mathbb{Q}}]$-constituents to algebraic independence of projected heights over $F_0$.
* **[Section 4](sections/04-newforms.tex):** Constructs Rosati self-adjoint anemic Hecke projectors $e_f$, verifies properties of $\rho_{f,\jmath}$ (Proposition 4.1), converts Gross–Zagier's formula to absolute heights, and performs auxiliary-field rational Heegner descent via Bump–Friedberg–Hoffstein and Manin–Drinfeld (Proposition 4.2).
* **[Section 5](sections/05-classgroup.tex):** Lifts class group derivatives to $\operatorname{Res}_{H/\mathbb{Q}} J_0(N)_H$ (Lemma 5.1), proves irreducibility and pairwise separation across levels, Galois conjugates, characters, and discriminants via Hermite–Minkowski unramifiedness and global cyclotomic determinants on inertia (Theorem 5.2), proves sharpness of deduplication via exact genus Euler-factor identities (Proposition 5.4), and proves Theorems 1.2, 1.4 and Corollary 1.3.
* **[Section 6](sections/06-volume.tex):** Proves eigenperiod cancellation of $\Omega_{-,f}$, $\sqrt{|D|}$, and $i$ (Proposition 6.1, Corollary 6.2), single- and double-block denominator cancellation (Proposition 6.3), compact semialgebraic realization via piecewise Nash arcs and Darboux grid averaging (Proposition 6.4), and the Deligne cocharacter scaling lower bound (Proposition 6.5), proving Theorem 1.5.
* **[Section 7](sections/07-normalized.tex):** Proves the CM Hodge-support reduction via Weil-restriction adjunction (Lemma 7.1) and the centralizer CM criterion for $A_f$ (Lemma 7.2), proving Theorem 1.6, and illustrates the theorems on `37a1`, `43a1`, and CM quadratic twists $E_5, E_6$.

## Verification & AI assistance

AI-assisted mathematical reasoning tools (including independent fresh-context LLM referees) were used during proof auditing, primary-source literature verification, manuscript drafting, and separate section-by-section, full-manuscript, and post-revision technical reviews under human mathematical supervision and responsibility. All cited classical theorems and December 2026 preprints were checked against their primary texts without independently reproving external arithmetic tensor geometry preprints. This preprint has not undergone external journal peer review or formal verification.

## Rebuild and check

With TeX Live (`pdflatex`, `bibtex`) and Python 3 (standard library only), run in this directory:

```sh
pdflatex -interaction=nonstopmode -halt-on-error main.tex
bibtex main
pdflatex -interaction=nonstopmode -halt-on-error main.tex
pdflatex -interaction=nonstopmode -halt-on-error main.tex
python3 verify_examples.py
```

The LaTeX build compiles cleanly with 0 errors, 0 undefined references/citations, and 0 overfull hboxes, producing `main.pdf` (distributed here as `2026-12-modular-central-derivatives-en.pdf`). The Python script reproduces all arithmetic invariants, folded Mellin positivity lower bounds for `37a1` and `43a1`, point counts for $E_5, E_6$, and genus Euler-factor checks.
