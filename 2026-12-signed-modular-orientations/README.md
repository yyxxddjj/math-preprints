# Signed Modular Orientations from $q+2$ Frame Bases

**Kun He** · Renmin University of China · [hekun2023@ruc.edu.cn](mailto:hekun2023@ruc.edu.cn)

**Wenjie Jian** · Beijing Institute of Technology · [1120233310@bit.edu.cn](mailto:1120233310@bit.edu.cn)

[English preprint · 27 pages](2026-12-signed-modular-orientations-en.pdf) · [LaTeX](main.tex) · [Sections](sections/) · [Bibliography](refs.bib) · [Verification script](scripts/verify_signed_orientations.py)

## Main results

This self-contained manuscript addresses Amir Jafari's **Signed Modular Nash–Williams Conjecture** ([`hexagon:2612.05082v1`, Conjecture 1.1](https://hexagonmath.org/2612.05082v1)), which asks whether for every odd integer $q \ge 3$, $q$ edge-disjoint frame bases in a signed graph suffice for strong $\mathbb{Z}_q$-connectivity (realizing every compatible boundary $\beta \in \operatorname{im}(B \bmod q)$ by a sign vector $s \in \{-1, 1\}^E$). Previously, the conjecture was known for $q = 3$, for general odd $q$ only under the restriction $\nu_-(G) \le 2$ on pairwise anticomplete negative cycles, and with $2(q-1)$ bases for odd primes $q$.

* **[Theorem 1.2](sections/01-intro.tex) (Rank-Density Criterion with $p = q + 2$):** Let $q \ge 3$ be any odd integer (prime or composite) and set $p = q + 2$. For any finite signed multigraph $G = (V, E, \sigma)$ allowing parallel edges, loops, and half-edges, with integer incidence matrix $B \in \mathbb{Z}^{V \times E}$, frame-matroid rank function $r(A) = \operatorname{rank}_{\mathbb{R}}(B_A)$, and $r = r(E)$, if
  $$|E \setminus A| \ge p\bigl(r - r(A)\bigr) - 3 \qquad \text{for every } A \subseteq E,$$
  then $G$ is strongly $\mathbb{Z}_q$-connected (with no restriction on $\nu_-(G)$ or edge-connectivity).
* **[Corollary 1.3](sections/01-intro.tex) ($q + 2$ Frame Bases and Three Prescribed Edges):** Any signed multigraph containing $q + 2$ edge-disjoint frame bases is strongly $\mathbb{Z}_q$-connected even after arbitrarily prescribing the signs of up to $3$ edges. Moreover, the additive allowance $3$ in Theorem 1.2 is sharp for every odd $q \ge 3$: replacing $3$ by $4$ fails already on two vertices joined by $q - 2$ parallel positive links (and on connected unbalanced signed graphs of arbitrarily large rank and $\nu_-(G)$).
* **[Theorem 1.4](sections/01-intro.tex) (Sufficient Conditions at the Conjectured Basis Count $q$):** If a connected signed multigraph contains $q$ edge-disjoint frame bases together with a disjoint connected spanning subgraph $H$ of ordinary links, then $G$ is strongly $\mathbb{Z}_q$-connected whenever either (i) $G$ has no half-edges and the bridge-tree $T(H)$ has at most $3$ leaves (in particular, if $H$ has at most $3$ bridges, contains a Hamiltonian path or $3$-leaf spanning tree, or is the edge-disjoint union of a spanning tree and an $(|V|-2)$-edge spanning forest), or (ii) $G$ has at least one half-edge and at most one leaf of $T(H)$ avoids half-edge endpoints (in particular, if $H$ has at most $1$ bridge). For example, an all-positive cycle $C_n$ or path $P_n$ with $q$ negative loops at each vertex has unbounded $\nu_-(G)$ and total edge count $\le (q+1)n < (q+2)n - 3$.
* **[Proposition 1.6](sections/01-intro.tex) (Sharp Rounding Obstructions):** Explicit $4$-leaf star (with $4$ negative loops, no half-edges) and $2$-leaf star (with $2$ negative loops and $1$ central half-edge) constructions prove that the leaf thresholds $3$ and $1$ in the half-integral rounding lemma are exact, explaining why reserving an arbitrary half-integral spanning tree does not suffice to round a fixed real lift to its original integer boundary.

## Scope boundaries

The proof is completely self-contained and relies only on elementary linear algebra, the matroid union theorem (Edmonds–Fulkerson / Nash-Williams), and Lovász's $(g,f)$-factor theorem on a strictly simple auxiliary graph (zero arithmetic or external preprint dependencies). The exact $q$-basis case of Jafari's Conjecture 1.1 for general odd $q \ge 5$ without restrictions on $\nu_-(G)$ remains open.

## Guide to the proof

* **[Section 1](sections/01-intro.tex):** Problem context, main theorems, comparison table (Table 1), proof overview, and logical dependency DAG (Figure 1).
* **[Section 2](sections/02-prelim.tex):** Signed multigraphs with half-edges, real rank, integer column lattice, odd-modulus column image (Lemma 2.1), matroid union and truncation (Theorem 2.2), and Lovász's $(g,f)$-factor theorem (Theorem 2.3).
* **[Section 3](sections/03-conductance.tex):** Regularized selective conductance balancing on $q$ disjoint bases via Cauchy–Binet, AM–GM, discrete coset minimization, and a pigeonhole-compactness subsequence limit anchoring all remaining edges at exact half-value $1/2$ (Proposition 3.1).
* **[Section 4](sections/04-rounding.tex):** Half-integral rounding via a strictly simple auxiliary graph (Figure 2), disjoint free-leaf and cut payment allocation, bridge-tree leaf injection, and global parity (Lemma 4.1); bridge bound for $T_1 \sqcup T_2$ (Observation 4.2); proof of Theorem 1.4; and sharp rounding obstructions (Figure 3, Proposition 1.6).
* **[Section 5](sections/05-main-proof.tex):** Minimal deficient fragments resolved via rank-$1$ unit translation, balanced cycle-cancellation rounding, and the truncated graphic matroid union $q M_{\mathrm{fr}} \vee M_{\mathrm{g}} \vee M_{\mathrm{g}}^{(s-2)}$ (Proposition 5.1, Claim 5.2); quotient contraction preserving rank density and odd-modulus kernel (Lemma 5.3); and inductive proofs of Theorem 1.2 and Corollary 1.3.
* **[Section 6](sections/06-concluding.tex):** Accompanying finite verification summary, open problems, and acknowledgments/verification disclosure.

## Verification & AI assistance

AI-assisted mathematical reasoning tools (including structured proving workflows and independent fresh-context large language model referees) assisted with proof development, primary-source literature verification, finite verification scripting (`scripts/verify_signed_orientations.py`), manuscript drafting, and separate section-by-section and full-manuscript technical reviews under human mathematical supervision and responsibility. All proofs are paper-and-pencil arguments corroborated on small instances by the accompanying standard-library Python script; no part of this manuscript has been formally verified in a proof assistant, and the manuscript has not undergone external journal peer review. All directly cited recent preprints (including Jafari's Hexagon preprint `hexagon:2612.05082v1` and `arXiv:2610.07034v4`, Lu–Miao–Tian–Zhang `arXiv:2610.42019v1`, and Kouider–Vestergaard Research Report `R-2005-25`) were checked directly against their primary texts without independently re-proving external results.

## Rebuild and verification

With TeX Live (`pdflatex`, `bibtex`), run in this directory:

```sh
pdflatex -interaction=nonstopmode -halt-on-error main.tex
bibtex main
pdflatex -interaction=nonstopmode -halt-on-error main.tex
pdflatex -interaction=nonstopmode -halt-on-error main.tex
```

The manuscript compiles with 0 errors, 0 warnings, 0 undefined references/citations, and 0 overfull/underfull boxes, producing `main.pdf` (27 pages, distributed here as `2026-12-signed-modular-orientations-en.pdf`).

To run the accompanying finite verification script (Python 3 standard library only, with assertions enabled):

```sh
python3 scripts/verify_signed_orientations.py
```
