# Ray class fields from one absolute value

*Stark derivatives and the elliptic gamma function*

**Kun He** — Renmin University of China, [hekun2023@ruc.edu.cn](mailto:hekun2023@ruc.edu.cn)

**Wenjie Jian** — Beijing Institute of Technology, [1120233310@bit.edu.cn](mailto:1120233310@bit.edu.cn)

[Read the paper](one-complex-place-en.pdf) · [Source ZIP](one-complex-place-en-source.zip) · [LaTeX source](main.tex) · [Bibliography](refs.bib)

For a number field with one complex place and $r$ real places, we construct a cofinal family of narrow ray class fields using one positive real value per modulus and at most $\max(0,r-1)$ fixed square roots. If $K$ is the subfield on which all real conjugations agree, the input $X$ generates $(K\overline K)\cap\mathbb R$ over $\mathbb Q$. An inertia quotient computed inside $k(X)$ generates $K$ over $\mathbb Q$.

For a complex cubic field, one squared modulus of a smoothed elliptic gamma value suffices. The construction permits enlargement of the input modulus. For a general smoothing prime as in Theorem 1.2 we take the $N$th power of the squared modulus, where $N$ is the enlarged ray class number. For the additional ray-class and norm conditions of that theorem we can use the squared modulus directly. The original complex phase remains undetermined.

## Mathematical dependencies

- Section 3 uses OpenAI's [Signed special values of Artin $L$-functions](https://raw.githubusercontent.com/openai/math/a2bbc6fd79ca59f967fa6599169d1e688ca75185/preprints/The-arithmetic-tensor-curve-December-30-2026/XV.A/paper.pdf), Theorem 1.1 and the comparisons in Section 2, and [Leading terms and arithmetic volumes for abelian varieties](https://raw.githubusercontent.com/openai/math/a2bbc6fd79ca59f967fa6599169d1e688ca75185/preprints/The-arithmetic-tensor-curve-December-30-2026/XV/paper.pdf), Sections 6–7. These links pin the December 30, 2026 editions of Papers XV.A and XV. The paper proves the required denominator bound one character at a time.
- Section 5 uses the limit formula of [Bergeron, Charollois and García, Theorem 3.2](https://arxiv.org/pdf/2311.04110v2#page=15). The explicit example with $t^3-t-1=0$ uses the classical class number formula independently of the signed Artin value theorem.
- Section 4 proves termination of exact recognition. The scripts below verify the example only. They do not implement the general exhaustive search.

## Build

With a standard TeX Live distribution containing pdfLaTeX, BibTeX and latexmk, run in this directory

~~~sh
latexmk -pdf -halt-on-error -interaction=nonstopmode main.tex
~~~

All source files are local. The build needs no network access or third-party manuscripts.

## Reproduce the example

The exact check uses Python 3 and its standard library. The interval check uses python-flint. For example, in a Python 3.11 virtual environment run

~~~sh
python3 exact.py
python3 -m pip install python-flint==0.9.0
python3 gamma_balls.py
~~~

Both scripts print JSON and exit with an error if a test fails. Run them with assertions enabled. Reference outputs are [data/exact.json](data/exact.json) and [data/gamma_balls.json](data/gamma_balls.json). Ball formatting and widths can depend on the library build.

The integer calculations cover the two trace boxes, the lattice identities, the relative polynomials, the degree-twelve polynomial for the squared modulus and the rational recovery formula. The interval calculation encloses the infinite product, including an analytic tail bound. The distance to the proposed complex value is a numerical bound. Equality of the complex values is open in this calculation.

## Status

This is a research preprint. AI systems contributed to the proofs, searches, checks, computation and writing. The paper has not undergone independent human peer review or formal verification.
