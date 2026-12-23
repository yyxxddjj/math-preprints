# Uniform, Bounded-Read, and Bounded-Codegree Fourier Concentration for DNF Formulas

**Kun He** · Renmin University of China · [hekun2023@ruc.edu.cn](mailto:hekun2023@ruc.edu.cn)

**Wenjie Jian** · Beijing Institute of Technology · [1120233310@bit.edu.cn](mailto:1120233310@bit.edu.cn)

[English preprint · 44 pages](2026-12-mansour-dnf-concentration-en.pdf) · [LaTeX](main.tex) · [Sections](sections/) · [Bibliography](refs.bib) · [Verification script](scripts/verify_dnf_identities.py)

## Main results

This self-contained, unconditional manuscript establishes Fourier concentration theorems in three central regimes surrounding **Mansour's Conjecture** (1994), Lecomte–Tan (FOCS 2021, §§6.1–6.2), and Gajulapalli–Saraogi ([`hexagon:2612.02266v1`](https://hexagonmath.org/2612.02266v1), December 15, 2026, Theorems 1.5 and 1.11 and Open Problem 6.2), without assuming any theorem of external unverified preprints.

* **[Theorem 1.2](sections/01-intro.tex) (Uniform Fourier Concentration for Random Small-Universe DNFs):** Let $w \ge 1$, $m \ge w$, and $s = 2^w$, covering the $m = w^2$ small-universe challenge of Lecomte–Tan (§6.2) and the monotone Talagrand random DNF model of Lee (COLT 2010). Under either (i) arbitrary fixed supports of size $w$ with independent uniform literal signs, or (ii) arbitrary prescribed (or jointly distributed) positive-literal counts $(l_1,\dots,l_s) \in \{0,\dots,w\}^s$ with independent uniform disjoint supports $(P_i, N_i)$, there is an absolute constant $C > 0$ such that, with probability at least $1 - O(s^{-1/2})$ (improving to $1 - \exp(-\Omega(\sqrt{s}))$ when $m = w^2$), the *same* random formula simultaneously satisfies $\sum_{S \notin \cA} \widehat{f}(S)^2 \le \varepsilon$ for some $|\cA| \le s^{C\log_2(1/\varepsilon)}$ across *every* $\varepsilon \in (0, 1/2]$.
* **[Theorem 1.3](sections/01-intro.tex) & [Corollary 1.4](sections/01-intro.tex) (Bounded-Read Arbitrary-Width DNFs, $\varepsilon$ Removed from the Base):** For every arbitrary-width read-$k$ DNF formula of size at most $s \ge 2$ ($1 \le k \le s$) and every $\varepsilon \in (0, 1/2]$, there exists $\cA \subseteq 2^{[n]}$ with $\sum_{S \notin \cA} \widehat{f}(S)^2 \le \varepsilon$ and
  $$\log_2 |\cA| \le O\!\Bigl(\log_2(1/\varepsilon)\bigl[L + \log_2(2k)\log_2(2L)\bigr]\Bigr), \qquad L = \lceil \log_2(2s) \rceil.$$
  In particular, for every fixed $c > 0$ and $k \le s^{c/\log_2(2L)}$, strong Mansour concentration $s^{O_c(\log_2(1/\varepsilon))}$ holds for *all* $\varepsilon \in (0, 1/2]$, including $\varepsilon = s^{-\omega(1)}$.
* **[Theorem 1.5](sections/01-intro.tex) & [Corollary 1.6](sections/01-intro.tex) (Worst-Case Deterministic DNFs with Bounded Pairwise Codegree):** Fix $K \ge 1$. For every arbitrary-width $s$-term DNF ($s \ge 2$) in which every pair of distinct variables co-occurs in at most $K$ terms (with unrestricted individual variable read) and every integer $1 \le r \le L$, there exists $\cA \subseteq 2^{[n]}$ with $\sum_{S \notin \cA} \widehat{f}(S)^2 \le 2^{-r}$ and
  $$\log_2 |\cA| \le O_K\!\bigl(Lr + r^2 \log_2^3(2L)\bigr).$$
  Consequently, this class satisfies weak Mansour concentration, strong Mansour concentration whenever $\varepsilon \in (0,1/2]$ obeys $\log_2(1/\varepsilon) \le c_0 L / \log_2^3(2L)$, Fourier Shannon entropy $H[\widehat{f}^2] = O_K(\log s)$, and polynomial-time uniform-distribution agnostic learning with membership queries at constant accuracy.

## Attribution & scope boundaries

All proofs are completely self-contained and cite only established peer-reviewed literature (Håstad 1986/1987, McDiarmid 1989, Janson 1990, Finner 1992, Linial–Mansour–Nisan 1993, Gopalan–Kalai–Klivans 2008, O'Donnell 2014, Tal 2017, Lecomte–Tan 2021). Section 1.2 details exact comparisons with Gajulapalli–Saraogi (`hexagon:2612.02266v1`): Theorem 1.2 strengthens fixed-$\varepsilon$ asymptotic $1 - o(1)$ concentration to a single quantitative high-probability event uniform over all $\varepsilon \in (0,1/2]$ (without producing the deterministic moment certificate or counting interval of `GS26, Theorem 1.11`); Theorem 1.3 builds on the random half-restriction and two-half recombination architecture of `GS26, Section 3` while eliminating width truncation to remove $\varepsilon$ from the base; and Theorem 1.5 answers the worst-case pairwise-codegree question of `GS26, Open Problem 6.2`.

Both the strong and weak forms of Mansour's conjecture for general worst-case deterministic DNFs—including worst-case width-$w$ formulas of size $s = 2^w$ on $m = w^2$ variables—remain open.

## Guide to the paper

* **[Section 1](sections/01-intro.tex):** Problem history, main theorems and corollaries, comparison table (Table 1), attribution to prior and contemporaneous work, and honest scope boundaries.
* **[Section 2](sections/02-overview.tex):** Self-contained technical overview of all three proof engines, with summary diagram (Figure 1) and bounded-codegree proof architecture (Figure 2).
* **[Section 3](sections/03-prelim.tex):** Walsh–Fourier conventions, spectral-norm truncation, restriction marginal Parseval identities, coordinate-wise Hölder integration (Lemma 3.2), and scaled statements of the external theorems used.
* **[Section 4](sections/04-random-dnf.tex):** Proof of Theorem 1.2 via centered orthogonal decomposition with $2^{|I|}$-weighted truncation, complex-strip analytic vector approximation via iterated Jackson convolution and Chebyshev spectral-norm bounds, and McDiarmid Hamming-distance amplification.
* **[Section 5](sections/05-bounded-read.tex):** Proof of Theorem 1.3 and Corollary 1.4 via the Support-Union BFS Encoding Lemma (Lemma 5.2), extra-long / attached / detached half-restriction component classification, weighted exponential-moment domination (Lemma 5.4), anchor-union survival control, two-half recombination, and Tal's gate-count level-$j$ $\ell_1$ bound.
* **[Section 6](sections/06-bounded-codegree.tex):** Proof of Theorem 1.5 and Corollary 1.6 via heavy-literal peeling and positive-literal Janson load control (Lemma 6.1), high-load pool separation, $\le 2K$ near-neighbor shortened local witnesses and raw hit-count high moments (Proposition 6.2), Bonami–Beckner hypercontractive $L_p$-interpolation product control (Proposition 6.3), two-direction recombination, and prefix-free dyadic entropy summation.
* **[Section 7](sections/07-concluding.tex):** Four open problems, finite sanity-check script summary, and verification/AI-assistance disclosure.

## Verification & AI assistance

AI-assisted mathematical reasoning tools (including structured proving workflows and independent fresh-context large language model referees) assisted with proof exploration, line-by-line first-principles verification, primary-source literature checking, finite sanity-check scripting (`scripts/verify_dnf_identities.py`), manuscript drafting, and separate section-by-section and full-manuscript technical reviews under human mathematical supervision and responsibility. All cited classical papers and recent preprints (including `hexagon:2612.02266v1`) were checked directly against their primary texts without assuming unverified external preprints as prerequisites. All proofs are pen-and-paper arguments corroborated on finite test suites by the accompanying Python script; no part of this manuscript has been formally verified in a proof assistant (such as Lean 4), and this manuscript has not undergone external journal peer review.

## Rebuild and verification

With TeX Live (`pdflatex`, `bibtex`), run in this directory:

```sh
pdflatex -interaction=nonstopmode -halt-on-error main.tex
bibtex main
pdflatex -interaction=nonstopmode -halt-on-error main.tex
pdflatex -interaction=nonstopmode -halt-on-error main.tex
```

The manuscript compiles with 0 errors, 0 warnings, 0 undefined references/citations, and 0 overfull/underfull boxes, producing `main.pdf` (44 pages, distributed here as `2026-12-mansour-dnf-concentration-en.pdf`).

To run the accompanying finite sanity-check script (Python 3 standard library only, with assertions enabled):

```sh
python3 scripts/verify_dnf_identities.py
```
