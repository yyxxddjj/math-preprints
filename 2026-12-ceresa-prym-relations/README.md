# Reduced Abel–Jacobi Relations, Ceresa Cycles, and Abelian Varieties of Weil Type

**Kun He** · Renmin University of China · [hekun2023@ruc.edu.cn](mailto:hekun2023@ruc.edu.cn)

**Wenjie Jian** · Beijing Institute of Technology · [1120233310@bit.edu.cn](mailto:1120233310@bit.edu.cn)

[English preprint · 33 pages](ceresa-prym-relations-en.pdf) · [LaTeX](main.tex) · [Sections](sections/) · [Bibliography](refs.bib)

## Abstract

The maximal level-one Hodge substructure can grow at a special fiber. We show that, after quotienting by this substructure separately in every fiber, finitely many admissible normal functions for the same polarized integral variation of weight $-1$ have only finitely many rational relation spaces. One finite collection of closed subvarieties describes all the relation loci. We apply this to modified diagonals, to Galois separation on fixed elliptic cubes, and to the Prym–Ceresa construction on a unitary period domain. In the last application a dimension estimate at each individual point gives infinite rank for every split sixfold of the specified Weil type, including CM points.

## Results and scope

* **[Theorem 1.1](sections/03-relations.tex)** describes the exact reduced relation loci on a smooth complex quasi-projective base. The local estimate in [Section 2](sections/02-optima.tex) applies even on singular subvarieties. Independence of reduced values implies independence in rational Griffiths groups. Reduced vanishing alone does not establish algebraic equivalence.
* **[Theorems 1.2 and 4.3, Corollary 4.4](sections/04-curves.tex)** strengthen [Shnidman–Sweeting, Conjecture 7.1](https://arxiv.org/pdf/2612.00332v1#page=17) for the canonical modified diagonal or primitive Ceresa value. With full generic group and a nontorsion witness, Griffiths nonvanishing holds away from finitely many complex parameters on any irreducible base curve of a smooth family of genus at least three. Complete intersections of each fixed multidegree of genus at least three admit a nonempty Zariski open set of nonvanishing. Among smooth degree-$d$ plane equations for $d\ge4$ over a fixed number field $F$, the exceptional proportion at absolute projective height at most $B$ is $O_{d,F}(B^{-[F:\mathbb Q]})$.
* **[Theorem 1.3](sections/05-quartics.tex)** gives a finite set of algebraic exceptions for the symmetric quartic pencil with $t\notin\{0,1,4,\infty\}$ and excludes $t=35$ from that set. We do not determine the full set. A separate two-place argument proves density one without the full dyadic image assertion in the proof of Theorem B of Shnidman–Sweeting v1.
* **[Theorem 1.4](sections/06-cubes.tex)** extends [Long's separation theorem](https://hexagonmath.org/pdf/2612.02699v1) beyond the odd-pole case. On the geometric cube of any elliptic curve over a number field, the projected dyadic classes have pairwise disjoint sets of irreducible Galois constituents. For CM curves the target is the two-dimensional outer summand of the symmetric cube. Fields of definition vary.
* **[Theorem 1.5](sections/08-specialization.tex)** gives countably infinite rank of the reduced image and the rational Griffiths group in codimensions $2$ through $\dim B-1$. The field acting on $B$ is $\mathbb Q(\sqrt{-3})$, Rosati acts by conjugation, and the signatures are $(3,q)$ for $0\le q\le3$. For $q=3$ the polarized rational Hermitian space must be split. This extends the very general result of [Keast–Kerr, Theorem 3.6](https://sigma-journal.com/2018/116/sigma18-116.pdf#page=14) in the split family. [Section 7](sections/07-pryms.tex) constructs the relevant monodromy translation.
* **[Corollary 1.6 and Proposition 9.1](sections/09-covers.tex)** use a genus-four Jacobian to obtain the rank result on any smooth projective resolution of a cyclic triple cover of projective three-space branched over six planes in general position. Algebraic correspondences in both directions identify the invariant projection of the reduced cycle image on the Jacobian with the full reduced image on the resolution. For crepant resolutions the rank conclusion also follows from the [companion paper on threefolds with trivial canonical bundle](../2026-12-calabi-yau-abel-jacobi/). This proof is independent of that result.

## Sources and verification

The finiteness input is [Goel's mixed Hodge preprint, v2](https://github.com/david44hello/paper_mixed-hodge-zilber-pink-conjecture/blob/cc69c446f1bc112a987a154cf6053c1bb8fb1c65/paper/mixed_hodge_zilber_pink_conjecture_v2.tex). The geometric applications use Lemma 2.1 and Theorem 2.2 with [OpenAI's finite-precision comparison, Theorem 7.6](https://github.com/openai/math/blob/25d68c071b4859f800ddbe07a3d51f37830104d2/preprints/Effective-Zilber-Pink-for-mixed-Shimura-varieties-December-11-2026/build/main.tex#L2831-L2865). The assertion for abstract variations uses Goel's Theorem 5.2 and its additional descent inputs. Goel's Section 8 already gives Ceresa independence off a proper closed subset in powers of curve moduli and geometric infinite rank on all abelian threefolds. We also use [Goel's dyadic comparison, Corollary D](https://hexagonmath.org/pdf/2612.04102v1#page=2), only at the prime two.

AI systems, including OpenAI's Codex, contributed to the research, source checks, proofs, writing, computations and revisions. Separate AI readers reviewed the sections and the assembled paper. We rely on the cited theorems in the indicated versions. The checks do not constitute an independent reconstruction of the underlying arithmetic comparison theory, human peer review or formal verification of the paper.

## Building and checking

Run the following commands in this directory with a full TeX Live installation and Python 3.9 or later.

```sh
latexmk -pdf -interaction=nonstopmode -halt-on-error main.tex
python3 check_k4.py
python3 check_prym.py
```

The build produces `main.pdf`. The distributed PDF is named `ceresa-prym-relations-en.pdf`. For a byte-level check, two clean builds with TeX Live 2025, latexmk 4.86a, the same time zone (UTC−05), `SOURCE_DATE_EPOCH=1797860335` and `FORCE_SOURCE_DATE=1` produced the same PDF (SHA-256 `d8c00880d988bb9673e3562a06980449564b9730ee293dc980df61cee6f11ec9`). Both scripts use only the Python standard library. [Appendix A](sections/11-certificates.tex) gives the formulas and their geometric interpretation.

| Computation | Exact result |
|---|---|
| [Tetrahedral graph](check_k4.py) | Determinant $-8192$, orders $16$ and $8$ |
| [Nine Prym products](check_prym.py) | Determinants $11,8,15$ modulo $19,31,43$ for cube roots $7,5,6$ |

The scripts check finite linear algebra. Nonvanishing in characteristic zero in the second computation follows from the nonzero determinant modulo $19$.
