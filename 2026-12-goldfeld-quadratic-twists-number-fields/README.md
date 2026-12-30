# The Rank Distribution of Quadratic Twists of Elliptic Curves over Arbitrary Number Fields

**Kun He** · Renmin University of China · [hekun2023@ruc.edu.cn](mailto:hekun2023@ruc.edu.cn)

**Wenjie Jian** · Beijing Institute of Technology · [1120233310@bit.edu.cn](mailto:1120233310@bit.edu.cn)

Preprint · 30 December 2026

[Read the paper (61 pages)](2026-12-goldfeld-quadratic-twists-number-fields-en.pdf) · [Main TeX file](main.tex) · [Sections](sections/) · [Bibliography](refs.bib) · [Source ZIP](2026-12-goldfeld-quadratic-twists-number-fields-en-source.zip) · [Finite checks](verify.py)

## Beyond the mod-2 barrier over totally imaginary fields

Over $\mathbb{Q}$, Smith determined the $2^\infty$-Selmer corank distribution of quadratic twists of all elliptic curves, and identified in [Smith (2025), Remark 1.19](https://arxiv.org/pdf/2503.17619v1) the obstruction over general number fields: the mod-$2$ framework requires that $-1$ is not a sum of two squares in $F$ and that $F$ contains no imaginary quadratic subfield (both automatic whenever $F$ has a real embedding), leaving open totally imaginary fields, curves with complex multiplication defined over $F$, and curves with extra mod-$2$ automorphisms—epitomized by $E \colon y^2 = x^3 - x$ over $F = \mathbb{Q}(i)$.

This self-contained manuscript removes all restrictions on the base number field $F$ and the elliptic curve $E/F$. First, an internalized $2$-adic cross Cassels–Tate argument eliminates Mordell–Weil rank $\ge 3$ and compresses rank $2$ to a unique nilpotent mod-$2$ graph $y = Nx$ ($N^2 = 0$, $N \neq 0$). Second, a mod-$4$ double-point difference engine on a mixed isogeny abelian surface $A_U$ extracts the second $2$-adic bit invisible to mod-$2$ pairings via an exact global $\mu_4$-preimage (retaining nontrivial $\chi_{\mathrm{cyc}} \bmod 4$) and a quadratic commutator correction that cancels the unknown local-lift linear form identically.

## Main results

- **[Theorem 1.1](sections/01-intro.tex#L44-L57) (Zero density of rank $\ge 2$ and uniform exponential moments):** For every number field $F$ and every elliptic curve $E/F$, ordered by conductor norm $\operatorname{N}\mathfrak{f}(\chi) \le H$ (equivalently relative discriminant norm $\operatorname{N}\mathfrak{d}(F_\chi/F) \le H$) or by minimal integral square-class representative norm $\operatorname{N}_{\min}([d]) \le H$, we have $\lim_{H\to\infty} \mathbb{P}\{r_\chi \ge 2\} = 0$ and $\sup_{H\ge 2} \mathbb{E}[e^{t r_\chi}] < \infty$ for every fixed $t \in \mathbb{R}$.
- **[Theorem 1.2](sections/01-intro.tex#L72-L99) (Exact algebraic and analytic rank distribution):** With density one, $r_\chi = a_\chi = b_\chi := (1 - w(E^\chi/F))/2$, and for every fixed $t \in \mathbb{R}$ and $s > 0$, $\mathbb{E}[e^{t r_\chi}] \to 1 - \delta + \delta e^t$ and $\mathbb{E}[r_\chi^s] \to \delta$ (and identically for $a_\chi$ and for joint moments of fixed finite families $E_1,\dots,E_m/F$), where $\delta = \delta(E/F)$ is given by an explicit finite local root-number product (and analogously $\delta_{\min}(E/F)$ via [Proposition 9.2](sections/09-applications.tex#L36-L85) in minimal integral representative order).
- **[Theorem 1.3](sections/01-intro.tex#L104-L120) (CM curves, full Mordell–Weil groups, and cubic polynomials):** If $E$ has CM defined over $F$ (e.g., $y^2 = x^3 - x$ over $\mathbb{Q}(i)$), then $L(E^\chi/F,1) \neq 0$, $E^\chi(F) = E(F)[2]$, and $E(F_\chi) = E(F)$ for $100\%$ of quadratic twists. For general $E/F$, the density of quadratic extensions with $E(F_\chi) = E(F)$ is $1 - \delta(E/F)$, and the density of square classes represented by a separable cubic $f(x)$ equals $\delta(E/F)$.
- **[Proposition 1.4](sections/01-intro.tex#L137-L154) (Correction of KMR Example 7.13 and three-way ordering comparison for `38B1` over $\mathbb{Q}(i)$):** For $E \colon y^2 + xy + y = x^3 + x^2 + 1$ over $\mathbb{Q}(i)$, the explicit point $P = (-3, 1+4i)$ has infinite order and $w(E/\mathbb{Q}(i)) = -1$ (correcting the printed $r(1_F) = 0$ in [Klagsbrun–Mazur–Rubin, Example 7.13](https://arxiv.org/pdf/1111.2321v4)). The resulting limiting odd-rank probabilities are **$1087/2172$** (conductor / relative discriminant norm order) and **$2177/4344$** (minimal integral representative norm order), compared with the corrected odd-root-number density **$23/32$** in the KMR maximal-ramified-prime ordering $\mathcal{C}(\mathbb{Q}(i), X)$.

## Ordering boundary and layered external inputs

- **Ordering boundary:** Our theorems apply to conductor norm, relative discriminant norm, and minimal integral square-class representative norm orderings. **We explicitly do not claim to resolve [Klagsbrun–Mazur–Rubin, Conjecture 7.12](https://arxiv.org/pdf/1111.2321v4) in its original maximal-ramified-prime ordering $\mathcal{C}(F, X)$.**
- **Layer 1 (Zero density $\mathbb{P}\{r_\chi \ge 2\} \to 0$ and uniform exponential moments, Theorem 1.1):** Uses [Smith I](https://arxiv.org/pdf/2207.05674v2), [Smith II](https://arxiv.org/pdf/2207.05143v2), [Morgan–Smith](https://arxiv.org/pdf/2103.08530v3), [Grenié–Molteni (2019)](https://arxiv.org/pdf/1709.07609v3), and OpenAI's [Extended Riemann Hypothesis for Dedekind zeta functions (December 11, 2026, Theorem 1.1, p. 1)](https://raw.githubusercontent.com/openai/math/0364b3e06d1c3b91010358658966a9ae79491f15/preprints/The-extended-Riemann-hypothesis-for-Dedekind-zeta-functions-December-11-2026/paper.pdf) at commit `0364b3e06d1c3b91010358658966a9ae79491f15`. Requires neither finiteness of Tate–Shafarevich groups nor BSD. All $2$-adic cross Cassels–Tate reductions, nilpotent compression, and mod-$4$ difference arguments are proved self-containedly in Sections 3–8.
- **Layer 2 (Exact algebraic rank $r_\chi = b_\chi$ and moments, Theorems 1.2–1.3):** Adds OpenAI's [Finiteness of Tate–Shafarevich groups of abelian varieties over number fields (December 19, 2026, Theorem 1.1, p. 1)](https://raw.githubusercontent.com/openai/math/0364b3e06d1c3b91010358658966a9ae79491f15/preprints/Finiteness-of-Tate-Shafarevich-groups-of-abelian-varieties-over-number-fields-December-19-2026/paper.pdf) (rev. `0364b3e06d1c`), the parity theorem of Dokchitser–Dokchitser (*Ann. of Math.* 172, 2010) and [Dokchitser (2013, Theorem A)](https://arxiv.org/pdf/1009.5389v2), Wood (*Compositio Math.* 146, 2010; Corrigendum 156, 2020), and [Cowland Kellock–Dokchitser (2023)](https://arxiv.org/pdf/2303.07883).
- **Layer 3 (Analytic rank $a_\chi = r_\chi = b_\chi$ and central non-vanishing $L(E^\chi/F,1)\neq 0$, Theorems 1.2–1.3):** Adds OpenAI's [Artin twists and the equivariant Birch and Swinnerton-Dyer conjecture (December 25, 2026, family 387, paper VIII, Definition 7.1 and Theorem 7.2, p. 32)](https://raw.githubusercontent.com/openai/math/0364b3e06d1c3b91010358658966a9ae79491f15/preprints/Artin-twists-and-the-equivariant-Birch-and-Swinnerton-Dyer-conjecture-December-25-2026/paper.pdf) (rev. `0364b3e06d1c`).

## Review and methodology disclosure

AI systems assisted extensively with proof exploration, independent line-by-line verification, literature cross-checking, Python finite checks, and manuscript drafting. Three independent fresh-context AI referees conducted two full rounds of section-level and full-manuscript cross-review before final compilation. We verified the exact statements, hypotheses, and page anchors of all cited external theorems without independently reproducing their internal proofs. This preprint has not undergone external human peer review or formal verification.

## Rebuilding and verification

The source archive contains `main.tex`, `macros.tex`, `refs.bib`, `sections/`, and `verify.py`. With a standard TeX Live installation (`pdflatex`, `bibtex`, `latexmk`):

```sh
latexmk -pdf -interaction=nonstopmode -halt-on-error main.tex
```

To run the standalone finite algebraic, cohomological, and local arithmetic verification suite (Python 3 standard library only):

```sh
python3 verify.py
```

This checks the `38B1` mod-5 point order and dyadic conductor stratification in $\mathbb{Z}_2[i]$, the three odd-rank probabilities (`1087/2172`, `2177/4344`, `23/32`), the 480-simplex coboundary differential identity, the $192\times 4096$ local $(\mathbb{Z}/4)^2$ commutator test, the 384-trial old-prime overlap cancellation, the 120-trial nested commutator cancellation, and the exhaustive $M_2(\mathbb{F}_2)$ / mod-$8$ involution enumeration.
