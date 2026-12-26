# Effective Lang Exceptional Loci in Projective Families and Applications to Hyperbolicity

**Kun He** · Renmin University of China<br>
**Wenjie Jian** · Beijing Institute of Technology

Combined preprint · December 26, 2026 · 53 pages

[Read the paper](lang-exceptional-loci-en.pdf) · [Download the LaTeX source](lang-exceptional-loci-source.zip) · [Main file](main.tex) · [Bibliography](refs.bib)

## The question

Given a smooth quintic surface and a point on it, how can we determine whether a rational or elliptic curve passes through that point? If we vary the equation of the surface, we also need to know which component of a degenerating curve contains the specified point.

We study this incidence problem in arbitrary dimension. For a projective variety with a boundary, the exceptional locus comprises the boundary and the positive-dimensional integral subvarieties that fail to be of log general type relative to it. The paper gives equations on finitely many strata of the base. With empty boundary, specialization through a prescribed point lets us compute a single closed locus in the total space.

## Reading guide

| Result | Location | Scope |
|---|---|---|
| Exact ideal and log Kodaira dimension | [Theorem 1.1](sections/introduction.tex#L57-L78) | Geometrically integral projective pairs over explicitly presented finitely generated fields of characteristic zero. The adjoint test uses the good log minimal model input (GM). |
| Equations in families of pairs | [Theorem 1.2 and Corollary 1.3](sections/introduction.tex#L84-L105) | Finite stratification with a uniform coefficient on each stratum of log general type. A varying boundary can prevent global closedness. |
| Relative closedness | [Theorem 1.4](sections/introduction.tex#L107-L136) | With empty boundary, closedness for every projective family is equivalent to absolute nondensity on smooth complex projective varieties of general type. |
| Computing the relative locus | [Theorem 1.5](sections/introduction.tex#L138-L150) · [Section 11](sections/effective.tex) | One construction uses the strata above. The other starts with an algorithm on single smooth varieties. Both give a uniform genus–degree bound. |
| Hyperbolicity of surfaces | [Theorem 1.6 and Corollary 1.7](sections/introduction.tex#L152-L177) · [Section 13](sections/applications.tex) | For each degree at least five we compute the full open locus of smooth surfaces in projective three-space containing no rational or elliptic curve. Identifying it with the Kobayashi hyperbolic locus uses the analytic assertion (S). |

The [dependency table](sections/conclusion.tex) separates the geometric algorithms from the analytic input. For smooth surfaces known to be of general type, the [direct cutoff argument](sections/effective.tex#L73) computes the low-genus incidence without (GM) or (S). The results establish termination without a practical running-time estimate.

## Earlier versions and citations

This manuscript supersedes the following two preprints of December 20, 2026. Both directories retain the original PDFs and sources for readers following earlier citations.

| Earlier preprint | Correspondence in the combined paper |
|---|---|
| [Computing the Geometric Lang Exceptional Locus](../2026-12-geometric-lang-locus/) | Theorems 1.1–1.2, Corollary 1.3, equations (1.1)–(1.3) and Proposition 4.1 keep their numbering. |
| [Relative Lang Exceptional Loci and Hyperbolicity of Projective Surfaces](../2026-12-relative-lang-locus/) | Theorems 1.1–1.3 and Corollary 1.4 correspond to Theorems 1.4–1.6 and Corollary 1.7. |

For new citations, use the combined title and the date above. [Section 11.2](sections/effective.tex#L27-L41) explains how the stratified computation and specialization argument fit together.

## Preparation and verification

AI systems including OpenAI Codex assisted with proof development, reference checks, drafting, revision and the synthesis of the two preprints. Separate AI readers examined the earlier versions. The combined manuscript has not undergone human peer review or formal verification. See the [authors' note](sections/notice.tex).

The source archive includes the BibTeX database and the generated bibliography. All figures are drawn in LaTeX. The PDF was built with pdfLaTeX and BibTeX on TeX Live 2025.
