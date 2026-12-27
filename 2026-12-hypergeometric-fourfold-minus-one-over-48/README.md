# An Explicit Rational Surface and the Rational Hodge Conjecture for the $\Phi_2\Phi_3\Phi_4$ Hypergeometric Fourfold at $u = -1/48$

**Kun He** · Renmin University of China · [hekun2023@ruc.edu.cn](mailto:hekun2023@ruc.edu.cn)

**Wenjie Jian** · Beijing Institute of Technology · [1120233310@bit.edu.cn](mailto:1120233310@bit.edu.cn)

[English preprint · 39 pages](2026-12-hypergeometric-fourfold-minus-one-over-48-en.pdf) · [LaTeX](main.tex) · [Macros](macros.tex) · [Sections](sections/) · [Bibliography](refs.bib) · [Exact SymPy verifier](verify_minus_one_over_48.py)

## Question

Consider the smooth affine double-cover fourfold $V$ over $\mathbb{Q}$ realizing the rank-five maximally unipotent $\Phi_2\Phi_3\Phi_4$ hypergeometric Calabi–Yau variation at the sporadic rational parameter $u = -1/48$ (equivalently $4u/27 = -1/324$):
$$
  V = \left\{ (x_1, x_2, x_3, d, z, w) \in (\mathbb{C} \setminus \{0,1\})^5 \times \mathbb{C} : x_1 x_2 x_3 d^2 z(1-z)^2 = -\frac{1}{324},\; w^2 = (1-d)(1-x_1)(1-x_2)(1-x_3) \right\}.
$$
In recent numerical period scans motivated by the Asai–Tate splitting conjectures of Dembélé–Panchishkin–Voight–Zudilin (*Exp. Math.* 2022), this fiber appeared as row 6 of [rStation 312, Table 3](https://rstation.ai/problems/hodge_conjecture/papers/312) with candidate vanishing-sphere vector $(215,-482,552,-302,65)^{\mathsf t}$ and period-square denominator $\sqrt{\mathrm{denom}} = 7$, and remained listed as open in [rStation 314, Table 5.1](https://rstation.ai/problems/hodge_conjecture/papers/314), leaving open both the rational Hodge conjecture on its compactifications and whether an odd prime in $\sqrt{\mathrm{denom}}$ forces positive surface genus.

## Main results

We resolve the rational Hodge conjecture unconditionally and completely in every codimension on every smooth complex projective compactification of $V$, exhibiting an explicit **$\mathbb{Q}$-rational** generating surface with purely algebraic intersection certification:

* **[Theorem 1.1](sections/01-intro.tex) (Unconditional Rational Hodge Conjecture at $u = -1/48$):**
  1. $W_4 H^4(V,\mathbb{Q}) = W_4 H^4(V,\mathbb{Q})^-$ is a $5$-dimensional pure polarizable $\mathbb{Q}$-Hodge structure of weight $4$ with Hodge numbers $(1,1,1,1,1)$, and its rational $(2,2)$ subspace $W_4 H^4(V,\mathbb{Q})_{\mathrm{Hdg}}$ is $1$-dimensional.
  2. An explicit birational parametrization $(t,s) \dashrightarrow \mathcal{U} \xrightarrow{\sim} V \setminus \{d(1-z)=1\}$ over $\mathbb{Q}$ (degree $3$ in $s = 1/c$) defines a geometrically irreducible closed $\mathbb{Q}$-rational surface $\overline{Z} \subset V$ (birational over $\mathbb{Q}$ to $\mathbb{P}^2_{\mathbb{Q}}$) distinct from its deck conjugate $\overline{Z}' = \tau(\overline{Z})$. An explicit compact oriented $4$-torus $\mathcal{T} \subset V^\circ \subset V$ with radii $|a| = 2048/(2025\sqrt{17})$, $|b| = |c| = 1/2$, $|f| = 25\sqrt{17}/128$ is disjoint from the singular loci of $\overline{Z}$ and $\overline{Z}'$ and meets each surface transversely in exactly two complex-conjugate points with exact signed intersection numbers
     $$(\overline{Z} \cdot \mathcal{T})_V = -2, \qquad (\overline{Z}' \cdot \mathcal{T})_V = +2, \qquad ((\overline{Z} - \overline{Z}') \cdot \mathcal{T})_V = -4.$$
  3. The anti-invariant cycle class $[\overline{Z}] - [\overline{Z}'] = 2[\overline{Z}]$ generates $W_4 H^4(V,\mathbb{Q})_{\mathrm{Hdg}}$, and **every** smooth complex projective compactification $M$ of $V$ satisfies the rational Hodge conjecture in every codimension $0 \le p \le 4$.
* **[Theorem 1.2](sections/01-intro.tex) (General Five-Factor Product Double Covers):** Develops a self-contained characteristic-zero cohomological engine for general product double covers $V_u \to B_u$ ($r \in \{4,5\}$, primitive $(a_1,\dots,a_r)$, coprime $(p,q)$), proving concentration of $H^j(V_u,\mathbb{Q})^-$ in degree $4$ of dimension $d + 5 - r$, $W_4 H^4(V_u,\mathbb{Q}) = W_4 H^4(V_u,\mathbb{Q})^- \simeq \mathcal{W}$, the general vanishing-sphere rank criterion $\dim_{\mathbb{Q}}(\mathrm{Hdg}^4(M,\mathbb{Q})/A_2(M)) = b - s$ on every smooth projective compactification $M$, and $h^{2,2}(\mathcal{W}) = 1$ whenever at least three $a_i = 1$ (as well as $h^{2,2}(\mathcal{W}) = N$ for $r=5$, $a=(1,1,N,N,N)$).
* **Period-denominator significance ([Remark 6.1](sections/06-concluding.tex)):** Settles the first prime-denominator fiber ($\sqrt{\mathrm{denom}} = 7$) and gives the first $\mathbb{Q}$-rational surface among all fibers in the DPVZ/rStation census whose $\sqrt{\mathrm{denom}}$ carries an odd prime factor, showing that odd prime period-square denominators do not force positive geometric genus.

## Upstream references & complete unconditionality

* **Zero dependence on recent preprints or numerical approximations:** The proofs of Theorems 1.1 and 1.2 rely solely on classical published algebraic geometry, topology, and Hodge theory (Lefschetz and Hodge–Riemann theorems, Hironaka–Włodarczyk resolution, Deligne's mixed Hodge theory and Peters–Steenbrink duality, Andreotti–Frankel affine vanishing, Saito's mixed Hodge modules, Fedorov's hypergeometric rigidity and Hodge-number formula, and standard sheaf-cohomology base change) together with exact rational algebra.
* **No floating-point or interval arithmetic:** Every algebraic identity, radius bound, all $49$ exact rational coefficients of Appendix A, exact Sturm real-root counts, and the symbolic $4 \times 4$ real Jacobian determinant are independently verified with zero floating-point calls by [`verify_minus_one_over_48.py`](verify_minus_one_over_48.py).
* **Contextual references only:** [rStation 312](https://rstation.ai/problems/hodge_conjecture/papers/312), [rStation 314](https://rstation.ai/problems/hodge_conjecture/papers/314), [rStation 315](https://rstation.ai/problems/hodge_conjecture/papers/315), Dembélé–Panchishkin–Voight–Zudilin (2022), and Kerr (2026) are cited solely for background and motivation; no theorem or numerical computation from them is invoked in the proof.

## Guide to the paper

* **[Section 1](sections/01-intro.tex):** Background, Main Results (Theorems 1.1–1.2), Technical Overview with proof-architecture diagram (Figure 1), related work and sporadic-fiber census comparison (Table 1), and organization.
* **[Section 2](sections/02-prelim.tex):** Classical Hodge-theoretic external theorems and self-contained proofs of the two general fourfold reductions (Propositions 2.1–2.2).
* **[Section 3](sections/03-trace-kernel.tex):** Simultaneous trace kernels of five-factor binomial families: sheaf decomposition, logarithmic vector-field trivialization, inner-collar Milnor excision and Picard–Lefschetz reflection, twisted Leray concentration, radial-stratification endpoint monodromies (Theorem 3.1), irreducibility, exact $\gcd(A,B)$ cancellation via the matrix determinant lemma, step-function Hodge numbers via Fedorov's theorem (Theorem 3.2), and countability of special fibers (Corollary 3.6).
* **[Section 4](sections/04-double-covers.tex):** Proof of Theorem 1.2 via $(\mathbb{Z}/2)^r$-comparison, vanishing-sphere pairing, compactification quotient isomorphism, and specialization to $\Phi_2\Phi_3\Phi_4$ with the staircase plot (Figure 2).
* **[Section 5](sections/05-surface.tex):** Top-down proof of Theorem 1.1 assuming Propositions 5.1–5.3; proofs of the open chart isomorphism and birational inverse (Proposition 5.1), compact $4$-torus bounds and unique $v = \pm\mathrm{i}/4$ (Proposition 5.2), and sextic real-root isolation via the 5-row sign table (Table 2), conjugation orientation symmetry, and exact $4 \times 4$ block-triangular real Jacobian (Proposition 5.3).
* **[Section 6](sections/06-concluding.tex):** Computational verification summary, period-denominator census remark, three open problems, and preparation note.
* **[Appendix A](sections/appendix.tex):** All $49$ exact rational coefficients of the seven transformed sextic polynomials backing Table 2.

## Verification & AI assistance

AI-assisted mathematical reasoning systems (including OpenAI Codex and independent LLM-assisted review passes) assisted with proof development, line-by-line verification, primary-source literature checks, symbolic verification, manuscript drafting, and separate section-by-section and full-manuscript technical reviews under human mathematical supervision. All proofs are self-contained mathematical arguments backed by exact rational verification; this preprint has not undergone external journal peer review or formalization in a proof assistant.

## Rebuild & Exact Verification

To run the standalone purely exact rational/symbolic verification script (requires Python 3 and SymPy):

```sh
python3 verify_minus_one_over_48.py
```

To rebuild the PDF from source with TeX Live (`pdflatex`, `bibtex`):

```sh
pdflatex -interaction=nonstopmode -halt-on-error main.tex
bibtex main
pdflatex -interaction=nonstopmode -halt-on-error main.tex
pdflatex -interaction=nonstopmode -halt-on-error main.tex
```

This compiles cleanly with 0 errors, 0 warnings, 0 undefined references/citations, and 0 overfull boxes, producing `main.pdf` (39 pages, distributed here as `2026-12-hypergeometric-fourfold-minus-one-over-48-en.pdf`).
