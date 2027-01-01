# Integral comparison of Artin leading terms at zero and one

**Kun He** · Renmin University of China · hekun2023@ruc.edu.cn

**Wenjie Jian** · Beijing Institute of Technology · 1120233310@bit.edu.cn

[Read the paper](artin-leading-terms-en.pdf) · [Source ZIP](artin-leading-terms-en-source.zip) · [LaTeX source](main.tex) · [References](refs.bib) · [Finite checks](checks.py)

## Result and scope

This preprint compares the signed compact cohomology bases of OpenAI with the two arithmetic classes of Breuning and Burns for finite Galois extensions of number fields. A cyclic quotient of order twice the coefficient prime detects the possible sign discrepancies. The consequences include Chinburg’s class group formulas, the global equivariant epsilon constant conjecture and finite-level Rubin–Stark integrality. The paper computes an obstruction to prescribing a full set of images in the place module and proves the required statement using a free quotient.

The global formula gives the sum of induced local classes at every prime. The inverse implication cited here for individual local classes applies at odd primes. The paper makes no assertion about a general dyadic local inverse implication or about infinite towers.

## Main dependencies

The proof uses the following public preprints as mathematical references. The links pin the PDFs to the [OpenAI repository revision of December 31, 2026](https://github.com/openai/math/tree/a2bbc6fd79ca59f967fa6599169d1e688ca75185).

- [Signed special values of Artin L-functions](https://github.com/openai/math/blob/a2bbc6fd79ca59f967fa6599169d1e688ca75185/preprints/The-arithmetic-tensor-curve-December-30-2026/XV.A/paper.pdf), Theorems 1.1 and 1.2, Sections 2 and 3. These supply the common integral orientation and its evaluations.
- [Leading terms and arithmetic volumes for abelian varieties](https://github.com/openai/math/blob/a2bbc6fd79ca59f967fa6599169d1e688ca75185/preprints/The-arithmetic-tensor-curve-December-30-2026/XV/paper.pdf), Sections 6, 7 and 11, and [Selmer heights as cup products on the arithmetic tensor curve](https://github.com/openai/math/blob/a2bbc6fd79ca59f967fa6599169d1e688ca75185/preprints/The-arithmetic-tensor-curve-December-30-2026/XIV/paper.pdf), equation (12.7).
- [The conjectures of Leopoldt and Gross–Kuz’min](https://github.com/openai/math/blob/a2bbc6fd79ca59f967fa6599169d1e688ca75185/preprints/The-conjectures-of-Leopoldt-and-Gross-Kuzmin-December-11-2026/paper.pdf), Theorem 1.2(i), for the comparison at one.
- The prior relative formula in [Periods and signed leading terms of algebraic Hecke L-functions](https://github.com/openai/math/blob/a2bbc6fd79ca59f967fa6599169d1e688ca75185/preprints/The-arithmetic-tensor-curve-December-30-2026/XV.B/paper.pdf), Corollary 76.2, uses the comparison data of that paper. The present argument identifies the arithmetic normalizations in [Breuning–Burns 2007](https://doi.org/10.1112/S0010437X07002874) and [Breuning–Burns 2010](https://ftp.gwdg.de/pub/EMIS/journals/DMJDMV/vol-suslin/breuning_burns.pdf).
- The finite-level statements use the conventions of [Rubin](https://doi.org/10.5802/aif.1505), [Burns–Kurihara–Sano](https://ems.press/content/serial-article-files/26320?nt=1) and [Burns–Sano, version 2](https://arxiv.org/abs/2211.00276v2). The free quotient method has precedents in [Weil–Stark elements I](https://arxiv.org/abs/2111.11109v2) and [II](https://arxiv.org/abs/2310.10581v1).

## Building and checking

Use a standard TeX Live installation with pdfLaTeX, BibTeX and latexmk. Run the following in the directory containing `main.tex`. No downloaded references or private files are required for compilation.

```sh
latexmk -pdf -interaction=nonstopmode -halt-on-error main.tex
```

The output is `main.pdf`. The distributed PDF is named `artin-leading-terms-en.pdf`.

The optional command `python3 checks.py` uses only the Python 3.9+ standard library. It checks finitely many graded permutations, cyclic sign tuples and the cubic example. The mathematical proofs do not depend on this program.

OpenAI systems assisted with the mathematical arguments, literature comparisons, checks and drafting. The manuscript has not been formally verified or peer reviewed.
