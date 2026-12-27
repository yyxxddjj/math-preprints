# Equivariant Zeta Orders and the Birch and Swinnerton-Dyer Rank Formula over Finitely Generated Fields

**Kun He** · Renmin University of China · [hekun2023@ruc.edu.cn](mailto:hekun2023@ruc.edu.cn)

**Wenjie Jian** · Beijing Institute of Technology · [1120233310@bit.edu.cn](mailto:1120233310@bit.edu.cn)

[Read the English preprint](2026-12-equivariant-tate-bsd-en.pdf) · [LaTeX source](main.tex) · [Bibliography](references.bib) · December 2026

## Results

For a finitely generated field $K$, let $D$ be the dimension of an integral arithmetic model. It equals $1+\operatorname{trdeg}_{\mathbb Q}K$ in characteristic zero and $\operatorname{trdeg}_{\mathbb F_p}K$ in characteristic $p$. The product in the rank statement runs over **all closed points** of a good model. Orders count zeros positively.

* **Theorem 1.1** computes the order at $D$ for each complex Artin twist $\tau$ and each endomorphism idempotent $e$ of an abelian variety $A/K$. For $G=\operatorname{Gal}(L/K)$ it is $\dim_{\mathbb C}\operatorname{Hom}_G(\tau,e(A(L)\otimes\mathbb C))$. In characteristic zero the product continues holomorphically to $\operatorname{Re}t>D$ and a disk about $D$, with no zeros in that open half-plane. In positive characteristic the function is rational in $p^{-t}$.
* **Theorem 1.2** treats a finite group acting on a normal integral scheme $Y$ finite and dominant over an integral separated scheme of finite type over $\mathbb Z$. The order of each component at $\dim Y-1$ is its multiplicity in the units minus its multiplicity in the Weil divisor class group. Section 7 includes ramified fibers and actions on the constant field.
* **Corollary 1.3** gives the divisor pole and the Picard rank formulas for smooth projective geometrically connected varieties. The scalar zeta order on regular schemes is understood componentwise, using each component's dimension.
* **Theorems 3.2 and 6.1** separate the constant trace in characteristic zero and positive transcendence degree. The quotient continues to $\operatorname{Re}s>1/2$ in the shifted variable. At $s=1$ its sharp-cutoff product formula includes the prime-square correction $2^{-\nu/2}$ and a model-dependent leading coefficient.

The product result concerns a ratio when the projected constant part is nonzero. The general unsmoothed number-field product and a full arithmetic formula for the leading coefficient over arbitrary finitely generated fields are outside the conclusions. Proposition 9.2 gives a fourfold criterion that still requires algebraic cycles.

## Mathematical sources and verification

The bibliography links to the versions used. The principal number-field inputs are OpenAI's [Theorems 9.2, 9.7 and 9.18](https://github.com/openai/math/blob/0364b3e06d1c3b91010358658966a9ae79491f15/preprints/The-Birch-and-Swinnerton-Dyer-conjecture-for-abelian-varieties-over-number-fields-December-25-2026/paper.pdf), [Theorem 7.2 on Artin twists](https://github.com/openai/math/blob/0364b3e06d1c3b91010358658966a9ae79491f15/preprints/Artin-twists-and-the-equivariant-Birch-and-Swinnerton-Dyer-conjecture-December-25-2026/paper.pdf), and the [dyadic comparison in Theorem 15.3](https://github.com/openai/math/blob/0364b3e06d1c3b91010358658966a9ae79491f15/preprints/Effective-Zilber-Pink-for-mixed-Shimura-varieties-December-11-2026/paper.pdf). Section 2 records the hypotheses and reductions used. In characteristic $p$ the scalar inputs come from [the divisor cycle theorem](https://github.com/openai/math/blob/0364b3e06d1c3b91010358658966a9ae79491f15/preprints/The-Tate-conjecture-for-divisors-in-positive-characteristic-December-19-2026/paper.pdf) and [Ertl, Keller and Qin, Corollaries C and 2.8](https://arxiv.org/pdf/2012.01337v4).

The companion manuscript *The generalized Nagao conjecture and Frobenius averages in fibrations* shares the geometric trace comparison. The present proof is self-contained relative to the cited mathematical results and uses no result from the companion manuscript.

OpenAI's Codex assisted with mathematical development, source comparisons, writing and reviews in separate AI sessions. The cited preprints are used as external results. Their complete proofs were not independently reconstructed. This manuscript has not undergone independent human peer review or formal verification. No priority claim is made.

## Building the paper

The source is split into sections loaded by `main.tex`. All required source files and `references.bib` are in this directory. A standard TeX Live installation with pdfLaTeX, BibTeX and latexmk suffices. No network or shell escape is required.

```sh
latexmk -pdf -interaction=nonstopmode -halt-on-error -file-line-error main.tex
cp main.pdf 2026-12-equivariant-tate-bsd-en.pdf
```
