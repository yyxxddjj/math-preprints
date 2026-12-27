# Reconstructing the Average Matching Determinant of a Unicyclic Graph

**Kun He** · Renmin University of China · [hekun2023@ruc.edu.cn](mailto:hekun2023@ruc.edu.cn)

**Wenjie Jian** · Beijing Institute of Technology · [1120233310@bit.edu.cn](mailto:1120233310@bit.edu.cn)

[English preprint · 10 pages](2026-12-unicyclic-matching-reconstruction-en.pdf) · [LaTeX](main.tex) · [Sections](sections/) · [Bibliography](refs.bib) · [Exact checks](scripts/check_deck.py)

## The question

For each vertex $v$, delete $v$ and average the determinant of the remaining graph's matching matrix over all vertex labellings. The input consists of these polynomials with multiplicities, without the names of the deleted vertices. Does this multiset determine the average $\overline A_G(x,y)$ of the original graph?

[Theorem 1.1](sections/01-introduction.tex) answers **yes for connected unicyclic graphs**, as asked by [Jhon Jader Mira-Albanés, Remark 6.10, p. 25](https://arxiv.org/pdf/2612.29742v1#page=25). The result also covers graphs with a leaf in which no edge lies on two even cycles, including disconnected graphs. The reconstruction recovers the polynomial. It makes no assertion about identifying a graph up to isomorphism.

## The formula

The sum of the cards is the derivative in $x$. In even order $n$ this leaves just the coefficient of $y^{n/2}$ unknown. When there is a leaf, the formula under the hypotheses above is

$$
[y^{n/2}]\overline A_G
= \min_{D \text{ in the deck}} [x y^{n/2-1}]D .
$$

A bare even cycle needs a separate rule. For instance, on the four-cycle each card gives $2$ but the required coefficient is $4/3$. [Section 2](sections/02-reconstruction.tex) shows how to detect this case from the deck and gives an algorithm using $O(n^2)$ arithmetic operations on $O(n\log n)$-bit integers for the labelling average.

- [Theorem 1.2 and its proof](sections/03-alternating.tex) characterize the real weights $c_{2j}y^j$ on cycles of length $2j$ for which the minimum rule holds throughout the class with a leaf and pairwise edge-disjoint even cycles. The exact range is $0\le 2+c_{2j}\le j$ for every $j\ge2$. Necessity already holds on connected bipartite unicyclic graphs with a leaf.
- [Proposition 3.3](sections/03-alternating.tex) identifies equality when the bounds are strict and a perfect matching exists. Precisely the cards obtained by deleting a neighbour of a leaf attain the full coefficient.
- [Proposition 4.1](sections/04-examples.tex) gives connected bipartite graphs with a leaf and overlapping even cycles on which the minimum underestimates the missing coefficient by an unbounded factor. This leaves open the possibility of a different reconstruction rule for that class.

The paper uses [Mira-Albanés, Theorem 6.3, pp. 22–23](https://arxiv.org/pdf/2612.29742v1#page=22) for the cycle weights and includes a direct derivation. The ordinary matching analogue is due to [Li, Shi and Trinks, Theorem 3.2 and Corollary 3.3](https://doi.org/10.5614/ejgta.2015.3.1.4), numbered [Theorem 6 and Corollary 7 in the preprint](https://arxiv.org/pdf/1404.3469v1#page=4).

## Build and reproduce

From this directory, with TeX Live 2025 or a compatible pdfLaTeX and BibTeX installation, run

~~~sh
latexmk -pdf -halt-on-error -interaction=nonstopmode main.tex
~~~

The output is main.pdf. The linked copy uses the descriptive filename above. Both diagrams are drawn by TikZ.

The verification program uses only the Python standard library, version 3.10 or later. Run with assertions enabled.

~~~sh
python3 -B scripts/check_deck.py
~~~

The program computes a determinant table by averaging each permutation term over all labellings and summing over subsets of the edges present. It compares this table with a separate recursion over covers. It tests all 33,868 labelled simple graphs of orders zero through six and their 202,013 vertex deletions. Of these graphs, 14,358 meet the promise of Theorem 1.1. Their full coefficient lists are reconstructed from sorted decks.

On the 15,699 nonempty even-order graphs in this range whose even cycles are pairwise edge-disjoint, the program checks the card inequality and the strict equality criterion for the labelling average. It also tests the four endpoint assignments for $c_4$ and $c_6$ on each graph, giving 62,796 tests, with repetitions when a cycle length is absent. Further examples cover the two sharpness constructions, bare cycles, pairs of cycles joined by a bridge, the equal decks of a six-cycle and two disjoint triangles, and the overlapping cycles of Proposition 4.1.

## AI assistance and verification

OpenAI models, including Codex, assisted with developing and reviewing the arguments, checking sources, preparing the manuscript and writing the verification program. The review was an AI-assisted self-review. The proofs are independent of the finite checks. This preprint has not undergone external peer review or formal verification.
