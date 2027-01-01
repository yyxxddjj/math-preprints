# Horizontal Growth of Hecke Fields in Hida Families: Totally Real Counterexamples, Joint Transcendence, and a Pointwise Descent Criterion

**Kun He** · Renmin University of China · hekun2023@ruc.edu.cn

**Wenjie Jian** · Beijing Institute of Technology · 1120233310@bit.edu.cn

[Read the paper](hida-horizontal-hecke-fields-en.pdf) · [Source ZIP](hida-horizontal-hecke-fields-en-source.zip) · [LaTeX source](main.tex) · [References](refs.bib) · [Finite checks](verify.py)

## Result and scope

This preprint settles Haruzo Hida's single-prime horizontal growth conjectures for Hecke fields along $p$-ordinary and nearly $p$-ordinary analytic families of modular and Hilbert modular forms ([Hida, JAMS 24 (2011), Conjecture 3.4](https://doi.org/10.1090/S0894-0347-2010-00680-7); [Hida, Contemp. Math. 614 (2014), Conjecture 3.2](https://doi.org/10.1090/conm/614/12251); [Hida, Simons Symposia (2016), p. 133 and Conjecture 3.5](https://doi.org/10.1007/978-3-319-41424-9_4)), cleanly separating purely classical disproofs from positive transcendence and growth theorems that invoke OpenAI's arithmetic tensor curve preprints:

1. **Purely classical counterexamples over totally real fields (Theorem 1.2, Section 3).** Over $p = 11$ with $K = \mathbb{Q}(\mu_{11^\infty})$ and $g(X) = X^3 - 10X + 5$:
   - *(Sextic Galois field, parallel weight $2$.)* Over the totally real $S_3$-splitting field $F$ of $g$, at the unique prime $\mathfrak{q} \mid 5$ ($(e,f) = (3,2)$, $\mathrm{N}\mathfrak{q} = 25$), base-changing the $11$-ordinary family of $E : y^2 = x^3 + 25x + 25$ produces a non-CM fixed-central-character nearly ordinary component $\mathbb{I}$ with $\mathfrak{q} \nmid 11\mathfrak{n}$ carrying an infinite parallel weight-$2$ horizontal set $A$ where every $\Pi_{P,\mathfrak{q}}$ is an unramified principal series, yet $a(\mathfrak{q}, f_P) = -10$ and both Hecke roots equal $-5 \in \mathbb{Z}_{11}^\times$, refuting Hida (2016) Conjecture 3.5 and p. 133.
   - *(Totally real cubic field, parallel weight $4$, tame level $1$, single $11$-adic place.)* Over $F_0 = \mathbb{Q}(\alpha)$ ($g(\alpha) = 0$), with unique $\mathfrak{p} \mid 11$ (inert, $f = 3$) and unique $\mathfrak{q}_0 \mid 5$ ($(e,f) = (3,1)$, $\mathrm{N}\mathfrak{q}_0 = 5$), descending from an explicit weight-$4$ eta-quotient newform $f_- \in S_4^{\mathrm{new}}(\Gamma_0(25))$ yields a tame-level-$1$ component $\mathbb{I}$ carrying no CM classical arithmetic points whatsoever (every classical point with $k(P) \ge 1$ has even weight $k_\sigma \ge 2$) and an infinite horizontal sequence $A_{\mathrm{bc}}$ where $\Pi_{P,\mathfrak{q}_0}$ is unramified principal series with constant Hecke polynomial $T^2 + 125$, distinct nonzero roots $\pm 5\sqrt{-5} \in \mathcal{O}_{\overline{\mathbb{Q}}_{11}}^\times$, and $M_{A_{\mathrm{bc}}}^{(\mathfrak{q}_0)}(\mathcal{F}) = K(\sqrt{-5})$ of degree $2$ over $K$, refuting the first equivalence of Hida (2014) Conjecture 3.2 and Hida (2016) Conjecture 3.5.
   - *(Completely split $p$.)* Replacing $g(X)$ by $X^3 - 30X + 30$ (discriminant $83700$, roots $2, 3, 6 \bmod 11$) yields analogous counterexamples in which $p = 11$ splits completely.
2. **Purely classical tame-level $U_\ell \equiv 0$ obstruction over $\mathbb{Q}$ (Theorem 1.3, Section 3.3).** Twisting the $11$-ordinary Hida family of Ramanujan's $\Delta$-function by $\eta = (\frac{\cdot}{5})$ produces a primitive tame-level-$25$ non-CM component whose specializations are all principal series at $5$ yet satisfy $U_5 \equiv 0$, refuting the literal wording of Hida (2011) Conjecture 3.4 when $\ell \mid N$ is allowed without requiring $U_\ell \not\equiv 0$.
3. **Joint algebraic independence and full resolution over $\mathbb{Q}$ (Theorems 1.4 and 1.5, Sections 4–5).** For odd $p$ and any non-CM ordinary component $\mathbb{I}$ of tame level $N$ over $\mathbb{Q}$, on every dominant geometric branch the family $\{a_p, \partial a_p\} \cup \{a_\ell, \partial a_\ell : \ell \nmid Np\}$ is jointly algebraically independent over $\mathcal{D} = \mathbb{C}_p(w, (1+T)^s : s \in \mathbb{Z}_p)$ (with each good trace pair replaceable by a Hecke root pair, and extending to distinct affine weight shifts). This resolves Hida (2011) Conjecture 3.4 for every good prime together with joint fixed-polynomial and uniformly bounded pointwise-varying polynomial growth, and establishes the exact three-way equivalence for every prime $\ell \neq p$ (CM, square-integrable at $\ell$, or $\ell \mid N$ with $U_\ell \equiv 0$).
4. **Exact pointwise descent criterion over totally real fields (Theorem 1.6 and Corollary 1.7, Sections 6–7).** For any totally real field $F$, any prime $p$ (odd or even), fixed regular weight $\kappa$, and good prime $\mathfrak{q} \nmid \mathfrak{n}p$, let $F_*(P) \subseteq F$ be the minimal projective descent field of $\overline{R}_P$ and set $d(P,\mathfrak{q}) = \dim_{\overline{\mathbb{Q}}_p}(\operatorname{Ad}^0 A_{*,P})^{G_{F_*(P)_{\mathfrak{q}_*}}} \in \{0,1,3\}$. Classically (without ATC), $d(P,\mathfrak{q}) = 0$ forces finitely many values in total and can occur only when $e(\mathfrak{q}/\mathfrak{q}_*) > 1$ (in particular, only for $\mathfrak{q} \mid \operatorname{disc}(F)$). Via ATC, $d(P,\mathfrak{q}) > 0$ forces cofinite degree growth $[K(a(\mathfrak{q}, f_P)):K] \to \infty$, confirming Hida's single-prime expectation whenever $e(\mathfrak{q}/\mathbb{Q}) = 1$ and characterizing arbitrary infinite subsets $A = A_0 \sqcup A_+$.
5. **Mixed-sequence refutation of the final sentence of Hida (2014) Conjecture 3.2 (Theorem 1.8, Section 8).** On the same tame-level-$1$ cubic component $\mathbb{I}$ of Theorem 1.2(ii), combining $A_{\mathrm{bc}} \subseteq A_0$ with a second infinite sequence $A_{\mathrm{new}} \subseteq A_+$ constructed via a Frobenius-non-invariant linear functional on $\mathcal{O}_{(F_0)_{\mathfrak{p}}}$ yields an infinite set $A = A_{\mathrm{bc}} \cup A_{\mathrm{new}}$ with $[M_A^{(\mathfrak{q}_0)}(\mathcal{F}):K] = \infty$ while $[K(a(\mathfrak{q}_0, f_P)):K] = 1$ on $A_{\mathrm{bc}}$.

Scope boundaries: This paper addresses only *horizontal* growth (fixed weight, varying $p$-power character); Hida's *vertical* conjectures ([Hida 2011, Conjectures 3.1 and 8.1](https://doi.org/10.1090/S0894-0347-2010-00680-7)) remain open. Our positive horizontal growth theorems yield cofinite-filter divergence without an effective rate in terms of the conductor. Theorems 1.4 and 1.5 assume $p$ odd, whereas Theorem 1.6 applies to every prime $p$.

## Main dependencies

**Theorems 1.2, 1.3, and 1.6(i)** (as well as the CM and square-integrable finiteness directions of Theorem 1.5(iii)) are **completely classical and independent** of OpenAI's arithmetic tensor curve preprints, relying only on modularity of rational elliptic curves ([BCDT 2001](https://doi.org/10.1090/S0894-0347-01-00370-8)), solvable base change/descent ([BLGGT 2014 / arXiv:1010.2561v4](https://arxiv.org/abs/1010.2561)), explicit modular forms ([Allen et al. 2020](https://doi.org/10.2140/involve.2020.13.879); [Martin 2005](https://arxiv.org/abs/math/0306128); [Loeffler–Weinstein 2012](https://arxiv.org/abs/1008.2796)), Tate curves ([Silverman 2009]), and Hida's control theorems ([Hida 2011, 2014, 2016]).

**Theorems 1.4, 1.5 (positive direction), 1.6(ii), Corollary 1.7, and the infinitude of $M_A^{(\mathfrak{q}_0)}(\mathcal{F})$ in Theorem 1.8** invoke specific theorems from OpenAI's December 30, 2026 arithmetic tensor curve preprints, pinned to [commit `a2bbc6fd79ca59f967fa6599169d1e688ca75185`](https://github.com/openai/math/tree/a2bbc6fd79ca59f967fa6599169d1e688ca75185):
- [Part XIII: Mixed reciprocity and the Bloch–Kato conjecture](https://github.com/openai/math/blob/a2bbc6fd79ca59f967fa6599169d1e688ca75185/preprints/The-arithmetic-tensor-curve-December-30-2026/XIII/paper.pdf), Proposition 2.1, Lemma 2.3, Proposition 2.4, Theorem 2.5, Proposition 3.1, Proposition 4.1, and Theorem 4.3.
- [Part XV.A: Signed special values of Artin $L$-functions](https://github.com/openai/math/blob/a2bbc6fd79ca59f967fa6599169d1e688ca75185/preprints/The-arithmetic-tensor-curve-December-30-2026/XV.A/paper.pdf), eq. (2.10) and Proposition 2.4.
- [Part XXIX: Periods, special values, and the choice of arithmetic tensor curve](https://github.com/openai/math/blob/a2bbc6fd79ca59f967fa6599169d1e688ca75185/preprints/The-arithmetic-tensor-curve-December-30-2026/XXIX/paper.pdf), Theorem 9.2, Theorem 42.3, §42.4, Theorem 43.1, Lemma 43.2, Corollary 43.5, Lemmas 50.2, 50.4, 52.4, Definition 52.3, and Lemma 65.1.

## Building and checking

Use a standard TeX Live installation with `pdfLaTeX` and `BibTeX` (or `latexmk`). Run the following in the directory containing `main.tex`. No external downloads or private files are required.

```sh
latexmk -pdf -interaction=nonstopmode -halt-on-error main.tex
```

The output is `main.pdf` (55 pages). The distributed PDF is named `hida-horizontal-hecke-fields-en.pdf`.

The standalone verification script `verify.py` uses only the Python 3 standard library:

```sh
python3 verify.py
```

It independently verifies the discriminants and mod-$11$ reductions of $X^3 - 10X + 5$ and $X^3 - 30X + 30$, the point counts of $E : y^2 = x^3 + 25x + 25$ over $\mathbb{F}_{11}$ and of $Y^2 = X^3 + 1$ over $\mathbb{F}_{25}$, the eta-quotient basis $A_0, \dots, A_4$ of $S_4(\Gamma_0(25))$, the $T_2$ matrix and eigenforms $f_-, f_+$ (including $f_- \equiv A_0 - A_4 \pmod 3$ and $f_+ = f_- \otimes (\frac{\cdot}{5})$ through $q^{550}$), and Ramanujan's $\Delta$ through $q^{11}$ ($a_{11}(\Delta) = 534612 \equiv 1 \pmod{11}$).

## AI usage and verification status

Large language models assisted at distinct stages of this work: Codex participated in developing the underlying research drafts, proof explorations, and initial verification scripts, while Gemini participated in checking the mathematical arguments, cross-checking citations against primary sources, expanding `verify.py`, and drafting and reviewing the English LaTeX manuscript. This preprint has not undergone external peer review or machine-checked formal verification.
