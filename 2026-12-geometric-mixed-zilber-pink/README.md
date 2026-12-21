# The Strong Zilber–Pink Conjecture for Geometric Variations of Mixed Hodge Structure

**Kun He** · Renmin University of China · [hekun2023@ruc.edu.cn](mailto:hekun2023@ruc.edu.cn)

**Wenjie Jian** · Beijing Institute of Technology · [1120233310@bit.edu.cn](mailto:1120233310@bit.edu.cn)

[English preprint · 48 pages](2026-12-geometric-mixed-zilber-pink-en.pdf) · [LaTeX](main.tex) · [Sections](sections/) · [Bibliography](refs.bib)

## Abstract

We prove the strong Zilber–Pink conjecture for admissible graded-polarizable integral variations of mixed Hodge structure of geometric origin on smooth irreducible complex quasi-projective varieties. In particular, the atypical Hodge locus is a finite union of maximal atypical special subvarieties, encompassing non-split mixed extensions, atypical subvarieties of zero period dimension, singular period images, and period maps with jumping fiber dimensions, and yielding uniform degree bounds for defect-optimal subvarieties over arbitrary complex fields of definition. For fixed arithmetic mixed period families over $\overline{\mathbb{Q}}$, we further establish that every complex $e$-optimal (and hence $\delta$-optimal) subvariety descends to $\overline{\mathbb{Q}}$ with Chow complexity, integral Hodge-tensor coordinates, and total degree bounded polynomially in the arithmetic budget of the input.

## Main results

- **[Theorem 1.1](sections/01-intro.tex) (Strong Zilber–Pink for geometric $\mathbb{Z}\mathrm{VMHS}$):** Let $S$ be a smooth irreducible complex quasi-projective variety and $\mathbb{V}$ an admissible graded-polarizable integral variation of mixed Hodge structure of geometric origin (in the sense of [Klingler–Tayou, Definition 1.9(1)](https://arxiv.org/pdf/2504.00865v1#page=4), allowing rational subquotients, tensor constructions, open or singular fibers, and geometric realizations defined only on a dense Zariski open $U \subseteq S$—or more generally satisfying the pointwise affine realization condition $(*)_s$ at every $s \in S(\mathbb{C})$). Then:
  1. For every irreducible locally closed complex subvariety $X \subseteq S$, $\mathcal{O}_\delta(X) \subseteq \mathcal{O}_e(X)$ and $\sum_{Z \in \mathcal{O}_e(X)} \deg(\overline{Z}) \le C_{S,\mathbb{V}}(\deg(\overline{X}))$, independently of the coefficients and field of definition of $X$.
  2. The atypical Hodge locus is a finite union of maximal atypical special subvarieties, resolving the geometric case of [Baldi–Urbanik, Conjecture 4.10](https://arxiv.org/pdf/2406.16628v3#page=22), [Klingler–Tayou, Conjecture 1.2](https://arxiv.org/pdf/2504.00865v1#page=2), and [Khelifa, Conjectures 1.2(a) and 4.17(a)](https://arxiv.org/pdf/2603.20272v2#page=35), including zero period dimension and singular period images under both the closed-image and actual-image conventions.
  3. The strict special subvarieties satisfying the reverse inequality $\delta(Z) > \delta(S)$ (for period maps with jumping fiber dimensions) likewise form a finite union, covering the strict-equality convention $\delta(Z) \ne \delta(S)$ of [Klingler–Tayou, p. 2](https://arxiv.org/pdf/2504.00865v1#page=2).
- **[Theorem 1.2](sections/01-intro.tex) (Polynomial arithmetic complexity and total degree):** For a fixed $\overline{\mathbb{Q}}$-defined smooth affine mixed period family $(B, \mathbb{H})$ and any locally closed input $X \subseteq B_{\mathbb{C}}$ of arithmetic budget $T \ge 2$, every complex $e$-optimal subvariety $Z \in \mathcal{O}_e(X)$ descends to $\overline{\mathbb{Q}}$ and satisfies $\mathcal{B}(Z) \le T^C$, $\sum_{Z \in \mathcal{O}_e(X)} \deg(\overline{Z}) \le T^C$, and uniform $T^C$ integral coordinate bounds for generic Hodge-tensor bases across fixed sector markings.
- **[Theorem 1.3](sections/01-intro.tex) (Linear coordinates and total degree of marked mixed Hodge graphs):** Independently of arithmetic comparison inputs, on any fixed finite cover of $B(\mathbb{C})$ by flatly marked open semialgebraic charts, integral mixed Hodge classes $v \in W_0\mathbb{V}_{\mathbb{Z},b} \cap F^0\mathbb{V}_{\mathbb{C},b}$ satisfy the linear bound $\|v\|_\infty \le C q(v)$, and the marked de Rham graph $Z_H \subseteq \mathcal{V}$ is a closed algebraic subvariety finite over $B$ of total projective degree $O((1+H)^r)$.

## Scope boundaries and comparison with the pure case

- **Beyond pure variations:** [Goel, Theorem 1.1](https://hexagonmath.org/pdf/2612.05291v1#page=2) (`2612.05291`, December 20–21, 2026; GitHub tag `v3`) treats pure geometric variations arising from smooth projective morphisms over all of $S$. Our results strictly extend beyond pure variations to non-split mixed extensions (e.g., $0 \to H^1(E,\mathbb{Q}) \to H^1(E\setminus\{0,t\},\mathbb{Q}) \to \mathbb{Q}(-1) \to 0$ on $E \setminus \{0\}$; see [Example 1.4](sections/01-intro.tex)), open/singular fibers, and degenerations outside a dense open subset $U \subseteq S$ via Saito's unipotent nearby cycles ([Proposition 4.1](sections/04-stratification.tex)) and finite algebraic stratification ([Theorem 4.2](sections/04-stratification.tex)).
- **Explicit boundaries:**
  - We do **not** prove or claim mixed-case algebraicity of the entire strict Hodge locus in level $\ge 3$ (proved in the pure case in [Goel, Corollary 4.6](https://hexagonmath.org/pdf/2612.05291v1#page=11)).
  - Arbitrary abstract (non-geometric) admissible graded-polarizable $\mathbb{Z}\mathrm{VMHS}$ lie outside the scope of our proof.
  - We make no claim here regarding Zariski or analytic density of the typical Hodge locus.
  - While Theorem 1.2 is polynomial in the arithmetic budget $T$ over $\overline{\mathbb{Q}}$, the complex degree bound $C_{S,\mathbb{V}}(\deg(\overline{X}))$ in Theorem 1.1 is not shown to be polynomial in $\deg(\overline{X})$ and is non-algorithmic.

## Upstream inputs and verification

- **Arithmetic inputs:** Theorem 1.2 directly invokes [OpenAI's finite-precision comparison theorem, Theorem 7.6](https://github.com/openai/math/blob/0a7d702ba75db81ba09de7600adeefcd637588c1/preprints/Effective-Zilber-Pink-for-mixed-Shimura-varieties-December-11-2026/paper.pdf) (December 11, 2026) and [Goel's absolute Hodge theorem for mixed Nori motives, Theorem B](https://hexagonmath.org/pdf/2612.04102v1#page=2) (`hexagon:2612.04102v1`, December 18, 2026). The incidence, defect-comparison, and relative-maximality frameworks also adapt [OpenAI, Lemma 3.2](https://github.com/openai/math/blob/0a7d702ba75db81ba09de7600adeefcd637588c1/preprints/Effective-Zilber-Pink-for-mixed-Shimura-varieties-December-11-2026/paper.pdf) and [Goel, Lemmas 3.1, 4.1, 4.2, and Proposition 4.3](https://hexagonmath.org/pdf/2612.05291v1). [Long–Le Blanc, Lemma 4.1](https://hexagonmath.org/pdf/2612.01663v1#page=7) is used solely for its self-contained cohomological generation of mixed Nori motives by smooth affine varieties. Theorem 1.3 and Section 4 (Propositions 4.1 and Theorem 4.2) are independent of the arithmetic comparison inputs.
- **Verification & AI assistance:** AI-assisted mathematical reasoning systems (including OpenAI Codex and independent fresh-context LLM verification and referee passes) contributed to proof development, primary-source verification, manuscript drafting, and separate section-by-section and full-manuscript technical reviews (followed by targeted re-audits of all revisions) under human mathematical supervision. Cited external preprints were verified against their primary texts for exact statements and hypotheses without independently re-proving their arithmetic theorems. This manuscript has not undergone external journal peer review or formal verification.

## Rebuild

From this directory, with TeX Live (`pdflatex`, `bibtex`, `latexmk`), run:

```sh
latexmk -pdf -halt-on-error main.tex
```

This builds `main.pdf` (posted here as `2026-12-geometric-mixed-zilber-pink-en.pdf`). The architecture diagram is drawn in TikZ and all bibliography entries are local in `refs.bib`.
