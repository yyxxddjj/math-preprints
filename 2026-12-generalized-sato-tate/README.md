# Frobenius Conjugacy Classes and Sato–Tate Laws over Finitely Generated Fields

**Kun He** · Renmin University of China · [hekun2023@ruc.edu.cn](mailto:hekun2023@ruc.edu.cn)

**Wenjie Jian** · Beijing Institute of Technology · [1120233310@bit.edu.cn](mailto:1120233310@bit.edu.cn)

[Read the preprint](2026-12-generalized-sato-tate-en.pdf) · [Main TeX file](main.tex) · [Bibliography](references.bib) · [TeX source ZIP](2026-12-generalized-sato-tate-en-source.zip) · [Finite checks](checks/)

A single characteristic polynomial can represent several conjugacy classes in the compact group governing a family of Galois representations. This paper studies the normalized semisimple classes selected by Frobenius itself.

## Results

- **Theorem 1.1 and Corollary 1.2** give a common class at every closed point of a suitable open arithmetic model for whole cohomological degrees of abelian Hodge type. The base field may be any finitely generated field of characteristic zero. The theorem allows a finite Galois quotient and disconnected monodromy. It covers all degrees of projective irreducible hyperkähler varieties. The comparison allows a separate change of basis at each auxiliary prime.
- **Theorem 1.3** gives equidistribution at each realization of a connected compatible system when its Weyl group is normal among the symmetries of its labelled weights. Proposition 4.5 identifies two exceptional highest weights of type $C_4$ for one absolutely irreducible label with almost simple derived group.
- **Theorem 1.4** treats joint classes of regular four-dimensional symplectic systems of positive odd weight over number fields, including disconnected groups. It gives a power saving for each fixed character and a holomorphic Euler logarithm for each nontrivial irreducible representation in $\Re s>1/2$. Theorems 1.3 and 1.4 concern each fixed realization separately.
- **Sections 7 and 8** give applications to Dwork quintics, their split toric mirrors and the joint distribution of height, geometric Picard number and trace for K3 surfaces. Independence of the mirror factors is asserted for distinct rational parameters in the stated range. The general algebraic-parameter law uses the actual joint group.

The general question for arbitrary smooth projective varieties remains open. All Euler products concern the indicated good places or the specified open model.

## Guide to the proof

[Character estimates](characters.tex) reduce the analytic problem to the field of values of algebraic representations. [Specialization and descent](geometry.tex) treat the geometric case using number-field fibers with prescribed residue fields. [The Weyl argument](weyl.tex) uses local choices of classes and the action on a finite spectral fiber. The [single-system analysis](symplectic.tex) and [joint argument](joint.tex) control extensions of stable types on cyclic components. The applications are in [quintics.tex](quintics.tex) and [k3.tex](k3.tex).

The main inputs are [OpenAI, Theorems 2.3, 9.2, 9.7, 9.8, 9.18 and 9.21](https://raw.githubusercontent.com/openai/math/0364b3e06d1c3b91010358658966a9ae79491f15/preprints/The-Birch-and-Swinnerton-Dyer-conjecture-for-abelian-varieties-over-number-fields-December-25-2026/paper.pdf) and the comparison at 2 in [Goel, Theorems A, B and 8.1](https://hexagonmath.org/pdf/2612.04102v2). The introduction compares the number-field class law with [Pham, Theorems 1.1–1.2](https://hexagonmath.org/pdf/2612.09323v2#page=5). Section 8 discusses the overlap in ordinary density and Picard jumps with [Pham, Theorems 1.3(a)–(b) and 1.4(a)](https://hexagonmath.org/pdf/2612.09323v2#page=6). The rational mirror monodromy and the geometric decomposition are due to Pineda Montoya [for the mirrors](https://hexagonmath.org/pdf/2612.02079v1) and [for the original quintics](https://hexagonmath.org/pdf/2612.03725v1).

The [companion paper on computing Sato–Tate groups](../2026-12-computing-sato-tate-groups/) uses the same two-fiber product formula and develops an algorithm for the group and its connected monodromy field. Here the formula is used to obtain a common group across auxiliary primes. Both papers include their own arguments.

## Rebuilding

The ZIP contains all TeX inputs and the generated `main.bbl`. The [finite checks](checks/) are separate and are not required to build the paper.

Copy all the `.tex` files and `references.bib` into one directory. A full TeX Live installation with pdfLaTeX, BibTeX and latexmk suffices. Run the following command in that directory.

```sh
latexmk -pdf -interaction=nonstopmode -halt-on-error -jobname=2026-12-generalized-sato-tate-en main.tex
```

The build requires neither network access nor shell escape. It produces `2026-12-generalized-sato-tate-en.pdf`. The PDF includes linked references and a disclosure of AI use.

## Verification

AI systems assisted extensively with the mathematical development, source checks, writing and review. Separate AI readers examined sections and the complete paper. The cited preprints are used as sources of theorems. Their statements and the applications here were checked against the indicated versions. Their full proofs were not independently reproduced. No independent human peer review or formal verification is claimed.
