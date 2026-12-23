# Covering Triangular Grids and Non-Equidistant Half-Grids with Multiplicity: Asymptotic Thresholds, Exact Values, and Lean 4 Verification

**Kun He** · Renmin University of China · [hekun2023@ruc.edu.cn](mailto:hekun2023@ruc.edu.cn)

**Wenjie Jian** · Beijing Institute of Technology · [1120233310@bit.edu.cn](mailto:1120233310@bit.edu.cn)

[English preprint · 43 pages](2026-12-triangular-half-grid-covering-en.pdf) · [LaTeX](main.tex) · [Sections](sections/) · [Bibliography](refs.bib) · [Lean 4.37.1 Proofs & Replay Logs](lean/) · [Python Verification Scripts](scripts/)

> **Scope & formalization summary:** Completely self-contained (zero external arithmetic/QEG dependencies). All main theorems on two-dimensional triangular grids and non-equidistant half-grids (Theorems 1.4, 1.6, 1.7, and Theorem 1.8 for $n \ge 2$; nine exported theorems across $3{,}100$ lines of Lean~4.37.1) are machine-checked using only standard axioms and replayed by `leanchecker`, `leanchecker-paranoid`, and `lean4lean`. Theorem 1.10 (general conical grids with bounded non-horizontal incidence and quantitative defect) is proved on paper only. Higher-dimensional multiplicity covering ($d \ge 3$) and Bishnoi–Nene Conjecture 1 for unrestricted general conical grids remain open problems.

## Main theorems

* **[Theorem 1.4](sections/01-intro.tex) & [Corollary 1.5](sections/01-intro.tex) (Resolution of Basit–Clifton–Horn Conjecture 2.5 and 2D Question 4.1, [`arXiv:2307.13257v1`](https://arxiv.org/abs/2307.13257)):** Without restricting line slopes or multiplicity monotonicity, $f(n,2,1) = n$ for all $n \ge 1$, and for all $n \ge 1, k \ge 2$ with $m = k-1$, $L = \lceil 2m/3 \rceil$, and $C_k = \frac{3L(L+1)}{2(3L-m)}$ (with $C_1 = 1$),
  $$\lceil C_k n \rceil \le f(n,2,k) \le 3\sum_{a=1}^{L} \left\lceil \frac{na}{3L-m} \right\rceil < C_k n + 3L,$$
  with exact equality $f(n,2,k) = C_k n$ whenever $(3L-m) \mid n$, together with a unified dual proof of $f^*(k,2) = C_k$.
* **[Theorem 1.6](sections/01-intro.tex) (Exact covering numbers for $k \in \{5,6,7\}$):** For every integer $n \ge 2$,
  $$f_5(n) = \lceil 18n/5 \rceil + \mathbf{1}_{n \equiv 3 \pmod 5}, \qquad f_6(n) = \lceil 30n/7 \rceil + \mathbf{1}_{n \equiv 3 \pmod 7}, \qquad f_7(n) = 5n + \mathbf{1}_{n \in \{2,3,4,5,10,11\}}$$
  (for instance $f_5(8) = 30 > \lceil 28.8 \rceil = 29$, proving persistent additive surpluses above $\lceil C_k n \rceil$ on infinitely many $n$).
* **[Theorem 1.7](sections/01-intro.tex) (Exact equality criterion for $k = 3j+1$):** For all $j \ge 2$ and $n \ge 1$,
  $$f_{3j+1}(n) = (2j+1)n \iff \exists\, t \in \mathbb{Z}_{\ge 1},\; 3jt \le n \le 3(j+1)t.$$
  In particular, equality holds for every $n \ge 3j^2$ and fails at $n = 3j^2 - 1$ (and $3j^2 - 2$).
* **[Theorem 1.8](sections/01-intro.tex) & [Corollary 1.9](sections/01-intro.tex) (Non-equidistant half-grids, partial resolution of Bishnoi–Nene Conjecture 1, [`arXiv:2501.11156v3`](https://arxiv.org/abs/2501.11156)):** For arbitrary strictly increasing real coordinate sequences $a_0 < \dots < a_{n-1}$ and $b_0 < \dots < b_{n-1}$, every nonnegative real-weighted $k$-cover ($k \ge 0$) of the $n \times n$ half-grid $\{(a_x, b_y) : x+y \le n-1\}$ by affine lines (or arbitrary coordinate-monotone index sequences) has total weight at least $k C_n$ (strictly exceeding $\frac{2}{3}nk$ whenever $k > 0$), and for fixed $n$ the minimum fractional covering number over all real spacings equals $C_n$ (attained at equidistant spacing). Every $m \times n$ half-grid ($1 \le m \le n$) requires total weight at least $k C_m$, strictly improving Bishnoi–Nene Theorem 1.2 for $1 \le n/m < \ln 3$.
* **[Theorem 1.10](sections/01-intro.tex) (General conical grids with quantitative incidence defect; paper proof only):** For any conical grid $\Gamma \subset \mathbb{R}^2$ of order $n \ge 1$ and any nonnegative real-weighted $k$-cover ($k > 0$), setting $b = \lceil n/3 \rceil$ and letting $E_i$ be the row-wise maximum over row $R_i$ of the normalized weight contributed by all distinct non-horizontal lines other than the two heaviest at each point, the total weight satisfies $N \ge k\bigl(\lfloor 2n/3 \rfloor - \sum_{i=b+1}^n E_i\bigr)$. In particular, if every point lies on at most two distinct non-horizontal lines of the cover (arbitrary multiplicities allowed), then $N \ge k\lfloor 2n/3 \rfloor \ge \frac{2}{3}nk - \frac{2}{3}k$.

## Lean 4.37.1 formal verification (`lean/`)

Compiled with **Lean 4.37.1** and **Mathlib v4.37.1** (commit `58f6e1abecd1dd1ec62c854c5c1d0aa266502bcf`). All nine target theorems live in namespace `TriangleGrid` and depend **only** on the three standard axioms `[propext, Classical.choice, Quot.sound]`:

| Source file | Lines | SHA-256 | Exported theorems (`TriangleGrid.*`) |
|---|---:|---|---|
| [`TriangleGrid.lean`](lean/TriangleGrid.lean) | 1,124 | `da296b9c53d2411ecc3c3931216baa54bcfba5bd2f830b144ed762c4a4239cb3` | `lowerForLines`, `upperForLines`, `exactOne` |
| [`TriangleExact.lean`](lean/TriangleExact.lean) | 737 | `cb608fd13fbacbb838a7d75b051019cc8cfbf6f4759ed54b9ee9a3540bdc4c30` | `exactFive`, `exactSix`, `exactSeven` |
| [`TriangleEquality.lean`](lean/TriangleEquality.lean) | 508 | `cece3a3232bf7f2f74a835d0b51f1cc3c024bd2cc2963a1f26d7724fcb198c7c` | `equalityCriterion` |
| [`HalfGrid.lean`](lean/HalfGrid.lean) | 731 | `cc45275cd67084cb69842321289a7a0c57feb5743a54eb5d1e0ce91ddb4380e4` | `halfGridLower`, `halfGridTight` |

* **Archived logs (`lean/`):** `SHA256.txt`, `verify_export.py`, `names.log`, `build.log`, `kernel.log`, `defaultKernel.log`, `paranoid.log`, `lean4lean.log` (`checked 11305 declarations`), and `.exit` files (all exit code `0`). Verify archived file digests with `cd lean && shasum -a 256 -c SHA256.txt --ignore-missing`.
* **Export artifact `nine.ndjson` (not uploaded due to 77.6 MB size):** `77,647,360` bytes; SHA-256 `454375146d6e9d27702e73eb80b7b45b8999cc2080b0089037e668cca11a5863`. To regenerate and replay `nine.ndjson` from scratch (with Lean 4.37.1 and Mathlib v4.37.1 on `LEAN_PATH`):

```sh
cd lean
lean -j2 -M 3300 -o TriangleGrid.olean TriangleGrid.lean
lean -j2 -M 3300 -o TriangleExact.olean TriangleExact.lean
lean -j2 -M 3300 -o TriangleEquality.olean TriangleEquality.lean
lean -j2 -M 3300 -o HalfGrid.olean HalfGrid.lean
leanchecker --verbose TriangleGrid
leanchecker --verbose TriangleExact
leanchecker --verbose TriangleEquality
leanchecker --verbose HalfGrid
leanexport TriangleEquality HalfGrid -- \
  TriangleGrid.lowerForLines TriangleGrid.upperForLines TriangleGrid.exactOne \
  TriangleGrid.exactFive TriangleGrid.exactSix TriangleGrid.exactSeven \
  TriangleGrid.equalityCriterion TriangleGrid.halfGridLower \
  TriangleGrid.halfGridTight > nine.ndjson
leanchecker --from-export nine.ndjson
leanchecker-paranoid --from-export nine.ndjson
lean4lean --import nine.ndjson
python3 verify_export.py
```

Note that `leanchecker` and `leanchecker-paranoid` share the C++ reference Lean kernel implementation, whereas `lean4lean` is an independent Lean-in-Lean typechecker. See [Section 7](sections/07-lean-verification.tex) for exact alignment of definitions, documented proof-style differences (pairing distribution vs. Abel summation; rational vs. cleared-denominator contraction), and the explicit delineation of paper-only clauses.

## Python verification scripts (`scripts/`)

All three exact-arithmetic scripts require only the Python standard library; `solve_ilp.py` requires NumPy and SciPy (HiGHS):

```sh
cd scripts
python3 verify_triangular_grid.py
python3 verify_exact_covers.py
python3 verify_half_grid.py
python3 solve_ilp.py --n 12 --k 15 --time 5 --standard
```

## Verification & AI assistance

AI-assisted mathematical reasoning tools (including structured proving workflows and independent fresh-context LLM referees) assisted with proof development, Lean 4 formalization, primary-source literature verification, manuscript drafting, and separate section-by-section and full-manuscript technical reviews under human mathematical supervision and responsibility. All cited external papers and preprints were checked against their primary texts. All four Python verification scripts were independently re-executed locally prior to posting. This manuscript has not undergone external journal peer review.

## Rebuild PDF

With TeX Live (`pdflatex`, `bibtex`), run in this directory:

```sh
pdflatex -interaction=nonstopmode main.tex
bibtex main
pdflatex -interaction=nonstopmode main.tex
pdflatex -interaction=nonstopmode main.tex
```

This builds `main.pdf` (archived here as `2026-12-triangular-half-grid-covering-en.pdf`, 43 pages, 0 warnings, 0 overfull boxes). All figures are drawn in TikZ and all bibliography entries are in `refs.bib`.
