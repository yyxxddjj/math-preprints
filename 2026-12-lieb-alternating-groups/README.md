# Quantitative Permanental Dominance for Split Characters of the Alternating Group

**Kun He** · Renmin University of China · [hekun2023@ruc.edu.cn](mailto:hekun2023@ruc.edu.cn)

**Wenjie Jian** · Beijing Institute of Technology · [1120233310@bit.edu.cn](mailto:1120233310@bit.edu.cn)

[Read the preprint](main.pdf) · [LaTeX source](main.tex) · [Bibliography](references.bib) · [Exact verification](code/verify.py)

## Results

Let $P$ be the permanent of a complex Hermitian positive semidefinite matrix of order $n$. For $n\ge3$ and a self-conjugate partition $\lambda$ of $n$, the corresponding irreducible character of $S_n$ splits into two irreducible characters on restriction to $A_n$. Their normalized matrix functions have the form $I_\lambda\pm\Delta_\lambda$, with mean equal to the normalized ordinary immanant.

For every $n\ge26$ we prove

$$
I_\lambda+\max\{2,2^{(n-26)/2}\}\,|\Delta_\lambda|\le P.
$$

The multiplier can be increased to $2^{3n/4}$ from order $30{,}000$ onward and to $300{,}000$ for the square $(7^7)$. The comparisons are strict for nondiagonal matrices with positive diagonal. The paper also gives an alternative proof of the qualitative comparison in all orders.

Let $C_n$ denote the best multiplier valid for every self-conjugate shape at order $n$. We prove

$$
1.7376 < 2^{3/4}\exp(327/10000)
\le \lim_{n\to\infty} C_n^{1/n} < 72/25.
$$

The exact rate is characterized by two variational formulas. Its numerical value remains unknown. The upper endpoint limits the possible growth of a uniform multiplier. The paper also proves a sharp bound and an equality criterion for the sum of absolute complementary cross minors of a positive semidefinite matrix of even order.

## Relation to previous work

[Peng and Wu, v3.0.0, Theorem 1.2](https://github.com/zxcipo753/lieb-symmetric-and-alternating-permanental-dominance/releases/tag/v3.0.0) established the all-order alternating-group comparison. [Wu and Peng, Theorem D](https://github.com/zxcipo753/lieb-logarithmic-wreath-dominance-and-minimal-block-kernels/blob/1808b65c60ad260b00fbc275b9b2f8e5e4fc545b/paper/main.pdf) obtained multiplier two when $n\ge160{,}000$ and $\lambda_1\ge n/14$. [Peng and Wu, Theorem C](https://github.com/zxcipo753/lieb-permanental-dominance-primitive-s7-alternating/blob/61ae31a3bcf499be8415d35c9c749ec3cf8edbf5/main.pdf) obtained exponential decay relative to $P-1$ on correlation matrices.

This preprint concerns the natural action of the alternating group. It makes no claim for all subgroups of the symmetric group. The proof uses published or publicly posted results, including the ordinary deficit and S3 scaling of Peng and Wu. Section 1.3 compares the estimates and Sections 2–4 specify the inputs. The quantitative proof from order 26 does not invoke the qualitative alternating-group theorem. The limiting-rate proof in Section 5 does not use the enumeration of shapes in Appendix B.

## Build the paper

Keep all the TeX files and `references.bib` together. From this directory, use a recent TeX Live distribution with pdfLaTeX, BibTeX and latexmk.

```sh
latexmk -pdf -interaction=nonstopmode -halt-on-error main.tex
```

The two diagrams are drawn in TikZ. The build requires no external figures, shell escape, network access or execution of the verification programs.

## Reproduce the finite checks

Run the following command from this directory with standard Python 3.9 or newer.

```sh
python3 -B code/verify.py
```

No packages, solver, downloads or search step are required. Assertions must be enabled. A failed comparison stops the run. Successful execution ends with `PASS: all finite checks in the supplement.`

| File | What it verifies |
| --- | --- |
| [bounds.py](code/bounds.py) | Hook degrees, the two squared bounds, small-norm comparisons and exhaustive coverage through 639, with two counts of the shapes |
| [scalars.py](code/scalars.py) | Rational logarithm and square-root bounds, analytic endpoints, the 16 trace intervals, the low-trace square and the two-direction polynomial |
| [exchanges.json](code/exchanges.json) | Rational data for the 49 small-order certificates |
| [exchanges.py](code/exchanges.py) | Each of the 1,538 rows, marked coefficients by both a subset sum and adjacent interchanges, all residual inequalities, and exact agreement with the required set |
| [witness.py](code/witness.py) | The order-eight Gaussian-integer calculation, including a second evaluation of the factorial-weighted polynomials at nine points |
| [identities.py](code/identities.py) | Two finite consistency tests comparing signed listings with the determinant contraction for hook lists $(5,3)$ and $(5,3,1)$ |

Among 22,803 complete lists at orders 26–90, the standard scalar test handles 22,797. Three use a second deletion threshold and three use trace intervals. The count of 8,557,827,170,896 shapes at orders 26–639 includes the descendants of certified prefixes. Appendix B gives the decision rules and the separate counts.

### Certificate format

Each JSON record is `[hooks, terms]`. Each term is `[operation, multiplier]`, with a positive rational string for the multiplier. In the operations below, diagrams are given by ordinary row lengths. Appendix C gives the inequalities in the same normalization.

| Operation | Meaning |
| --- | --- |
| `["p", q, beta, xi]` | Marked exchange, using horizontal input coordinates. Negative q transposes the outputs and applies the vertical sign. |
| `["b", mu]` | Move the last singleton to the first row. |
| `["d", c]` | Delete a diagonal corner and mark content c. |
| `["c", c, u]` | Compare the two branches obtained from opposite corners with rational parameter u. |
| `["many", j, 0, t]` | Exchange j positions at a square with rational amplitude t. The fixed zero specifies the prefix in Proposition C.1. |

The checks use only integers and rational arithmetic. They cover the finite computations in the paper. The analytic arguments and external theorems require mathematical review. The external authors' programs are separate from this supplement.

## Status and AI assistance

OpenAI Codex assisted with proof development, checking, source comparisons, code and drafting. The arguments were reexamined during preparation. This preprint has not undergone external peer review or formal verification.
