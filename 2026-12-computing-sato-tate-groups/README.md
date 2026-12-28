# Computing Sato–Tate Groups and Connected Monodromy Fields of Abelian Varieties

**Kun He** · Renmin University of China · [hekun2023@ruc.edu.cn](mailto:hekun2023@ruc.edu.cn)

**Wenjie Jian** · Beijing Institute of Technology · [1120233310@bit.edu.cn](mailto:1120233310@bit.edu.cn)

[Read the preprint](2026-12-computing-sato-tate-groups-en.pdf) · [Main TeX file](main.tex) · [Bibliography](refs.bib) · [TeX source ZIP](2026-12-computing-sato-tate-groups-en-source.zip) · [Finite checks](checks/)

## Result

[Theorem 1.1](sections/introduction.tex) gives a deterministic Turing algorithm for an abelian variety of arbitrary positive dimension over a finitely generated field of characteristic zero. The input consists of an exact field presentation, projective equations and a polarization, which can be taken from the embedding.

The algorithm returns

- a rational model of the full algebraic monodromy group at every prime, including equations for the individual components,
- real algebraic equations for the Sato–Tate group up to conjugacy in the unitary symplectic group, and
- the minimal connected monodromy field and the map from its Galois group to the group of components.

A prescribed finite Galois quotient may be retained in the joint computation. The result concerns termination. The paper gives no practical complexity bound or implementation for general inputs.

## Proof and examples

[Section 2](sections/algorithm.tex) explains two stopping tests. [Section 3](sections/tensors.tex) enumerates motivated tensors together with geometric data for taking conjugates. [Section 4](sections/torsion.tex) obtains lower bounds on dimension from successive division fields. [Sections 5](sections/components.tex) and [6](sections/compact.tex) recover the components, minimal field and compact group. [Section 7](sections/families.tex) treats positive transcendence degree using geometric monodromy and two closed fibers. It also gives a one-fiber variant using level four.

[Section 8](sections/applications.tex) computes moments on components. For the curve $y^2=x^3-x$, point counts at $17$ and $41$ certify the dimension at the first torsion step. A product of three elliptic curves over $\mathbb Q(t)$ illustrates why both arithmetic fibers and geometric monodromy can be necessary in the product formula.

The calculation uses [André, Theorem 0.6.2](https://www.numdam.org/article/PMIHES_1996__83__5_0.pdf#page=6), [Bogomolov’s openness result as recalled by Moonen, Remark 4.2.3](https://www.math.ru.nl/~bmoonen/Papers/FMMTC.pdf#page=34), and [OpenAI, Theorem 1.1 and Corollary 6.1](https://raw.githubusercontent.com/openai/math/0364b3e06d1c3b91010358658966a9ae79491f15/preprints/The-Mumford-Tate-conjecture-for-abelian-varieties-December-11-2026/paper.pdf). The separate [Sato–Tate theorem, Theorem 9.8 and Remark 9.9](https://raw.githubusercontent.com/openai/math/0364b3e06d1c3b91010358658966a9ae79491f15/preprints/The-Birch-and-Swinnerton-Dyer-conjecture-for-abelian-varieties-over-number-fields-December-25-2026/paper.pdf#page=72), identifies the Haar moments with limiting Frobenius moments over number fields. The algorithm does not require a general decision procedure for period relations.

AI systems were used extensively for mathematical development, checking sources, writing and review. Separate AI readers examined individual sections and the complete paper. The cited preprints were checked for their statements and applicability. Their full proofs were not independently reproduced. No human peer review or formal verification is claimed.

The [companion paper on Frobenius classes](../2026-12-generalized-sato-tate/) uses the same two-fiber product formula to transfer arithmetic monodromy to a finitely generated field. Here it is used to determine the group by finite computations. Both papers include their own arguments.

## Rebuild

The ZIP contains all TeX inputs and the generated `main.bbl`. The [finite checks](checks/) are separate and are not required to build the paper.

Use a standard full TeX Live installation with pdfLaTeX and BibTeX. The only source inputs are `main.tex`, `refs.bib` and the `sections/` directory. From a clean copy of these inputs, run

```sh
export SOURCE_DATE_EPOCH=1798416000 FORCE_SOURCE_DATE=1
latexmk -norc -pdf -halt-on-error -interaction=nonstopmode main.tex
cp main.pdf 2026-12-computing-sato-tate-groups-en.pdf
```

The environment variables fix the build timestamp. The distributed PDF was built with TeX Live 2025.

Without latexmk, run pdfLaTeX on `main.tex` once, BibTeX on `main` once, then pdfLaTeX on `main.tex` twice more. The build requires no network access, external data or shell escape.
