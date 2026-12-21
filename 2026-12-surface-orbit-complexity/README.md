# The Complexity of Orbit Hitting on Algebraic Surfaces

**Kun He** · Renmin University of China · [hekun2023@ruc.edu.cn](mailto:hekun2023@ruc.edu.cn)

**Wenjie Jian** · Beijing Institute of Technology · [1120233310@bit.edu.cn](mailto:1120233310@bit.edu.cn)

[Full paper (PDF, 34 pages)](surface-orbit-complexity-en.pdf) · [LaTeX source](main.tex) · [Sections](sections/) · [Bibliography](refs.bib)

Suppose an orbit can meet a closed target only at a given time $H$. The binary hitting-time language is either empty or contains one known word. A complete deterministic finite automaton for it needs at most two more states than the number of bits in $H$. Choosing between those two answers is PSPACE-hard.

## Results and input models

- [Theorem 1.1](sections/introduction.tex) and [its proof](sections/automorphisms.tex) give an automorphism of a smooth geometrically integral surface over the rationals. The starting point is rational, the orbit never repeats, and the target is the zero section of a trivial projective-line bundle. The equations and update formulas have degree at most two in a growing ambient space. At each input length only the initial base point varies.
- [Theorem 7.1](sections/plane.tex) fixes the projective plane and the target line. The endomorphism has sparse rational coefficients with binary exponents. The initial point uses a primitive root of unity specified by its order. In the dense version every infinite subset of the orbit is Zariski dense. [Theorem 8.1](sections/recurrences.tex) gives birational affine versions using sparse cyclotomic data.
- [Proposition 2.1](sections/outputs.tex) gives a computability equivalence between emptiness and automaton construction under effective closure and ultimate periodicity hypotheses. Polynomial-space completeness is proved for the specified [matrix-letter tables](sections/automorphisms.tex), [degree-eight integer updates](sections/finite.tex) and [two plane input classes](sections/plane.tex). The paper gives no general space upper bound for all surface morphisms.
- [Section 9](sections/counting.tex) and [Section 10](sections/projective.tex) give a different family on smooth projective surfaces with a linear automorphism and a smooth hyperplane section. Nonemptiness is NP-complete, counting isolated hits is $\#\mathrm{P}$-complete, and finding the first or last hit is $\mathrm{FP}^{\mathrm{NP}}$-complete for local tables and for the explicit matrix form of Corollary 10.3. The latter uses the matrix and vectors directly.
- [Theorem 9.4](sections/counting.tex) shows that even one-way nondeterministic automata for the canonical binary hitting times can require superpolynomially many states. Every individual hit still has polynomial bit length. [Proposition 9.3](sections/counting.tex) constructs a minimum binary DFA with an NP oracle in time polynomial in the combined input and output size.

The proofs determine the hit sets directly. They do not require the general dynamical Mordell–Lang theorem for surfaces or a general decision algorithm for polynomial recurrences.

## AI use and verification

OpenAI's Codex proposed and developed the main proof constructions, wrote the first English draft, checked the cited sources and revised the manuscript. Separate AI sessions reviewed the proofs by section and as a complete paper. The preprint has not undergone human peer review. The reductions have not been formally verified.

## Build

From this directory, with pdfLaTeX, BibTeX and the standard TeX Live packages installed, run

```sh
latexmk -pdf -jobname=surface-orbit-complexity-en main.tex
```

Both figures are drawn in TikZ. The build requires no network access.
