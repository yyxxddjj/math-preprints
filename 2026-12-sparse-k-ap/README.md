# Deterministic Truly Subquadratic Algorithms for Sparse $k$-Term Arithmetic Progressions and Affine Patterns

**Kun He** · Renmin University of China · [hekun2023@ruc.edu.cn](mailto:hekun2023@ruc.edu.cn)

**Wenjie Jian** · Beijing Institute of Technology · [1120233310@bit.edu.cn](mailto:1120233310@bit.edu.cn)

[English preprint · 47 pages](2026-12-sparse-k-ap-en.pdf) · [LaTeX](main.tex) · [Macros](macros.tex) · [Sections](sections/) · [Bibliography](refs.bib)

## Question

For every fixed integer $k \ge 4$ and fixed real constant $c \ge 1$, given a set $A \subseteq \{0, \ldots, \lfloor n^c \rfloor\}$ of $n \ge 2$ distinct integers, is there a constant $\varepsilon_{k,c} > 0$ and a deterministic $O(n^{2-\varepsilon_{k,c}})$-time algorithm on an $O(\log n)$-bit word RAM deciding whether $A$ contains a nontrivial $k$-term arithmetic progression $a, a + d, \ldots, a + (k-1)d$ ($d > 0$)?
While recent hyperclique refutations yield $O(U^{2-\eta_k})$ time parameterized by the universe bound $U$, parameterized by the input cardinality $n$ over general polynomial universes $\{0, \ldots, \lfloor n^c \rfloor\}$, only the classical $O_k(n^2)$ algorithm was known for every $k \ge 4$ (Dutta, Polak, and Schmidt, [`arXiv:2612.35694v1`](https://arxiv.org/abs/2612.35694), Section 1 and Problem 3.1).

## Main results

We resolve the sparse $k$-AP question affirmatively and deterministically for every fixed $k \ge 3$ and $c \ge 1$—upgrading detection to exact counting, variable-position multichromatic vector patterns with witness extraction, and additive output-sensitive full listing—with a polynomial savings exponent depending only on $k$:

* **[Theorem 1.1](sections/01-intro.tex) (Deterministic Truly Subquadratic Sparse $k$-AP Detection and Counting):** For every fixed integer $k \ge 3$, there is a computable rational $\delta_k \in (0, 1/5]$ depending only on $k$ such that for every fixed $c \ge 1$, the exact number of positive-difference $k$-APs in any set $A \subseteq \{0,\ldots,\lfloor n^c \rfloor\}$ of $n \ge 2$ distinct integers can be computed deterministically in time $\widetilde{O}_{k,c}(n^{2-\delta_k})$ (hence $O_{k,c}(n^{2-\delta_k/2})$) on an $O(\log n)$-bit word RAM.
  * *(i) Via Bringmann–Gorbachev (`arXiv:2612.27091v1`, Theorems 1.1, 2.1, and A.1):* $\delta_4 = 1/9215$ (running time $\widetilde{O}_c(n^{2 - 1/9215})$ for $4$-AP counting and detection) and $\delta_3 = 2/13825$.
  * *(ii) Completely self-contained (zero fast matrix multiplication, zero external preprints):* $\delta_k^{\mathrm{sc}} = \eta_k^{\mathrm{sc}} / (3 - \eta_k^{\mathrm{sc}})$ with $\eta_k^{\mathrm{sc}} = \min\{2\gamma_{k-1}/k,\, 2\gamma_3/(3+\gamma_3)\}$ and $\gamma_r = (4 \cdot 264^{\lceil \log_2 r \rceil})^{-1}$; in particular, $\delta_4^{\mathrm{sc}} = 1/1{,}672{,}703$, $\delta_5^{\mathrm{sc}} = 1/2{,}090{,}879$, and $\delta_k^{\mathrm{sc}} = \Omega(k^{-1 - \log_2 264})$ for all $k \ge 3$.
* **[Theorem 1.2](sections/01-intro.tex) (Exact Counting of Sparse Multichromatic Affine Patterns):** For fixed $k \ge 3$ and $C > 0$, given $n \ge 2$, arbitrary instance-dependent pairwise distinct integer positions $t_0,\ldots,t_{k-1} \in [-n^C, n^C]$, and overlapping sets $A_0,\ldots,A_{k-1} \subseteq [-n^C, n^C] \cap \mathbb{Z}$ of size at most $n$ each, deterministically computes the exact count of ordered tuples $(x_0,\ldots,x_{k-1}) \in \prod_i A_i$ admitting $a, d \in \mathbb{Q}$ with $x_i = a + t_i d$ (including $d = 0$) in time $\widetilde{O}_{k,C}(n^{2-\delta_k})$, where $\delta_k = \eta_k/(3 - \eta_k)$ and $\eta_k = \min\{2\alpha_{k-1}/k,\, 2\alpha_3/(3+\alpha_3),\, 1/2\}$ for any deterministic rectangular $r$-wise $0$-$1$ multiplication exponent sequence $(\alpha_r)_{r \ge 2}$.
* **[Theorem 1.3](sections/01-intro.tex) (Fixed-Dimension Vector Affine Counting and Witness Extraction):** Lifts Theorem 1.2 via a linear radix-$L$ encoding ($L = 12H^2 + 1$) to overlapping sets $V_0,\ldots,V_{k-1} \subseteq ([-n^C, n^C] \cap \mathbb{Z})^D$ in any fixed dimension $D \ge 1$ with arbitrary variable positions $t_0,\ldots,t_{k-1}$, computing both the total affine count and the non-constant ($d \neq 0$, pairwise distinct) count and extracting an explicit tuple and rational witness $(a, d) \in \mathbb{Q}^D \times \mathbb{Q}^D$ in deterministic time $\widetilde{O}_{k,D,C}(n^{2-\delta_k})$. This directly supplies the variable-step-width vector $k$-AP primitive flagged in Dutta–Polak–Schmidt (`arXiv:2612.35694v1`, Section 2.2).
* **[Theorem 1.4](sections/01-intro.tex) (Self-Contained Short-Inner-Dimension $r$-Wise Product):** For every fixed $r \ge 2$, $\gamma_r = (4 \cdot 264^{\lceil \log_2 r \rceil})^{-1}$, every power of two $N \ge 2$, and every integer $1 \le m \le N^{\gamma_r}$, computes the exact integer $r$-wise product $\sum_{u=0}^{m-1} \prod_{i=1}^r X_i(x_{-i}, u)$ of $0$-$1$ tables deterministically in time $\widetilde{O}_r(N^r)$ on an $O_r(\log N)$-bit word RAM, using only arithmetic in $\mathbb{Z}/(m+1)\mathbb{Z}$, greedy codebooks, coordinate swapping, and fast ranked subset convolution (no fast matrix multiplication, and inverse-polynomial decay in $r$).
* **[Theorem 1.5](sections/01-intro.tex) (Self-Contained Additive Output-Sensitive Listing and Detection):** Under the same multichromatic variable-position input model (with or without $d \neq 0$), gives completely self-contained deterministic algorithms deciding existence in time $\widetilde{O}_{k,C}(n^{2 - \delta_k^{\mathrm{list}}})$ and listing all $z$ solutions without repetition in time $\widetilde{O}_{k,C}(n^{2 - \delta_k^{\mathrm{list}}} + z)$, where $\delta_k^{\mathrm{list}} = 2\gamma_k/(3k + \gamma_k)$ (e.g., $\delta_4^{\mathrm{list}} = 2/3{,}345{,}409$). Filtering $x_1 > x_0$ lists all $z$ positive-difference $k$-APs of $A \subseteq \{0,\ldots,\lfloor n^c \rfloor\}$ in deterministic time $\widetilde{O}_{k,c}(n^{2 - \delta_k^{\mathrm{list}}} + z)$.
* **[Proposition 1.6](sections/01-intro.tex) (Joint Counterexample to Three Naive Counting Rules):** Exhibits a single valid $4$-position instance ($n = 58^{12}$, $t = (0, 59, 120, -1)$, uniquely forced $12$-prime modulus $M$) demonstrating simultaneously why multiplicity-preserving scoring, minimum-removed-position deduplication, and extendable first-pair key calibration are each indispensable.

## Upstream references & scope boundaries

* **Upstream references:**
  * Theorem 1.1(i) invokes Bringmann and Gorbachev, *Rectangular $k$-Wise Matrix Multiplication, Triangle Listing, and Unified Fine-Grained Refutations* ([`arXiv:2612.27091v1`](https://arxiv.org/abs/2612.27091), December 16, 2026; Theorems 1.1, 2.1, and A.1, Section 2 word RAM model) for the sharper $r \le 3$ exponents ($\alpha_2 = 1/6$, $\alpha_3 = 1/1536$); Lemma 5.3 adapts their hierarchical box-refinement and deterministic XOR-shift isolation reduction (Section 5 and Appendix B).
  * Theorem 1.4 adapts the coordinate-exchange and disjoint-subset-convolution exact-summation framework of Kintali (`hexagon:2612.08020v1`, December 25, 2026, Section 5, Lemma 5.1) together with fast ranked subset convolution of Björklund, Husfeldt, Kaski, and Koivisto (STOC 2007), while giving a completely self-contained proof with a streamlined single-set correction index $R \subseteq [p]$.
  * Theorems 1.1(ii), 1.4, and 1.5 are completely self-contained and do not depend on any external preprint or fast matrix multiplication.
  * Context and comparisons also cite Dutta, Polak, and Schmidt ([`arXiv:2612.35694v1`](https://arxiv.org/abs/2612.35694)), Dudek et al. (STOC 2026, [`arXiv:2603.28843`](https://arxiv.org/abs/2603.28843)), Fischer ([`arXiv:2611.03880v1`](https://arxiv.org/abs/2611.03880), [`arXiv:2610.32162v1`](https://arxiv.org/abs/2610.32162)), Alman–Li–Pant–Pratt–Williams ([`arXiv:2611.05082v1`](https://arxiv.org/abs/2611.05082)), Chan–Itakura–Ma–Yu ([`arXiv:2611.06813v1`](https://arxiv.org/abs/2611.06813)), Alman–Vassilevska Williams ([`arXiv:2610.06783v1`](https://arxiv.org/abs/2610.06783)), and Fischer–Kaliciak–Polak (ITCS 2024, [`arXiv:2310.12913`](https://arxiv.org/abs/2310.12913)).
* **Scope boundaries:** All algorithms are algebraic rather than combinatorial, assume polynomial universe bounds $U \le n^c$ (or $[-n^C, n^C]$), and have hidden constants and polylogarithmic factors depending on $k, C$ (and $D$). While Theorem 1.3 solves the variable-step-width vector $k$-AP primitive noted in `arXiv:2612.35694v1`, Section 2.2, truly subquadratic algorithms for $k$-collinearity ($k \ge 4$) require separate geometric incidence/curve decompositions and are not claimed here.

## Guide to the paper

* **[Section 1](sections/01-intro.tex):** Problem history, main theorems (Theorems 1.1–1.5, Proposition 1.6), comparison table (Table 1), related work, and organization.
* **[Section 2](sections/02-overview.tex):** Technical overview detailing barriers, four named mechanisms, dependency DAG (Figure 1), cyclic CRT schematic (Figure 2), and exponent assembly.
* **[Section 3](sections/03-prelim.tex):** Word RAM model and multi-word operand simulation, rectangular $r$-wise matrix multiplication (Theorem 3.1), elementary Chebyshev prime supply (Lemma 3.3), and exact Toom-8 integer convolution (Lemma 3.4).
* **[Section 4](sections/04-modulus.tex):** Multiplicity-preserving prime-product modulus selection (Theorem 4.1, Lemmas 4.2–4.3).
* **[Section 5](sections/05-dense.tex):** Parametric dense modular interface (Theorem 5.1), cyclic balanced CRT bijection (Lemma 5.2), and deterministic XOR-shift box listing (Lemma 5.3).
* **[Section 6](sections/06-sparse.tex):** Sparse-to-dense exact counting (Theorem 1.2), sparse $k$-AP detection and counting (Theorem 1.1), fixed-dimension vector counting and witness extraction (Theorem 1.3), and the joint counterexample (Proposition 1.6).
* **[Section 7](sections/07-self-contained.tex):** Self-contained rectangular $r$-wise product via coordinate exchange and ranked subset convolution (Theorem 1.4, Lemma 7.1, Claims 7.2–7.3) and self-contained additive output-sensitive listing and detection (Theorem 1.5).
* **[Section 8](sections/08-concluding.tex):** Scope boundaries, four open problems, and acknowledgments/verification disclosure.

## Verification & AI assistance

AI-assisted mathematical reasoning and independent automated review tools assisted with proof development, line-by-line verification, primary-source literature checking, finite numerical sanity checking, manuscript drafting, and separate section-by-section and full-manuscript technical reviews under human mathematical supervision and responsibility. The cited recent preprints relied upon for theorem statements, algorithmic comparisons, or technical attribution (`arXiv:2612.27091v1`, `arXiv:2612.35694v1`, `arXiv:2611.03880v1`, `arXiv:2610.32162v1`, `arXiv:2611.05082v1`, `arXiv:2611.06813v1`, `arXiv:2610.06783v1`, `hexagon:2612.08020v1`) together with key technical references (STOC 2007 fast subset convolution, STOC 2026 $k$-AP/identities, ITCS 2024 deterministic 3SUM-hardness) were checked directly against their primary texts without independently re-proving external preprints; Theorems 1.1(ii), 1.4, and 1.5 are completely self-contained. This manuscript has not undergone external journal peer review or formal proof-assistant verification.

## Rebuild

With TeX Live (`pdflatex`, `bibtex`), run in this directory:

```sh
pdflatex -interaction=nonstopmode -halt-on-error main.tex
bibtex main
pdflatex -interaction=nonstopmode -halt-on-error main.tex
pdflatex -interaction=nonstopmode -halt-on-error main.tex
pdflatex -interaction=nonstopmode -halt-on-error main.tex
```

The manuscript compiles with 0 errors, 0 warnings, 0 undefined references/citations, and 0 overfull boxes, producing `main.pdf` (47 pages, distributed here as `2026-12-sparse-k-ap-en.pdf`).
