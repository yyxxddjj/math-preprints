# The Minimum Permanent of a Correlation Matrix with Prescribed Least Eigenvalue

**Kun He** (Renmin University of China, hekun2023@ruc.edu.cn)

**Wenjie Jian** (Beijing Institute of Technology, 1120233310@bit.edu.cn)

[Preprint (PDF)](main.pdf) · [LaTeX](main.tex) · [Bibliography](refs.bib) · [Exact certificate](certificate.json)

## Result

Let $A$ be an $n\times n$ Hermitian positive semidefinite matrix with unit diagonal, $n\ge 2$, and let $t=1-\lambda_{\min}(A)$. With $J$ the all-ones matrix, Theorem 1.1 gives

$$
\operatorname{per}A\ge\operatorname{per}Y_n(t),\qquad
Y_n(t)=I+\frac{t}{n-1}(I-J).
$$

Equality holds precisely at the diagonal unitary conjugates of $Y_n(t)$. For real matrices, diagonal signs suffice. The case $t=1$ is Pierce's conjecture. The infimum over all orders at fixed $t$ is $e^t/(1+t)$. Appendix E gives a separate sharp weighted remainder for normalized corank-one projections.

Schubr's [edition 10, Theorem 1.2](https://research.luminaryoddities.org/LO-2026-0578/v/10) covers the singular case through order eight. We use the trace argument and the order-four permutation decomposition, with proofs included. From order five the paper uses a common induction. It requires no external sum-of-squares data.

## Reproduction

Run the following from this directory. The three Python programs use only the standard library of Python 3.9 or newer. They read local files, make no network calls and require assertions to be enabled. A failed check exits with a nonzero status.

```sh
python3 -I verify.py
python3 -I interpolate.py
python3 -I gram.py
```

- [verify.py](verify.py) is the proof computation. It verifies the finite orders from 5 through 100, the analytic reduction for $n\ge100$ at both moment endpoints, a closed cover of the kernel parameters and all polynomial sign tests. It regenerates the certificate before comparing with the supplied JSON.
- [interpolate.py](interpolate.py) cross-checks the finite-order curves and the 12 chord and endpoint tests in Appendix C. It uses a different formula for the curves, rational evaluations of the original functions, Lagrange interpolation, and a second conversion to Bernstein coefficients. All 18,180 interpolation nodes are interior. The sign conclusions come from the entire reconstructed coefficient arrays, including their boundary coefficients.
- [gram.py](gram.py) is a diagnostic for the complex identities. It checks regular simplices and nonreal Gram matrices with nonuniform null vectors in orders five and six. It uses Gaussian integers with exact rational normalization. Only the simplices are used for identities that require stationarity.
- [Optional Lean checks](lean/README.md) cover selected algebraic identities and finite arithmetic. They are separate from the proof computation.

### Certificate format

To produce a new copy, run `python3 -I verify.py --emit > reproduced.json`. Status messages go to standard error in this mode. The two JSON files should agree as objects. No output file is needed for the default checks.

The `signs` object has 49 entries and records a total of 17,178 strictly positive Bernstein coefficients through the following summaries. Each entry gives its four coordinate degrees, its least normalized coefficient as a rational string, and a SHA-256 digest of the full normalized array. The serialization uses increasing lexicographic order of the exponent tuples, last coordinate fastest. Each entry is one reduced Python `Fraction` string followed by a single LF, encoded in ASCII. Zero-degree axes have length one. The digest checks agreement of two computations. Neither program infers a sign from a digest.

| Keys | Variables in slot order | Paper |
|---|---|---|
| `tail.*` | $y$, unused, unused, unused | Appendix A, two moment endpoints |
| `kernel.*` | $z,y,M$, unused | Appendix B, monotonicity and bounds on $h$ |
| `5.*` through `8.*` | $z,M,Q$, unused, with $t$ in place of $Q$ for `chord` | Appendices B and C, exact small orders |
| `left.*` and `right.*` | $y,M,Q,\nu$ | Appendix C, quadratic lower bound on each piece of $\tau$ |

The `small_U` object records $U(18/25)$ for each of the four small orders. The `cover` object stores a preorder traversal of a full binary subdivision of $[0,1/9]\times[1,2]$ in $(y,M)$. Each `S` bisects $M$ at even depth or $y$ at odd depth, starting at depth zero. Visit the lower closed half first and the upper closed half second. An `R` leaf uses the row bound. A `D` leaf uses the signed radical test in Appendix B. There are 300 splits, 83 row leaves and 218 derivative leaves, with maximum depth 12.

### Building the manuscript

The only inputs to the PDF are `main.tex` and `refs.bib`, with standard LaTeX packages from TeX Live. In a clean directory containing those two files run

```sh
latexmk -norc -pdf -halt-on-error main.tex
```

Equivalently, run pdfLaTeX, BibTeX and two further passes of pdfLaTeX. The figure is drawn in TikZ. The proof computation does not run during typesetting.

## Status and verification scope

This is an AI-assisted research preprint. AI assistance included proof development, checking mathematical steps, preparing the programs, examining references and drafting the text. The mathematical reduction from a matrix minimizer to the scalar tests is proved in the paper. The programs check the stated finite calculations. The manuscript has not undergone journal peer review or end-to-end formal verification.
