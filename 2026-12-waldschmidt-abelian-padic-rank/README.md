# Waldschmidt’s Rank Conjecture and Algebraic Independence of $p$-adic Abelian Logarithms

**Kun He** · Renmin University of China · [hekun2023@ruc.edu.cn](mailto:hekun2023@ruc.edu.cn)

**Wenjie Jian** · Beijing Institute of Technology · [1120233310@bit.edu.cn](mailto:1120233310@bit.edu.cn)

[English preprint](waldschmidt-abelian-padic-rank-en.pdf) · [LaTeX source](waldschmidt-abelian-padic-rank.tex) · [Sections](sections/) · [Bibliography](refs.bib)

## Results

Let $A/\mathbb Q$ be an abelian variety simple over $\mathbb Q$. Theorem 1.1 gives the formula of [Waldschmidt, Conjecture 1](https://arxiv.org/pdf/1012.4823v1#page=1) for every subgroup $\Gamma\le A(\mathbb Q)$ and every prime $p$.

$$
\dim_{\mathrm{Lie}}\overline{\Gamma}^{\,A(\mathbb Q_p)}
=\dim_{\mathbb Q_p}\operatorname{span}_{\mathbb Q_p}\log_{A,p}\Gamma
=\min\{\dim A,\operatorname{rank}_{\mathbb Z}\Gamma\}.
$$

Theorems 1.2 and 1.3 concern an abelian variety $B$ over the algebraic numbers and an algebraic point generating a Zariski-dense cyclic subgroup. For every embedding into $\mathbb C_p$, the coordinates of its logarithm in an algebraic basis are algebraically independent over the algebraic numbers. The same assertion holds for all $2\dim B$ coordinates of the logarithm of any one algebraic lift to the universal vector extension. These statements include $p=2$ and primes of bad reduction.

## Method and scope

[Section 2](sections/rank.tex) proves the rank reduction using a determinant on the connected cyclic closure of a tuple. [Section 3](sections/overview.tex) outlines the tensor argument. [Section 15](sections/transfer.tex) constructs polynomial shifts on the original variety. [Section 16](sections/synthesis.tex) combines the two uses of compression.

The proof adapts the division grids, character estimates, height corrections and frame argument of [Fan and Wan, v1](https://hexagonmath.org/pdf/2612.01654v1). The finite-place argument uses Tate–Voloch separation on the base and its powers. The paper makes no claim about the height pairings or the projection field studied by Fan and Wan.

## External inputs and review status

The paper relies on two recent results of OpenAI at revision [`25d68c071b48`](https://github.com/openai/math/tree/25d68c071b4859f800ddbe07a3d51f37830104d2).

* [The Mumford–Tate conjecture for abelian varieties, Theorem 1.1](https://github.com/openai/math/blob/25d68c071b4859f800ddbe07a3d51f37830104d2/preprints/The-Mumford-Tate-conjecture-for-abelian-varieties-December-11-2026/build/main.tex#L87-L116) is used with [Cadoret–Moonen, Theorem A(i)](https://arxiv.org/pdf/1508.06426v1#page=1) for bounded local indices.
* The arithmetic tensor obstruction is restated in Theorem 6.2. The [Lean statement](https://github.com/openai/math/blob/25d68c071b4859f800ddbe07a3d51f37830104d2/lean/OAI/NumberTheory/Transcendence/Tensor/Robust/Spec.lean) and [assembled theorem](https://github.com/openai/math/blob/25d68c071b4859f800ddbe07a3d51f37830104d2/lean/OAI/NumberTheory/Transcendence/PadicLogarithms/Theorems.lean#L158-L161) specify the input.

The results are taken as stated at that revision. The proof does not invoke Fan–Wan Proposition 18.1 or any quantitative exponential geometry theorem.

This research preprint was developed with extensive AI assistance, including OpenAI Codex, in proof development, writing, reference checks, separate section reviews and full-manuscript review. The paper has not undergone human peer review or formal verification.

## Build

The LaTeX project includes all sources and uses pdfLaTeX, BibTeX and TikZ. The following command builds the release filename with TeX Live 2025 and latexmk from this directory.

```sh
latexmk -pdf -jobname=waldschmidt-abelian-padic-rank-en waldschmidt-abelian-padic-rank.tex
```

No network connection, external figures or shell escape are required.
