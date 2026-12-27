# Nonreal Zeros of Matching Determinants Averaged over Linear Extensions

**Kun He** · Renmin University of China · [hekun2023@ruc.edu.cn](mailto:hekun2023@ruc.edu.cn)

**Wenjie Jian** · Beijing Institute of Technology · [1120233310@bit.edu.cn](mailto:1120233310@bit.edu.cn)

[English preprint · 12 pages](2026-12-poset-labelling-counterexample-en.pdf) · [LaTeX](main.tex) · [Bibliography](refs.bib) · [Reproducibility files](scripts/)

## Two squares

Take disjoint cycles $(a,u,c,v)$ and $(b,s,d,t)$. Choose a uniform vertex order subject only to $a<b<c<d$. Write $B_\lambda$ for the skew-adjacency matrix obtained by directing each edge from the earlier endpoint to the later one. Theorem 1.1 gives

$$
\mathbb E_\lambda\det(xI+iB_\lambda)
  = \left(x^4-4x^2+\frac85\right)^2+\frac{16}{525}.
$$

The average is positive on the entire real line. Each square by itself has a real-rooted average. The positive constant comes from a covariance between the two squares. Section 2 derives it by counting insertions into five gaps.

This disproves [Schubr, edition 1, Conjecture 7.1](https://research.luminaryoddities.org/LO-2026-0755/v/1/read) even when the only constraint is a chain on a subset of the vertices. The unrestricted average in [Mira-Albanés, Conjecture 6.6](https://arxiv.org/pdf/2612.29742v1#page=24) is real-rooted. The introduction gives the history of the unrestricted case and the precise versions used.

## Sharp sizes

| Constraint | Minimum number of vertices | Construction |
|---|---:|---|
| Arbitrary partial order | 7 | $K_{3,4}$ minus one edge, with 11 linear extensions |
| A single prescribed $k$-element chain, $k\ge4$ | $\max\{8,k+2\}$ | Two squares, with at most four vertices outside the chain |
| Connected planar bipartite graph | 8 | Two squares joined by a bridge, with a width-two poset |
| Maximum degree at most three | 8 | The same bridge construction |

Proposition 3.3 gives a connected planar bipartite graph on 14 vertices with only a prescribed four-element chain. We do not assert minimality under these combined restrictions. Proposition 4.1 characterizes multivariate stability across disconnected components. Section 6 explains what remains undecided for a three-element chain.

The explicit counterexamples have hand proofs. The lower bounds for small graphs use the exact enumeration in Proposition 5.2. For chains of size at least six, deleting the sole free vertex gives the lower bound by interlacing, without enumeration.

## Building and reproducing the results

The paper uses pdfLaTeX, BibTeX and TikZ. A build with TeX Live 2025 produces main.pdf, distributed here under the descriptive name above.

~~~sh
latexmk -pdf -interaction=nonstopmode -halt-on-error main.tex
~~~

The following commands use Python 3.10 or later, a C++17 compiler supporting 128-bit integers and the GCC/Clang bit-count builtins, and Lean 4.37.1 with Init. Keep assertions enabled. The checks require no graph catalogues or input data.

~~~sh
python3 -B scripts/check_examples.py
c++ -std=c++17 -O3 scripts/small_orders.cpp -o small_orders
./small_orders
elan run leanprover/lean4:v4.37.1 lean scripts/TwoSquares.lean
~~~

- [check_examples.py](scripts/check_examples.py) expands determinants with integer coefficients. It checks all explicit examples, the two orders of the four marks compared in Section 4, the insertion counts for the shorter constructions for $4\le k\le16$, and the rational identity in Remark 2.3 for $4\le k\le504$. The paper proves the formulas for all $k$ in their stated ranges.
- [small_orders.cpp](scripts/small_orders.cpp) computes the two principal-minor sums by a subset transform and tests an integer discriminant for every labelled graph against one representative per poset up to isomorphism and duality. For six vertices it tests 184 representatives and 6,029,312 pairs, all with nonnegative discriminant. For seven it tests 1,082 representatives and 2,269,118,464 pairs. Exactly 116 tests give a negative discriminant. All have at least 11 edges, and none has just a prescribed chain.
- [TwoSquares.lean](scripts/TwoSquares.lean) checks the expanded four-by-four determinant identity, sign rules, insertion calculations, the four counts $608,400,400,272$ and positivity of the collected sum. It does not formalize the graph-to-matrix reduction, the bijection between extensions and insertion sequences, or the remaining results.

## AI assistance and review

OpenAI models, including Codex, assisted with mathematical development, the search for examples, source checking, programming, writing and self-review. A separate computation using squared Pfaffians reproduced the enumeration counts. This is a preprint without external peer review. Lean verification covers only the steps listed above.
