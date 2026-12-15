# Quantitative Exponential Geometry and Exact Computation

**Kun He and Wenjie Jian** · QEG II

[Read the paper (PDF, 148 pages)](quantitative-exponential-geometry-en.pdf) · [Complete LaTeX archive](QEG-II-source.zip) · [Main source](main.tex) · [QEG I](../2026-12-quantitative-schanuel/) · [Problem index](../README.md#quantitative-exponential-geometry)

For any fixed number of terms, can we count real roots even when separating two of them requires exponentially many bits? Under the affine lifting assumption in §3, we recover the counts from the cluster as a whole. The same paper develops algorithms for recurrence sequences, exponential graphs and dynamical systems.

The title page records the arithmetic assumptions and the AI disclosure. The paper has not been formally verified.

## Build

The entry point is `main.tex`. The bibliography databases are `refs.bib`, `real.bib` and `one.bib`. All the figures are drawn with TikZ. No graphics files, external databases, shell escape or private source paths are required. The ZIP archive also includes `main.bbl`, which contains the typeset bibliography.

Use pdfLaTeX and BibTeX, as in TeX Live 2025 with the alphaurl style. With latexmk, run `latexmk -pdf main.tex`. The sequence without latexmk is pdfLaTeX, BibTeX, then pdfLaTeX until cross-references and backreferences stabilize.

## Reading the paper

* The introduction gives the main consequences and a guide to their different hypotheses.
* Part III gives a self-contained reduction of sparse counting to the rational affine lifting assumption stated in Part I. The algorithm is existential for each fixed term bound. Its finite tables depend only on the term bound.
* Parts II and IV cover signs, digital information and implicit values. Part V treats real boxes, including the single-exponential case and the distinct language with one integer-power predicate.
* Parts VI through VIII treat unbounded time, extremal bounds, nested extensions, complex boxes and the converse reduction.

The cited companion preprint is [A Quantitative Strengthening of Schanuel's Conjecture](https://github.com/yyxxddjj/math-preprints/tree/5774a04be58921e0c859f533f510c5daa15f330d/2026-12-quantitative-schanuel). The theorem numbering refers to that revision.

