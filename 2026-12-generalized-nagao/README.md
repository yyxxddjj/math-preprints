# The generalized Nagao conjecture and Frobenius averages in fibrations

**Kun He** · Renmin University of China · [hekun2023@ruc.edu.cn](mailto:hekun2023@ruc.edu.cn)

**Wenjie Jian** · Beijing Institute of Technology · [1120233310@bit.edu.cn](mailto:1120233310@bit.edu.cn)

[Read the preprint](2026-12-generalized-nagao-en.pdf) · [Main TeX file](main.tex) · [Bibliography](references.bib)

## Results

For a proper flat fibration of smooth projective varieties over a number field with geometrically integral generic fiber, we study two prime averages of fiberwise Frobenius traces. With the normalization of [Hindry, Pacheco and Wazir](https://arxiv.org/pdf/math/0311417v2), the reduced first trace recovers the Mordell–Weil rank of the generic Picard variety modulo the constant part. The second trace recovers the generic Néron–Severi rank.

- Theorem 1.1 gives a power saving for the sharp cutoff, a smooth estimate and meromorphic continuation to $\Re s>1/2$ in a common normalization. For a geometrically integral base it also permits a class function on any fixed finite Galois group of constants. Section 4.4 treats a larger field of constants for the scalar formulas.
- Theorem 1.2 computes the effect of using the actual number of base points and the effect of keeping the constant trace for a geometrically integral base of positive dimension. Section 5 gives two constant families and compares products over rational points and over all closed points.
- The ranks refer to the generic fiber. The paper makes no prediction about the average rank of specializations at integer parameters.

## Proof and sources

[Section 2](averages.tex) reduces the prime sums to two representations. [Section 3](geometry.tex) identifies their finite Galois constituents. [Section 4](counts.tex) recovers their traces and checks the Frobenius polynomials. [Section 5](normalizations.tex) proves the normalization formulas.

The proof uses the dyadic comparison in [Goel, Corollary 3.5](https://hexagonmath.org/pdf/2612.04102v1#page=5) and [OpenAI, Theorem 15.3](https://raw.githubusercontent.com/openai/math/0364b3e06d1c3b91010358658966a9ae79491f15/preprints/Effective-Zilber-Pink-for-mixed-Shimura-varieties-December-11-2026/paper.pdf#page=136), and the prime trace and pole results of [OpenAI, Theorems 9.2 and 9.7](https://raw.githubusercontent.com/openai/math/0364b3e06d1c3b91010358658966a9ae79491f15/preprints/The-Birch-and-Swinnerton-Dyer-conjecture-for-abelian-varieties-over-number-fields-December-25-2026/paper.pdf#page=68). The unreduced residue also uses the number-field central order theorem. The bibliography pins the preprint versions. The discussion of Remarks 1.6 and 1.7 of Hindry, Pacheco and Wazir applies specifically to arXiv version 2.

AI systems assisted with the mathematical development, literature checks, writing and review. Separate AI readers checked the arguments. The cited preprints are used as sources of theorems and were not re-proved in full. No independent human peer review or formal verification is claimed.

## Rebuilding

Use a full TeX Live installation with pdfLaTeX, BibTeX and latexmk. From a copy of this directory, the following commands rebuild the paper.

```sh
latexmk -pdf -halt-on-error -interaction=nonstopmode main.tex
cp main.pdf 2026-12-generalized-nagao-en.pdf
```

The build uses the local TeX files and bibliography only. It requires neither shell escape nor network access.
