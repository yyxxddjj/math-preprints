# The Sharp Growth Rate in Han's Question on Adjacent Fourier Coefficients

**Kun He** · Renmin University of China · [hekun2023@ruc.edu.cn](mailto:hekun2023@ruc.edu.cn)

**Wenjie Jian** · Beijing Institute of Technology · [1120233310@bit.edu.cn](mailto:1120233310@bit.edu.cn)

Preprint · 1 January 2027

[Paper (18 pages)](2027-01-han-adjacent-fourier-en.pdf) · [LaTeX](main.tex) · [Sections](sections/) · [Bibliography](refs.bib) · [Source ZIP](2027-01-han-adjacent-fourier-en-source.zip)

## Main result

For a nonconstant Boolean sign on the uniform cube, define

$$
Q_i(f)=\frac{\sum_{T\subseteq [n]\setminus\{i\}}|\widehat f(T)\widehat f(T\cup\{i\})|}{I_i(f)}
\qquad (I_i(f)>0).
$$

[Theorem 1.1](sections/introduction.tex) proves that the maximum over functions of the minimum over relevant coordinates is $\Theta(\sqrt n/\ln n)$. The same order holds for the largest influence-weighted average. [Han's Question 3.1, equation (3.18)](https://arxiv.org/pdf/2312.08271v2#page=11) asked for a constant bound. [Shmalo, Theorem 1.1](https://zenodo.org/records/24140172) had already given read-once formulas with logarithmic growth at every coordinate.

The [upper bound](sections/upper.tex) uses an [entropy estimate](sections/selection.tex) for a subset chosen after seeing a Fourier sample. The [lower bound](sections/construction.tex) holds simultaneously at all coordinates of a monotone cyclically invariant function for every sufficiently large dimension. Its positive output probability can tend to any prescribed value in $(0,1)$. On projective lines the symmetry can be triply transitive.

The examples have Fourier entropy and total influence both of order $\ln n$. The general Fourier entropy–influence conjecture remains open. [Section 5](sections/logarithm.tex) explains the uniform estimate for vanishing exponents that would be equivalent to it.

## Rebuilding the paper

The source archive contains the main file, all five sections and the BibTeX database. The figure is drawn in TikZ. From the directory containing `main.tex`, a standard TeX Live installation can build the PDF with `latexmk -pdf main.tex` using pdfLaTeX and BibTeX.

## Verification and AI assistance

AI tools assisted with proof development, literature checks, drafting and revision. Separate AI reviews examined the upper bound, the construction and the complete manuscript. The proofs are mathematical arguments and do not depend on computation. The preprint has not undergone external peer review or formal verification.
