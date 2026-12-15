# Quantitative Exponential Geometry and Exact Computation

**Kun He and Wenjie Jian** · QEG II · Expanded version, 15 December 2026

[PDF · 197 pages](quantitative-exponential-geometry-en.pdf) · [LaTeX archive](QEG-II-source.zip) · [Main file](main.tex) · [QEG I](../2026-12-quantitative-schanuel/) · [Problem index](../README.md#quantitative-exponential-geometry)

This directory contains the English research draft and its LaTeX sources. The title page records the arithmetic inputs and the AI disclosure. The paper has not been formally verified. The companion paper is [A Quantitative Strengthening of Schanuel’s Conjecture](https://github.com/yyxxddjj/math-preprints/tree/5774a04be58921e0c859f533f510c5daa15f330d/2026-12-quantitative-schanuel). Citations to QEG I use that revision.

## Reading the paper

The three linked pages after the abstract index questions from the literature (ii), power predicates, repeated visits and root order (iii), and classical problems revisited (iv). Section 2.3 lists selected bit bounds with their fixed parameters. The arithmetic assumptions are stated separately in Section 3. Some estimates use the existence of computable exponents for which we have no practical values.

* **Parts I–II** develop separation after exact cancellation and apply it to signs, lengths and leading digits.
* **Part III** counts and orders real roots for every fixed term bound under the affine lifting assumption. The counting proof provides finite tables independent of input length. We do not give a way to generate them from the term bound.
* **Parts IV–VI** treat implicit constants, mixed powers, real exponential geometry, discrete orbits and continuous time.
* **Parts VII–VIII** treat extremal bounds, nested extensions, complex boxes, the converse reduction and different presentations of one computable real field.
* **Part IX** derives bounds for unit equations, produces lattice descriptions and treats several power predicates. The integer result covers every triple of bases greater than one. For longer lists it covers multiplicatively independent bases or multiplicative rank at most two.
* **Part X** treats finite ordered visits and infinitely many visits from one starting point. The finite decision theorem has restrictions on modulus rank or visit count. For diagonalizable real algebraic matrices, Theorem 37.1 computes the closure of the initial points giving infinitely many visits without a lifting input. The quantitative bound of Theorem 37.6 uses discrete lifting.

## New sections

[Root order and Newton iteration](sections/ordered-roots.tex) · [Unit equations](sections/unit-equations.tex) · [Affine lattices](sections/affine-lattices.tex) · [Several power predicates](sections/several-powers.tex) · [Finite and infinite visits](sections/returns.tex)

## What changed in the expanded version

All earlier theorem numbers are retained. Sections 10.6–10.9 add ordered sign tables, comparisons of rational powers, real roots of a gcd and a distinction between rounding and finding an explicit rational Smale starting point. Sections 33–37 give the new arguments in Parts IX and X. Section 35.5 combines the independent-base theorem with the effective descriptions of Dong and Shafrir. Section 38 contains the conclusions. The earlier edition remains available in [the repository history](https://github.com/yyxxddjj/math-preprints/tree/49d4cb0ebc607c1bcbac24ffb630c5e75e3d2450/2026-12-quantitative-exponential-geometry).

## Build

Run `latexmk -pdf main.tex` with pdfLaTeX and BibTeX. The document was tested on TeX Live 2025 with the alphaurl bibliography style. A manual build runs pdfLaTeX, BibTeX, then pdfLaTeX until cross-references and backreferences stabilize.

The six bibliography databases are `refs.bib`, `real.bib`, `one.bib`, `roots.bib`, `bases.bib` and `visits.bib`. The ZIP includes a convenience copy of `main.bbl`. All figures use TikZ. No external graphics, private file paths or shell escape are required.
