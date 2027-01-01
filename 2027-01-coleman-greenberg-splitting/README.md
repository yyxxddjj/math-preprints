# Local Splitting at a Single Prime and the Coleman–Greenberg Conjecture

**Kun He** · Renmin University of China · hekun2023@ruc.edu.cn

**Wenjie Jian** · Beijing Institute of Technology · 1120233310@bit.edu.cn

[Read the paper](coleman-greenberg-splitting-en.pdf) · [Source ZIP](coleman-greenberg-splitting-en-source.zip) · [LaTeX source](main.tex) · [References](refs.bib) · [Finite checks](verify.py)

## Result and scope

This preprint resolves the Coleman–Greenberg conjecture for all classical modular forms of weight $k \ge 2$ at every prime $p$ and every single coefficient prime $\mathfrak{p} \mid p$, proves a sharp single-place analogue for Hilbert modular forms over arbitrary totally real fields, determines the exact classical cusp space kernel of Coleman's $\theta^{k-1}$-map, and establishes the CM support of the cuspidal bi-ordinary complexes of Castella and Wang-Erickson in characteristic zero for all weights $k \ge 2$.

1. **Coleman–Greenberg conjecture and local indecomposability over $\mathbb{Q}$ (Theorem 1.1).** Let $f$ be a normalized primitive cuspidal eigenform of weight $k \ge 2$, arbitrary level $N \ge 1$, and arbitrary finite-order Nebentypus character $\chi$; let $p$ be any prime (allowing $p = 2$ and $p \mid N$) and let $\mathfrak{p} \mid p$ be any single prime of the Hecke field $K_f$. If $f$ does not have complex multiplication, then $\rho_{f,\mathfrak{p}}|_{G_{\mathbb{Q}_p}} \otimes_{K_{f,\mathfrak{p}}} \overline{\mathbb{Q}}_p$ is indecomposable, with no ordinarity, residual irreducibility, or $p$-distinguishedness hypothesis. When $f$ is ordinary at $\mathfrak{p}$, splitting over $K_{f,\mathfrak{p}}$, splitting over $\overline{\mathbb{Q}}_p$, splitting on the inertia group $I_{\mathbb{Q}_p}$, and having complex multiplication are all equivalent.
2. **Single-place indecomposability for Hilbert modular forms and sharp boundary (Theorem 1.2).** Let $F$ be any totally real number field, $\pi$ a non-CM regular algebraic cuspidal automorphic representation of $\mathrm{GL}_2(\mathbb{A}_F)$, $p$ any prime (including $p = 2$), and $v \mid p$ a single place of $F$ (without assuming $p$ splits in $F$). If $\rho_{\pi,\iota}|_{G_{F_v}} \cong \eta_1 \oplus \eta_2$ splits over $\overline{\mathbb{Q}}_p$, then the sums of labeled de Rham filtration jumps at $v$ must coincide:
   $$\sum_{\sigma \colon F_v \hookrightarrow \overline{\mathbb{Q}}_p} h_{\sigma,1} \;=\; \sum_{\sigma \colon F_v \hookrightarrow \overline{\mathbb{Q}}_p} h_{\sigma,2}.$$
   In particular, in any reducible ordinary or nearly ordinary regime with unequal jump sums (including every parallel weight $k \ge 2$ ordinary representation), both $\rho_{\pi,\iota}|_{G_{F_v}}$ and $\rho_{\pi,\iota}|_{I_{F_v}}$ are indecomposable over $\overline{\mathbb{Q}}_p$. Sharpness is demonstrated by the explicit non-CM base-change example $E \colon y^2 + xy = x^3 + 2$ over $F = \mathbb{Q}(\sqrt{3})$ at the inert prime $p = 7$, whose $7$-adic representation splits over $G_{F_v}$ (already over $K = F_v \cong \mathbb{Q}_{49}$) with labeled jumps $(1,0)$ and $(0,1)$.
3. **Coleman's $\theta^{k-1}$-preimages and the classical cusp space kernel (Theorem 1.3).** For every prime $p$ (including $p = 2, 3$) and every weight $k \ge 2$, combining Theorem 1.1 with Breuil–Emerton local-global compatibility resolves Coleman's $\theta^{k-1}$-preimage problem for all ordinary newforms (clarifying the weight-$2$ Steinberg exception $k = 2$, $p \Vert N$, $\chi_p = 1$, where $f \mid W_p$ has slope $0$ and all three conditions fail simultaneously). For every $N \ge 1$ with $p \nmid N$, a prime-to-$p$ logarithmic de Rham trace descent and Petersson adjointness argument computes the full classical cusp space kernel:
   $$S_k^{\mathrm{cl}}\bigl(\Gamma_1(N)\cap\Gamma_0(p)\bigr)_{\overline{\mathbb{Q}}_p} \;\cap\; \theta^{k-1}\!\left(M_{2-k}^\dagger(\Gamma_1(N))_{\overline{\mathbb{Q}}_p}\right) \;=\; \bigoplus_f \operatorname{Span}_{\overline{\mathbb{Q}}_p}\!\left\{ f^{\mathrm{crit}}(q^d) : d \mid (N/M_f) \right\},$$
   where $f$ runs over all normalized $p$-ordinary CM newforms of weight $k$ and level $M_f \mid N$.
4. **CM support of the cuspidal bi-ordinary complex for all $k \ge 2$ (Theorem 1.4).** For $p \ge 5$ and $N \ge 5$ with $p \nmid N$, this answers Question 1.2.1 of [Castella–Wang-Erickson (2025)](https://doi.org/10.2140/tunis.2025.7.677) in characteristic zero for all weights $k \ge 2$: for $k \ge 3$, $H^0(\mathrm{SBO}_k^\bullet) \otimes_{\mathbb{Z}_p} \overline{\mathbb{Q}}_p$ identifies canonically with the CM span of Theorem 1.3, and for all $k \ge 2$ (including the weight-$2$ specialization $k = 2$), the second projection embeds $H^0(\mathrm{SBO}_{\Lambda,k}^\bullet) \otimes_{\mathbb{Z}_p} \overline{\mathbb{Q}}_p$ Hecke-equivariantly into the CM cuspidal subspace of $S_k^{\mathrm{ord}}(\Gamma_1(N)\cap\Gamma_0(p); \overline{\mathbb{Q}}_p)$. Remark 6.1 records an explicit counterexample ($b_n = p n^2$, $n \ge 3$) to the verbatim statement of Lemma 4.2.3(1) in verified versions of [CWE25], and proves the $k \ge 2$ specialization theorem independently of the critical control theorem using only ordinary Hida theory and Theorem 1.1.

Scope boundaries: our single-embedding $p$-adic period transversality method (Theorem 3.2) operates inside the Tannakian category $\mathcal{M}(F)$ of geometric (de Rham) $p$-adic representations. Consequently, non-classical $p$-adic weights in Hida or Coleman families, mod-$p$ local splitting (mod-$p$ companion forms), integral $\mathbb{Z}_p$-bases of $H^0(\mathrm{SBO}_k^\bullet)$ (beyond embedding the $\mathbb{Z}_p$-torsion-free module into the rational CM subspace), arbitrary $p$-power oldspaces $S_k^{\mathrm{cl}}(\Gamma_1(Np^r))$ ($r \ge 2$), and non-base-change equal-Hodge-sum local splitting over totally real fields remain outside the scope of this paper.

## Main dependencies

Section 3 (single-embedding $p$-adic period transversality, Theorem 3.2) uses results from OpenAI's December 30, 2026 arithmetic tensor curve preprints, pinned to the [OpenAI repository revision of December 31, 2026](https://github.com/openai/math/tree/a2bbc6fd79ca59f967fa6599169d1e688ca75185):

- [Part I: The arithmetic tensor curve and the zeros of Euler products](https://github.com/openai/math/blob/a2bbc6fd79ca59f967fa6599169d1e688ca75185/preprints/The-arithmetic-tensor-curve-December-30-2026/I/paper.pdf), §2.3 (existence of an admissible Euclidean tensor price).
- [Part XIII: Mixed reciprocity and the Bloch–Kato conjecture](https://github.com/openai/math/blob/a2bbc6fd79ca59f967fa6599169d1e688ca75185/preprints/The-arithmetic-tensor-curve-December-30-2026/XIII/paper.pdf), Proposition 2.1 and Theorem 2.5 (purity and semisimplicity of geometric $p$-adic representations).
- [Part XXIX: Periods, special values, and the choice of arithmetic tensor curve](https://github.com/openai/math/blob/a2bbc6fd79ca59f967fa6599169d1e688ca75185/preprints/The-arithmetic-tensor-curve-December-30-2026/XXIX/paper.pdf), Theorems 9.2, 22.3, and 43.1, Proposition 37.2, Lemma 43.2, §§42.4, 43.1, 50.2–50.3, and Proposition 50.3 (simultaneous realization, Galois density, Artin $A_F$-module description, algebraic local Weil–Deligne arrows, and $p$-adic period genericity).

Classical foundations follow [Barnet-Lamb–Gee–Geraghty–Taylor (2014)](https://doi.org/10.4007/annals.2014.179.2.3), [Newton–Thorne (2023)](https://doi.org/10.4171/JEMS/1228), [Brinon–Conrad (2009)](https://math.bu.edu/people/jsweinst/AWS/Files/BrinonConradPAdicHodgeTheory.pdf), [Breuil–Emerton (2010)](https://www.numdam.org/item/AST_2010__331__255_0/), [Coleman (1996)](https://doi.org/10.1007/s002220050051), [Wiles (1988)](https://doi.org/10.1007/BF01394275), [Ghate–Vatsal (2004)](https://doi.org/10.5802/aif.2077), [Hida (1986)](https://doi.org/10.1007/BF01390329), [Hida (2013)](https://doi.org/10.1090/s0894-0347-2013-00762-6), [Zhao (2014)](https://doi.org/10.5802/aif.2889), and [Castella–Wang-Erickson (2025)](https://doi.org/10.2140/tunis.2025.7.677).

## Building and checking

Use a standard TeX Live installation with `pdfLaTeX`, `BibTeX`, and `latexmk`. Run the following in the directory containing `main.tex` (no external files required):

```sh
latexmk -pdf -interaction=nonstopmode -halt-on-error main.tex
```

The output is `main.pdf` (34 pages, zero warnings, zero overfull boxes). The distributed PDF is named `coleman-greenberg-splitting-en.pdf`.

The standalone verification script `verify.py` uses only the Python 3 standard library:

```sh
python3 verify.py
```

It independently checks:
1. the sharp boundary elliptic curve $E \colon y^2 + xy = x^3 + 2$ over $\mathbb{Q}(\sqrt{3})$ at the inert prime $p = 7$ (discriminant, $j$-invariant, non-CM verification via $a_5 = 0$ and $a_{11} = -6$, supersingularity $a_7 = 0$, local splitting over $F_v \cong \mathbb{Q}_{49}$, and labeled jumps $(1,0)$ and $(0,1)$);
2. the counterexample $b_n = p n^2$ ($n \ge 3$) to the verbatim first-order congruences of [CWE25, Lemma 4.2.3(1)] across primes $5 \le p \le 23$;
3. the inertia-group upper-triangular conjugation and cocycle identities underlying Lemma 4.2 and Section 6.

## AI usage disclosure

OpenAI Codex contributed to the underlying research drafts, mathematical arguments, and initial verification notes, and Google Gemini assisted with literature verification, independent mathematical auditing, English manuscript drafting, LaTeX typesetting, and the accompanying verification script `verify.py`. All AI-assisted checks serve strictly as internal auditing tools and are not claimed to constitute human peer review. This preprint has not undergone external human peer review or formal verification.
