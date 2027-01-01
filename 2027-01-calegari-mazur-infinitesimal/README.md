# Infinitesimally Classical Nearly Ordinary Deformations: Non-Geometric Counterexamples and Geometric Rigidity for Calegari–Mazur Conjecture 1.3

**Kun He** · Renmin University of China · hekun2023@ruc.edu.cn

**Wenjie Jian** · Beijing Institute of Technology · 1120233310@bit.edu.cn

[Read the paper](calegari-mazur-infinitesimal-en.pdf) · [Source ZIP](calegari-mazur-infinitesimal-en-source.zip) · [LaTeX source](main.tex) · [References](refs.bib) · [Curve verification](verify_curve.py)

## Result and scope

This preprint resolves [Calegari and Mazur's Conjecture 1.3](https://doi.org/10.1017/S1474748008000327) (*Nearly ordinary Galois deformations over arbitrary number fields*, J. Inst. Math. Jussieu 8 (2009), no. 1, 99–177, pp. 102–103) by separating the literal (non-de-Rham) statement from the geometric (de Rham above $p$) setting:

1. **Non-geometric counterexamples to the literal Conjecture 1.3 ([Theorem 1.2](sec01_intro.tex#L48-L62)).** Over $K = \mathbb{Q}(i)$ at $p = 5$, starting from the explicit semistable elliptic curve
   $$E : y^2 + xy = x^3 + 1 + 5i$$
   with bad primes $w_2 = (1+i)$, $w_{13} = (3+2i)$, $w_{4853089} = (433+2160i)$ and ordinary good reduction at $v_1, v_2 \mid 5$, we construct a one-dimensional $\mathbb{Q}_5$-analytic deformation curve through $\rho_0 = (V_5 E)^\vee$ inside the fixed-determinant nearly ordinary deformation space unramified outside $S$. Via an integral ordinary projection over the two-variable Iwasawa weight ring $\Lambda = \mathbb{Z}_5[[T_1, T_2]]$ and comparison with high-order $5$-power torsion points, we prove that the analytic weight slope $s(T_1)$ is non-constant; by the $5$-adic inverse function theorem, every $5$-adic neighborhood of $\rho_0$ contains infinitely many continuous representations $\rho : G_{K,S} \to \mathrm{GL}_2(\mathbb{Q}_5)$ with determinant $\chi_{\mathrm{cyc}}^{-1}$, residually distinguished ordinary flags at $v_1, v_2$, residual image containing $\mathrm{SL}_2(\mathbb{F}_5)$ (hence non-solvable and non-descendable to $\mathbb{Q}$), and minimally ramified ($\Sigma = \varnothing$) first-order deformations of nonzero rational weight slope $r \in \mathbb{Q} \setminus \{0, \pm 1\}$. Every such $\rho$ fails to be de Rham at at least one of $v_1, v_2$, and $\rho_0$ itself is isolated among $\mathbb{Q}_5$-valued geometric points on the analytic curve.
   - *Explicit starting point vs. existential selection ([Remark 1.3](sec01_intro.tex#L64-L67)):* The starting elliptic curve $E$, its representation $\rho_0$, and all residual and arithmetic invariants are completely explicit and elementary (verified by `verify_curve.py`), whereas the non-geometric counterexamples $\rho$ themselves are produced existentially on the analytic curve via the $5$-adic inverse function theorem.
2. **Regular geometric rigidity and exact algebraic weight locus ([Theorem 1.4](sec01_intro.tex#L74-L94)).** For every prime $p$, every finite Galois extension $K/\mathbb{Q}$ in which $p$ splits completely (with maximal totally real subfield $K^+$), and every continuous, absolutely irreducible, geometric, nearly ordinary representation $\rho : G_K \to \mathrm{GL}_2(L)$ that is regular at every $v \mid p$, the full Calegari–Mazur dichotomy holds even for $\overline{\mathbb{Q}}$-proportional and zero infinitesimal weights. In the non-dihedral case, $\omega : H^1_\Sigma(K, \operatorname{Ad}^0 \rho) \to L^{\{v \mid p\}}$ is injective; if the projective stabilizer subfield $K_* \subseteq K$ is not totally real then no nonzero $\overline{\mathbb{Q}}$-proportional weight occurs, while if $K_*$ is totally real then a character twist descends to an odd representation over $K_*$ and the $\overline{\mathbb{Q}}$-proportional image of $\omega$ equals precisely the $K^+$-constant tuples $y_v = y_{v'}$ ($v|_{K^+} = v'|_{K^+}$) in $L^{\{v \mid p\}} \cap (L \cdot \overline{\mathbb{Q}}^{\{v \mid p\}})$. In the dihedral case, the quadratic character $\varepsilon = \det X$ extends automatically (without any deformation hypothesis) to a totally odd quadratic character of $G_{K^+}$, cutting out a CM quadratic extension $H/K^+$ with $HK = M$ in which every prime above $p$ splits.
3. **Imaginary quadratic dichotomy ([Corollary 1.5](sec01_intro.tex#L98-L102)).** For a regular, non-dihedral geometric representation over an imaginary quadratic field $K$ in which $p$ splits, a nonzero $\overline{\mathbb{Q}}$-proportional weight occurs in $H^1_\Sigma(K, \operatorname{Ad}^0 \rho)$ if and only if a character twist descends to a continuous odd representation over $\mathbb{Q}$, in which case the unique $\overline{\mathbb{Q}}$-proportional weight line is the diagonal line $y_{v_1} = y_{v_2}$ (the even / anti-diagonal case is ruled out).
4. **Partially regular and distinguished geometric representations ([Theorem 1.6](sec01_intro.tex#L107-L117)).** Dropping regularity at all places above $p$ while keeping distinguishedness, the non-dihedral rigidity theorem extends to all geometric representations with $\operatorname{Ad}^0 \rho$ absolutely irreducible—covering both partially regular infinite-image representations and all distinguished representations with finite projective images $A_4, S_4, A_5$ without assuming the Strong Leopoldt Conjecture—and rules out even real places as soon as $\rho$ is regular at a single place $v_0 \mid p$. In the dihedral case, regularity at a single place $v_0 \mid p$ already forces the totally odd CM descent of $\varepsilon$ to $K^+$ with no deformation assumption.

### Scope boundaries

- We do not construct an individual non-geometric counterexample via finitely many explicit matrices (Open Problem 8.1).
- Two geometric boundary cases remain outside the scope of Theorems 1.4 and 1.6 (Open Problem 8.2): finite-projective-image dihedral representations for which *every* place $v \mid p$ has equal Hodge–Tate weights (treated conditionally on the Strong Leopoldt Conjecture in Calegari–Mazur, Theorem 1.2), and non-regular geometric representations that are not distinguished at some place above $p$.

## Main dependencies

All main theorems rely on external theorems from OpenAI's *The Arithmetic Tensor Curve* preprint series (December 30, 2026 release, pinned to GitHub [`openai/math` commit `a2bbc6fd79ca`](https://github.com/openai/math/tree/a2bbc6fd79ca59f967fa6599169d1e688ca75185)):

- [Part VI](https://github.com/openai/math/blob/a2bbc6fd79ca59f967fa6599169d1e688ca75185/preprints/The-arithmetic-tensor-curve-December-30-2026/VI/paper.pdf) (Theorems 1.1(ii)–(iii) and 112.1 — used in Theorems 1.4, 1.6, and Corollary 1.5);
- [Part XIII](https://github.com/openai/math/blob/a2bbc6fd79ca59f967fa6599169d1e688ca75185/preprints/The-arithmetic-tensor-curve-December-30-2026/XIII/paper.pdf) (Theorem 1.2, Proposition 4.1, and Section 6 — used across all theorems);
- [Part XVII](https://github.com/openai/math/blob/a2bbc6fd79ca59f967fa6599169d1e688ca75185/preprints/The-arithmetic-tensor-curve-December-30-2026/XVII/paper.pdf) (Proposition 2.3 — used for geometric isolation in Theorem 1.2(iv));
- [Part XXVII](https://github.com/openai/math/blob/a2bbc6fd79ca59f967fa6599169d1e688ca75185/preprints/The-arithmetic-tensor-curve-December-30-2026/XXVII/paper.pdf) (Theorem 15.2 and Proposition 14.1 — used in the integral ordinary Hecke engine for Theorem 1.2);
- [Part XXIX](https://github.com/openai/math/blob/a2bbc6fd79ca59f967fa6599169d1e688ca75185/preprints/The-arithmetic-tensor-curve-December-30-2026/XXIX/paper.pdf) (Proposition 50.3, Lemma 50.4, Proposition 50.5, Lemma 51.1, and Section 50 — used across all theorems).

We cite these public preprints according to their stated hypotheses and do not independently reprove their foundations. Classical foundations follow [Calegari–Mazur (JIMJ 2009)](https://doi.org/10.1017/S1474748008000327), [Bloch–Kato (1990)](https://doi.org/10.1007/978-0-8176-4574-8_9), [Brinon–Conrad (2009)](https://math.bu.edu/people/jsweinst/AWS/Files/BrinonConradPAdicHodgeTheory.pdf), [Hansen (Crelle 2017)](https://doi.org/10.1515/crelle-2014-0130), [Katz (LNM 868, 1981)](https://doi.org/10.1007/BFb0090648), [Loeffler (MRL 2011)](https://doi.org/10.4310/MRL.2011.v18.n5.a15), [Barrera Salazar–Williams (Selecta 2021)](https://doi.org/10.1007/s00029-021-00693-8), [Childers (Res. Number Theory 7 (2021), no. 3, Article 54)](https://doi.org/10.1007/s40993-021-00278-6), and [Serban (JNT 2022)](https://doi.org/10.1016/j.jnt.2021.06.016).

## Building and checking

Use a standard TeX Live installation with `pdfLaTeX`, `BibTeX`, and `latexmk`. Run the following in the directory containing `main.tex` (no external files required):

```sh
latexmk -pdf -interaction=nonstopmode -halt-on-error main.tex
```

The output is `main.pdf` (43 pages, zero warnings, zero overfull boxes). The distributed PDF is named `calegari-mazur-infinitesimal-en.pdf`.

The standalone verification script `verify_curve.py` uses only the Python 3 standard library:

```sh
python3 verify_curve.py
```

It independently verifies all explicit arithmetic claims for $E : y^2 + xy = x^3 + 1 + 5i$ over $\mathbb{Q}(i)$:
1. exact Weierstrass invariants $c_4 = 1$, $c_6 = -865 - 4320i$, $\Delta = 10367 - 4325i$, and norm factorization $N(\Delta) = 2 \cdot 13 \cdot 4853089$ (squarefree, hence semistable everywhere with $\operatorname{ord}_w(\Delta) = 1$ at $w_2, w_{13}, w_{4853089}$);
2. split multiplicative reduction at $w_{13} = (3 + 2i)$ ($i \equiv 5 \pmod{w_{13}}$);
3. point counts and Frobenius invariants at both split primes above $5$ ($a_v = -4 \equiv 1 \pmod 5$) and above $17$ ($a_{w_{17}} = -6$, $\operatorname{disc} \equiv 3$, $\operatorname{tr}^2/\det \equiv 3 \pmod 5$; $a_{w'_{17}} = 5$, $\operatorname{disc} \equiv 2$, $\operatorname{tr}^2/\det \equiv 0 \pmod 5$);
4. short Weierstrass form and mod-$5$ congruence with $E_* : Y^2 = X^3 - X/48$ ($j(E_*) = 1728 \neq j(E)$) for Remark 6.4;
5. exhaustive verification that all $480$ non-commuting pairs of order-$5$ elements in $\mathrm{SL}_2(\mathbb{F}_5)$ generate $\mathrm{SL}_2(\mathbb{F}_5)$.

## AI usage disclosure

OpenAI Codex contributed to the initial research proof drafts, technical gap-patching, and literature exploration; Antigravity / Gemini contributed to independent mathematical verification, bibliographic cross-checking, computational verification (`verify_curve.py`), manuscript organization, and English LaTeX drafting and revision. All external theorems cited from prior literature and from the December 30, 2026 OpenAI preprints were checked against their primary sources for exact statements, conventions, and hypotheses without reproving the upstream foundations. This preprint has not undergone external human peer review or machine-checked formal verification.
