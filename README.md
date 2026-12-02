# Math Preprints

Research manuscripts in combinatorics, algorithms, and theoretical computer science by **Wenjie Jian**.

> **Verification & methodology note:** Manuscripts in this repository were developed with an AI-assisted structured proving workflow and independently checked at the lemma/node level prior to manuscript drafting. Please check individual papers and report any issues or comments via GitHub Issues.

## Manuscripts

| Date | Title | Area | Files | Status |
|---|---|---|---|---|
| 2026-11 | **Almost $4$-Covers of High-Dimensional Hypercubes** | Combinatorics | [PDF](2026-11-hypercube-four-cover/Almost-4-Covers-of-High-Dimensional-Hypercubes.pdf) · [TeX](2026-11-hypercube-four-cover/Almost-4-Covers-of-High-Dimensional-Hypercubes.tex) | AI-checked |
| 2026-12 | **An $O(n^{3/2})$ Average-Case Upper Bound for Three-Pass Shellsort** | Algorithms | [PDF](2026-12-three-pass-shellsort/three-pass-shellsort.pdf) · [TeX](2026-12-three-pass-shellsort/three-pass-shellsort.tex) | AI-checked |

---

### Almost $4$-Covers of High-Dimensional Hypercubes
- **Author:** Wenjie Jian
- **Open problem addressed:** Asymptotic $k=4$ case of the **Clifton–Huang conjecture** (*On almost $k$-covers of hypercubes*, Combinatorica 40, 2020) for real affine hyperplane covers of $\{0,1\}^n \setminus \{0\}$ avoiding the origin; breaks the **Sauermann–Wigderson (2022)** polynomial degree barrier $n + 2k - 3 = n + 5$.
- **Main result:** There exists $n_0$ such that for all $n \ge n_0$, the minimum size of an almost $4$-cover of $\{0,1\}^n$ is $f(n,4) = n + 6$.
- **Keywords:** Boolean hypercube, almost $k$-cover, hyperplane covering, Clifton–Huang conjecture, Sauermann–Wigderson barrier, Alon–Füredi theorem, Combinatorial Nullstellensatz.
- **Files:** [Almost-4-Covers-of-High-Dimensional-Hypercubes.pdf](2026-11-hypercube-four-cover/Almost-4-Covers-of-High-Dimensional-Hypercubes.pdf) · [LaTeX source](2026-11-hypercube-four-cover/)

### An $O(n^{3/2})$ Average-Case Upper Bound for Three-Pass Shellsort
- **Author:** Wenjie Jian
- **Open problem addressed:** Average-case comparison complexity of three-pass $(h, g, 1)$-Shellsort (**Yao 1980**; **Janson–Knuth 1997**, *Shellsort with Three Increments*, Random Structures & Algorithms 10, `arXiv:cs/9608105`, which proved $O(n^{23/15})$ and predicted $O(n^{3/2})$ at $h = \Theta(n^{1/2})$, $g = \Theta(n^{1/4})$).
- **Main result:** For every oblivious coprime increment sequence with $h(n) = \Theta(n^{1/2})$ and $g(n) = \Theta(n^{1/4})$, the expected number of comparisons of three-pass $(h,g,1)$-Shellsort is $\mathbb{E}[C_n(h(n), g(n))] = O(n^{3/2})$, matching the $\Omega(n^{3/2})$ lower bound.
- **Keywords:** Shellsort, three-pass Shellsort, $(h, g, 1)$-Shellsort, average-case analysis, Janson–Knuth conjecture, Yao (1980), Spearman's footrule, inversions.
- **Files:** [three-pass-shellsort.pdf](2026-12-three-pass-shellsort/three-pass-shellsort.pdf) · [LaTeX source](2026-12-three-pass-shellsort/)
