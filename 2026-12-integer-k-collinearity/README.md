# Deterministic Truly Subquadratic Detection of $k$ Collinear Integer Points

**Kun He** · Renmin University of China · [hekun2023@ruc.edu.cn](mailto:hekun2023@ruc.edu.cn)

**Wenjie Jian** · Beijing Institute of Technology · [1120233310@bit.edu.cn](mailto:1120233310@bit.edu.cn)

[English preprint · 62 pages](2026-12-integer-k-collinearity-en.pdf) · [LaTeX](main.tex) · [Macros](macros.tex) · [Sections](sections/) · [Bibliography](refs.bib)

## Question

Fix an integer $k \ge 4$ and a real constant $c \ge 1$.
Given $n$ distinct integer points $P \subseteq \{0,\dots,\lfloor n^c\rfloor\}^2$, does there exist a constant $\varepsilon_{k,c} > 0$ and a deterministic algorithm on an $O(\log n)$-bit word RAM running in worst-case $O(n^{2-\varepsilon_{k,c}})$ time that decides whether some line (including vertical lines) contains at least $k$ points of $P$?
While classical duality and arrangement algorithms solve $k$-collinearity ($k\text{-}\mathrm{Coll}$) in $O(n^2)$ time and recent breakthroughs achieved truly subquadratic algorithms for $k = 3$, the complexity of fixed $k \ge 4$ on polynomially bounded integer grids was highlighted as an open problem by Dutta, Polak, and Schmidt ([`arXiv:2612.35694v1`](https://arxiv.org/abs/2612.35694), p. 2 and Problem 3.3).

## Main results

We resolve the question in the affirmative and deterministically for every fixed $k \ge 4$ and $c \ge 1$, outputting a $k$-point collinear witness whenever one exists, while relying externally only on classical fast integer arithmetic and the Raz–Sharir–de Zeeuw collinear-triple bound:

* **[Theorem 1.2](sections/01-intro.tex) (Deterministic Truly Subquadratic $k$-Collinearity):** For every fixed integer $k \ge 4$ and fixed constant $c \ge 1$, there exists $\varepsilon_{k,c} > 0$ and a deterministic $O(\log n)$-bit word-RAM algorithm running in worst-case time $O_{k,c}(n^{2-\varepsilon_{k,c}})$ on any $n \ge 1$ distinct points $P \subseteq \{0,\dots,\lfloor n^c\rfloor\}^2$ that decides whether some line (including vertical lines) contains at least $k$ points of $P$ and outputs $k$ such points whenever one exists.
* **[Theorem 1.3](sections/01-intro.tex) (Elementary Algorithm for $1 \le c < 3/2$):** For every fixed $k \ge 4$ and $1 \le c < 3/2$, gives a much simpler, completely self-contained deterministic $O_{k,c}(n^{2-\varepsilon'_{k,c}})$-time algorithm that avoids heavy algebraic curve extraction, LLL lattice basis reduction, thin matrix-product data structures, and the Raz–Sharir–de Zeeuw bound.
* **[Theorem 1.4](sections/01-intro.tex) (Prescribed-Spacing Colored Affine Pattern Detection):** For fixed integers $k \ge 3$, $D \ge 1$, and constant $C > 0$, given arbitrary distinct integer positions $t_0,\dots,t_{k-1} \in [-n^C, n^C]$ and $k$ sets $A_i \subseteq ([-n^C, n^C]\cap\mathbb{Z})^D$ of size at most $n$ each, decides whether there exist $a, d \in \mathbb{Q}^D$ ($d \ne 0$) with $a + t_i d \in A_i$ for all $i$ (and outputs a witness) in deterministic time $\widetilde{O}_{k,D,C}(n^{2-\delta_k})$ with $\delta_k = \frac{\alpha_k}{2(k+\alpha_k)}$ and $\alpha_k = (8\cdot 4096^{\lceil\log_2 k\rceil})^{-1}$.
* **Three modular pillars ([Theorems 2.1, 2.2, and 2.3](sections/02-overview.tex)):**
  * *Cross-group and exceptional-pair detection ([Theorem 2.1](sections/02-overview.tex), [Section 4](sections/04-affine-trees.tex)):* Checks exceptional pairs via offline dual-sweep line counting, enumerates signed spanning trees with edge weights from a short step-length list $G$ to fix relative positions along primitive directions, and invokes Theorem 1.4 via a ring-of-primes CRT encoding, deterministic modulus selection (Karatsuba convolution), bounded-output XOR-shift enumeration, and a self-contained fixed-dimensional rectangular $k$-wise product routine.
  * *Factoring-free curve decomposition and short GCD list ([Theorem 2.2](sections/02-overview.tex), [Section 6](sections/06-short-gcd.tex)):* Extracts heavy $\mathbb{Q}$-irreducible curves of degree at most $D$, bounds light cross-group pairs via star counting ([Lemma 5.1](sections/05-small-coords.tex)), builds subquadratic-bit-length congruence records via LLL vanishing polynomials, a $p$-adic Hensel-lifting determinant zero bound, and small-prime CRT multipoint evaluation, and recovers large prime-power GCD factors via factoring-free prime-occurrence sets and recursive layered rescaling.
  * *Within-group $k$-collinearity and degree-$\ge 4$ triple enumeration ([Theorem 2.3](sections/02-overview.tex), [Section 7](sections/07-within-group.tex)):* Certifies complex irreducibility (eliminating degrees $2$ and $3$ immediately for $k \ge 4$), decomposes each sheared degree-$\ge 4$ group into $O_D(1)$ convex chains via Sturm sequences, preserves all equal-slope points, and enumerates all proper ordered collinear triples by charging each positive block-pair query of a deterministic dual implicit rank-search oracle (backed by Schönhage-identity thin matrix-product queries and deterministic affine-sign rectangle decomposition) to a unique triple under Raz–Sharir–de Zeeuw.

## Upstream references & scope boundaries

* **External theorem dependencies:** The proof of Theorem 1.2 relies externally on only two published classical results:
  1. Deterministic $O(s \log^2 s)$ bit-time integer multiplication, Euclidean division, GCD, and extended GCD (Schönhage–Strassen 1971; Schönhage 1971; Möller 2008; von zur Gathen–Gerhard 2013; Harvey–van der Hoeven 2021; Harvey 2025).
  2. The Raz–Sharir–de Zeeuw bound of $O_d(m^{11/6})$ proper ordered collinear triples among $m$ points on a complex irreducible plane curve of degree $d \ge 4$ (*Duke Math. J.* 165(18):3517–3566, 2016, Corollary 6.2).
  Theorems 1.3 and 1.4 are completely self-contained and use neither external theorem.
* **Conceptual inspirations (not invoked as black boxes):** Our self-contained constructions adapt ideas from Dutta, Polak, and Schmidt ([`arXiv:2612.35694v1`](https://arxiv.org/abs/2612.35694)), Kintali ([`hexagon:2612.08020v1`](https://shivakintali.github.io/papers/NEXP.pdf)), Bringmann and Gorbachev ([`arXiv:2612.27091v1`](https://arxiv.org/abs/2612.27091)), Alman and Vassilevska Williams ([`arXiv:2610.06783v1`](https://arxiv.org/abs/2610.06783)), and Yin ([`hexagon:2612.03653v2`](https://hexagonmath.org/2612.03653v2)), reproving every needed integer-coordinate algorithm from first principles.
* **Scope boundaries:** The saving exponent $\varepsilon_{k,c} = \Omega(\min\{2^{-721}, c^{-8} k^{-56}\})$ is purely asymptotic and extraordinarily small, and the hidden $O_{k,c}(\cdot)$ factors grow super-exponentially in $k$ and $c$. Extending $k$-collinearity ($k \ge 4$) to fixed-degree algebraic coordinates or to exact counting of $k$-point lines remains open ([Section 8](sections/08-concluding.tex)).

## Guide to the paper

* **[Section 1](sections/01-intro.tex):** Background, Problem 1.1, main theorems (Theorems 1.2–1.4), comparison table (Table 1), related work, and organization.
* **[Section 2](sections/02-overview.tex):** Barriers for $k \ge 4$, three core mechanisms, architecture diagram (Figure 1), milestone theorems (Theorems 2.1–2.3), and the top-down proof of Theorem 1.2.
* **[Section 3](sections/03-prelim.tex):** Word RAM model, reusable elementary facts (divisor bound, prime lower bound, real Bézout), and the two external theorems.
* **[Section 4](sections/04-affine-trees.tex):** Proof of Theorem 2.1, offline dual-sweep line counting, proof of Theorem 1.4 with ring-of-primes CRT encoding (Figure 2), Karatsuba modulus selection, XOR-shift bounded enumeration, and self-contained rectangular $h$-wise products.
* **[Section 5](sections/05-small-coords.tex):** Star-counting lemma avoiding heavy curves, elementary grid-and-shift $O_D(U^{2/3})$ lattice-point bound, and proof of Theorem 1.3.
* **[Section 6](sections/06-short-gcd.tex):** Proof of Theorem 2.2 with layered rescaling diagram (Figure 3), LLL low-height vanishing polynomials, and factoring-free prime-occurrence sets and 2D congruence partitions.
* **[Section 7](sections/07-within-group.tex):** Complex irreducibility and Sturm convex chains, proof of Theorem 2.3, dual implicit rank-search block-pair oracle, Schönhage-identity thin matrix-product queries, and deterministic affine-sign rectangle decomposition.
* **[Section 8](sections/08-concluding.tex):** Quantitative limitations, three open problems, and preparation note.

## Verification & AI assistance

AI-assisted mathematical reasoning systems (including OpenAI Codex and independent fresh-context LLM reviewers) assisted with proof development, line-by-line verification, primary-source reference checking, manuscript drafting, and separate section-by-section and full-manuscript technical reviews under human mathematical supervision. All proofs are pen-and-paper arguments; no part of this manuscript has undergone external journal peer review or formal verification in a proof assistant.

## Rebuild

With TeX Live (`pdflatex`, `bibtex`), run in this directory:

```sh
pdflatex -interaction=nonstopmode -halt-on-error main.tex
bibtex main
pdflatex -interaction=nonstopmode -halt-on-error main.tex
pdflatex -interaction=nonstopmode -halt-on-error main.tex
```

The manuscript compiles cleanly with 0 errors, 0 warnings, 0 undefined references/citations, and 0 overfull boxes, producing `main.pdf` (62 pages, distributed here as `2026-12-integer-k-collinearity-en.pdf`).
