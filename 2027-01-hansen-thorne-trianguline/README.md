# Hansen–Thorne Conjecture 4.11, Trianguline Deformations, and Smoothness of $\mathrm{GL}_n$-Eigenvarieties at Small-Slope Points

**Kun He** · Renmin University of China · hekun2023@ruc.edu.cn

**Wenjie Jian** · Beijing Institute of Technology · 1120233310@bit.edu.cn

[Read the paper](hansen-thorne-trianguline-en.pdf) · [Source ZIP](hansen-thorne-trianguline-en-source.zip) · [LaTeX source](main.tex) · [References](refs.bib) · [Numerical checks](verify_examples.py)

## Result and scope

This preprint resolves the two local-geometry and $R = T$ problems posed by David Hansen and Jack A. Thorne in [*On the $\mathrm{GL}_n$-eigenvariety and a conjecture of Venkatesh*](https://doi.org/10.1007/s00029-017-0303-0) (*Selecta Math. (N.S.)* **23** (2017), 1205–1234): Conjecture 4.11 and the smoothness question at small-slope classical points (Remark 5 following Theorem 1.2), across all ranks $n \ge 2$ and all primes $p \nmid N$ (including $p = 2$).

1. **Full non-reduced $R = T$ isomorphism and smoothness (Theorem 1.1).** Let $\pi$ be a regular algebraic cuspidal automorphic representation of $\mathrm{GL}_n(\mathbb{A}_{\mathbb{Q}})$ of cohomological weight $\lambda = (k_1 \ge \cdots \ge k_n)$ and conductor $N$ prime to $p$, satisfying the archimedean parity condition (4.3) of Hansen–Thorne when $n$ is odd, with $\pi_p$ unramified and regular semisimple Satake parameter. For any ordering $t$ satisfying the numerical small-slope condition $v_p(U_{p,i}(x)) < 1 + k_{n-i} - k_{n+1-i}$ ($1 \le i < n$) and corresponding refinement $\alpha$, we prove that all three parts of Conjecture 4.11 hold and that the eigenvariety $\mathcal{X}$ is smooth at $x$, retaining the full non-reduced structure of $T_x$:
   $$R_{\rho,\alpha} \xrightarrow{\;\sim\;} B_2 \xrightarrow{\;\sim\;} e_\xi \mathscr{D}_L \xrightarrow{\;\sim\;} T_x \simeq L[[z_1,\dots,z_d]], \qquad d = 1 + \lfloor n/2 \rfloor,$$
   with $\Lambda \twoheadrightarrow T_x$ surjective and matching all unramified spherical operators $q^{\binom{i}{2}} T_{q,i}$ and all $U_{p,i}$ ($1 \le i \le n$).
2. **Smoothness of the trianguline deformation ring (Theorem 1.3).** Independently of the Hecke comparison and without small slope or parity condition (4.3), we construct a transverse-flag projection $\mathcal{P}_\alpha : t_X \to L^n$ that restricts to an isomorphism on $\mathrm{gr}^{-1}_{\mathrm{Fil}} X$, establish an exact two-way local orthogonality criterion via Robba fiber products, prove the simple-factor bound $r_{\Sigma_0} \le n_0(\Sigma_0)$, and use synchronized pure-period translations to show that $\mathcal{R}_\alpha = \mathcal{P}_\alpha \circ \log_{\mathrm{BK}} \circ \operatorname{loc}_p : H^1_f(\mathbb{Q}, X) \to L^n$ is injective. This directly gives $R_{\rho,\alpha} \simeq L[[z_1,\dots,z_d]]$ and $\Lambda \twoheadrightarrow R_{\rho,\alpha}$ for arbitrary adjoint multiplicities.
3. **Integral-weight Artin flag lifting and non-reduced finite-slope transfer (Sections 5 and 6).** Because integral-weight automorphic points fail the separation hypothesis of the trianguline local packet theory, we prove that small slope forces simplicity of every exterior-power Frobenius eigenvalue $A_i = \prod_{j \le i} \alpha_j$ and lift saturated trianguline flags over every Artin point of $\widehat{\mathcal{O}}_{X_\triangle, z_p}$ via degree-zero Herr kernels over the reduced base. We then compare Hansen–Thorne's distribution cohomology complex and the ordered function-chain complex directly over weight affinoids without passing to reduced quotients, lifting the primary idempotent $e_\xi$ through the derived Hecke algebra $\mathscr{D}$.
4. **$p$-adic exterior algebra action at a fixed refinement and numerical examples (Corollary 1.2 and Section 7).** Combining Theorem 1.1 with Hansen–Thorne Theorem 4.13 yields the rank-one free graded action of $\bigwedge^\bullet_L H^1_f(\mathbb{Q}, \operatorname{ad}\rho(1))$ on $H^*(K_1(N;p), L_{\lambda,L} \otimes_L L(\lambda^{-1}))[M]$ at the fixed prime $p$ and refinement $\alpha$. Section 7 applies this to the non-essentially-self-dual $\mathrm{GL}_3$ examples of conductors $89$ and $53$, noting and correcting a missing factor of $2$ in the linear term of the printed Satake polynomial at level $53$, $p = 3$ (which does not affect the Newton slopes or refinement counts).

Scope boundaries: our results stay strictly within the setup of [Hansen–Thorne (2017), §4.3](https://doi.org/10.1007/s00029-017-0303-0). We do not prove smoothness at critical refinements or non-regular semisimple Satake parameters (such as conductor $89$ at $p = 7$), and we do not prove Venkatesh's rational motivic conjecture comparing the actions across different primes $p$ or refinements $\alpha$.

## Main dependencies

This paper uses results from OpenAI's December 30, 2026 arithmetic tensor curve preprints, pinned to the [OpenAI repository revision of December 31, 2026](https://github.com/openai/math/tree/a2bbc6fd79ca59f967fa6599169d1e688ca75185):

- [Part I: The arithmetic tensor curve and the zeros of Euler products](https://github.com/openai/math/blob/a2bbc6fd79ca59f967fa6599169d1e688ca75185/preprints/The-arithmetic-tensor-curve-December-30-2026/I/paper.pdf), Theorem 2.2 (existence of admissible Euclidean tensor prices).
- [Part VIII: Langlands reciprocity and functoriality for general linear groups over number fields](https://github.com/openai/math/blob/a2bbc6fd79ca59f967fa6599169d1e688ca75185/preprints/The-arithmetic-tensor-curve-December-30-2026/VIII/paper.pdf), Theorem 18.1 (algebraic cuspidal reciprocity with full finite-place local compatibility and real trace comparison, giving Conjecture 4.11(1)–(2)).
- [Part XIII: Mixed reciprocity and the Bloch–Kato conjecture](https://github.com/openai/math/blob/a2bbc6fd79ca59f967fa6599169d1e688ca75185/preprints/The-arithmetic-tensor-curve-December-30-2026/XIII/paper.pdf), Proposition 2.1, Lemma 2.3, Proposition 2.4, and Theorem 2.5 (purity, Selmer duality, and $H^1_g(\mathbb{Q}, \operatorname{ad}\rho) = 0$).
- [Part XXVII: Local packets and the dimensions of ordered eigenvarieties](https://github.com/openai/math/blob/a2bbc6fd79ca59f967fa6599169d1e688ca75185/preprints/The-arithmetic-tensor-curve-December-30-2026/XXVII/paper.pdf), Theorem 2.1, Lemma 4.1, Proposition 4.2, §§9.1 & 11.2, Theorem 10.2, Lemmas 10.3–10.6, Proposition 12.1 (scheme-theoretic annihilator of $J_p$), Lemma 13.1, Theorem 13.4, Corollary 13.5, Propositions 14.1 and 15.1, and Theorem 15.2 (global Koszul model and finite-slope packets).
- [Part XXIX: Periods, special values, and the choice of arithmetic tensor curve](https://github.com/openai/math/blob/a2bbc6fd79ca59f967fa6599169d1e688ca75185/preprints/The-arithmetic-tensor-curve-December-30-2026/XXIX/paper.pdf), Theorem 9.2, Theorem 42.3, Lemma 42.4, Theorem 43.1, Lemmas 50.2 and 50.4, Definition 52.3, and Lemma 52.4 (simultaneous realization tower, pure invariant period field, and unipotent-radical invariance of $P_0$-relations).

Classical local and eigenvariety foundations follow [Hansen–Thorne (2017)](https://doi.org/10.1007/s00029-017-0303-0), [Hansen (2017)](https://doi.org/10.1515/crelle-2014-0130), [Berger (2008)](https://arxiv.org/abs/math/0406601), [Bellaïche–Chenevier (2009)](https://www.numdam.org/item/AST_2009__324__R1_0.pdf), [Chenevier (2011)](https://doi.org/10.24033/asens.2158), [Kedlaya–Pottharst–Xiao (2014)](https://doi.org/10.1090/S0894-0347-2014-00794-3), and [Bloch–Kato (1990)](https://virtualmath1.stanford.edu/~conrad/BSDseminar/refs/BKTamagawa.pdf).

## Building and checking

Use a standard TeX Live installation with `pdfLaTeX`, `BibTeX`, and `latexmk`. Run the following in the directory containing `main.tex` (no external files required):

```sh
latexmk -pdf -interaction=nonstopmode -halt-on-error main.tex
```

The output is `main.pdf` (41 pages, zero warnings). The distributed PDF is named `hansen-thorne-trianguline-en.pdf`.

The standalone verification script `verify_examples.py` uses only the Python 3 standard library:

```sh
python3 verify_examples.py
```

It independently checks the conductor-$53$ ($p = 3$) Frobenius polynomial discriminant ($-7803 = -3^3 \cdot 17^2$), corrected Satake polynomial purity identity ($e_2 = \overline{e_1} = -2\omega/3$), Newton polygon slopes, and small-slope refinement counts for both $3$-adic embeddings, as well as the conductor-$89$ ($p = 2,3,5,7,11,13,17,19$) norms, discriminants, and ordinary/non-regular classifications.

## AI usage disclosure

Codex assisted with the initial proof derivations, cross-checks, and technical supplementary arguments, and Antigravity (Gemini) assisted with literature novelty checks, independent proof auditing, English manuscript drafting, LaTeX typesetting, and the accompanying verification script `verify_examples.py`. This preprint has not undergone external peer review, formal verification, or independent line-by-line human refereeing.
