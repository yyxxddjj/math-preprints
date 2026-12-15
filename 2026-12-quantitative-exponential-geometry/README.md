# Quantitative Exponential Geometry and Exact Computation

**Kun He and Wenjie Jian** · QEG II · Revised 15 December 2026

[PDF · 161 pages](quantitative-exponential-geometry-en.pdf) · [LaTeX archive](QEG-II-source.zip) · [Main file](main.tex) · [QEG I](../2026-12-quantitative-schanuel/) · [Problem index](../README.md#quantitative-exponential-geometry)

For any fixed number of terms, can we count real roots even when separating them requires exponentially many bits? Under the affine lifting assumption in §3, we count the real roots in a cluster without isolating them individually. The title page records the arithmetic assumptions and the AI disclosure. The paper has not been formally verified.

## Build

The entry point is `main.tex`. The bibliography databases are `refs.bib`, `real.bib` and `one.bib`. All the figures are drawn with TikZ. No graphics files, external databases, shell escape or private source paths are required. The ZIP archive includes `main.bbl`, a convenience copy of the typeset bibliography.

Use pdfLaTeX and BibTeX, as in TeX Live 2025 with the alphaurl style. With latexmk, run `latexmk -pdf main.tex`. The sequence without latexmk is pdfLaTeX, BibTeX, then pdfLaTeX until cross-references and backreferences stabilize.

## Reading the paper

The two clickable index pages immediately after the abstract provide links to the original questions and the corresponding results. Page ii covers the six conditional applications and three related unconditional answers. Page iii compares alternative derivations of classical results. The algorithms in the guide in §2.3 each have their own parameter restrictions.

The revision preserves the earlier theorem numbers. It expands §10 to include sign determination for the toric A-discriminant (Theorem 10.2), and §19 to handle real algebraic input for simple recurrences (Theorem 19.7). Section 32 gives two unconditional low-order thresholds over a computably presented field (Theorem 32.1). Theorem 32.2 separates unconditional reductions between presentations from a Turing-degree classification using QEG I. The conclusions are now in §33.

* The introduction gives the main consequences and a guide to their different hypotheses.
* Part III gives a self-contained reduction of sparse counting to the rational affine lifting assumption stated in Part I. The proof gives a machine for each fixed term bound. Its finite tables depend only on that bound, and the proof gives no algorithm to generate them from the bound.
* Parts II and IV cover signs, digital information and implicit values. Part V treats real boxes, including the single-exponential case and the distinct language with one integer-power predicate.
* Parts VI through VIII treat unbounded time, extremal bounds, nested extensions, complex boxes, the converse reduction and the effect of the coefficient presentation.

The cited companion preprint is [A Quantitative Strengthening of Schanuel's Conjecture](https://github.com/yyxxddjj/math-preprints/tree/5774a04be58921e0c859f533f510c5daa15f330d/2026-12-quantitative-schanuel). The theorem numbering refers to that revision.

