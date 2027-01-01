# From weight-two paramodular newforms to abelian varieties at arbitrary level

**Kun He** (Renmin University of China, [hekun2023@ruc.edu.cn](mailto:hekun2023@ruc.edu.cn)) and **Wenjie Jian** (Beijing Institute of Technology, [1120233310@bit.edu.cn](mailto:1120233310@bit.edu.cn))

[Read the paper](paramodular-correspondence-en.pdf) · [Source ZIP](paramodular-correspondence-en-source.zip) · [LaTeX source](main.tex) · [Bibliography](refs.bib) · [Example check](check_example.py)

Theorem 1.1 recovers a simple isogeny class from a rational weight-two paramodular nonlift newform of any exact level $N$. The possibilities are an abelian surface of conductor $N$ and an abelian fourfold of conductor $N^2$ with indefinite quaternionic multiplication over the ground field. The identity of spin and Hasse–Weil factors includes bad primes, with the spin factor squared for fourfolds. Theorem 2.1 treats general-type representations over totally real fields with a marked embedding of the endomorphism center. Sections 8 and 9 give tests using nonzero monodromy and orders of vanishing of Artin twists.

## Scope and literature

The comparison is with [Brumer–Kramer, version 4, Definition 8.1 and Conjecture 8.2](https://arxiv.org/pdf/1004.4699v4#page=46), with the indefinite restriction. The paper retains exact newness. It treats isogeny classes and does not produce defining equations or a specified polarization. The forward direction and the definite obstruction have prior proofs. See [Hu](https://hexagonmath.org/2612.04892v1), [Bhattacharjee](https://www.alphaxiv.org/abs/2612.paramodularity-abelian-surfaces) and the historical discussion in Section 1.

The paper uses the following results as literature inputs.

- [OpenAI VII](https://raw.githubusercontent.com/openai/math/a2bbc6fd79ca59f967fa6599169d1e688ca75185/preprints/The-arithmetic-tensor-curve-December-30-2026/VII/paper.pdf), Theorems 1.1–1.2, and [VIII](https://raw.githubusercontent.com/openai/math/a2bbc6fd79ca59f967fa6599169d1e688ca75185/preprints/The-arithmetic-tensor-curve-December-30-2026/VIII/paper.pdf), Theorems 15.3, 16.2 and 18.1 and Corollary 18.3, supply the analytic, functorial and reciprocity statements.
- [OpenAI XVII](https://raw.githubusercontent.com/openai/math/a2bbc6fd79ca59f967fa6599169d1e688ca75185/preprints/The-arithmetic-tensor-curve-December-30-2026/XVII/paper.pdf), Theorem 1.1 and Corollary 7.1, give the simple isogeny factor, multiplicities and trace field.
- [Boxer–Calegari–Gee–Pilloni](https://doi.org/10.1007/s10240-021-00128-2), Theorem 2.9.3, and the packet and newform results cited in Sections 6 and 7 determine the holomorphic line, exact level and classical Hecke data.
- The order formulas in Section 9 use [OpenAI, Artin twists and the equivariant Birch and Swinnerton-Dyer conjecture](https://raw.githubusercontent.com/openai/math/0364b3e06d1c3b91010358658966a9ae79491f15/preprints/Artin-twists-and-the-equivariant-Birch-and-Swinnerton-Dyer-conjecture-December-25-2026/paper.pdf#page=32), Definition 7.1 and Theorem 7.2.

The OpenAI papers linked above are preprints. This manuscript cites their mathematical results and does not independently reprove them. OpenAI models contributed to the arguments, literature checks, drafting and revision. The manuscript has not undergone external peer review or formal verification.

## Reproduction

A TeX installation with pdfLaTeX, BibTeX and latexmk suffices. From the directory containing `main.tex` and `refs.bib`, the build command is

```sh
latexmk -pdf -interaction=nonstopmode -halt-on-error main.tex
```

The build requires no network access or external figures. The optional command below runs the exact finite checks in Section 7.3 using only the Python 3 standard library.

```sh
python3 check_example.py
```

It verifies the eight lifts, point counts $8,12$ at $5,7$, discriminants $-16,-12$, their different splitting behavior at $17$ and the commuting left and right actions on all $64$ basis triples. The proof of the correspondence is independent of this script.
