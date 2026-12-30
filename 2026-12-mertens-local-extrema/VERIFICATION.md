# Proof checks and dependencies

This note accompanies [Extreme values of the normalized Mertens function on logarithmic intervals](2026-12-mertens-local-extrema-en.pdf). The main theorem is a statement about limits. The numerical illustration and the shorter interval in Corollary 6.2 have separate dependencies.

## Reading the proof

| Claim | Check |
|---|---|
| [Theorem 1.1](sections/localization.tex) | Fix the sign, the strict level and $c>0$ before taking $Y$ large. An interval of logarithmic radius $h=\frac12\log(c\log Y)$ leaves radius $h-D-1$ for the kernel. The unit margin protects both endpoints under rounding. |
| [Proposition 2.1](sections/theta.tex) | For a zero of order $m$, the vanishing of the first $m$ Taylor coefficients gives two tail formulas for the divided kernel. The leading coefficient of $Q_\rho$ is $J(\rho)/(m-1)!$. The return distance and the exponent in the tail bound are independent of the chosen zero. |
| [Lemma 2.3](sections/localization.tex) | The exponent saved by truncation is $\lambda=\kappa c e^{-2D-2}/2$. In the simple critical-line case first fix the kernel, then take $\varepsilon<\lambda$. If $\Theta>1/2$, first set $\kappa=1$ and $D=D_0$, then take $2\varepsilon<\min(\Theta-1/2,\lambda)$ and choose $\beta>\Theta-\varepsilon$. This gives $\Theta-1/2+\varepsilon-\lambda<\beta-1/2$. |
| [Proposition 4.1](sections/interpolation.tex) | The regularized quotient and its weak derivative lie in $L^2$. The inverse transform is in $L^1$ by Cauchy–Schwarz. Only that factor is truncated. The endpoint atoms restore positivity on the entire real axis. The factor $\xi$ cancels all unselected poles before inversion. |
| [Lemma 5.1](sections/recovery.tex) | The height bound is [Titchmarsh, second edition, Theorem 9.7](https://sites.math.rutgers.edu/~zeilberg/EM18/TitchmarshZeta.pdf#page=114). On the outer horizontal sides the multiplier is uniformly $O(T^{-p})$. The pole at zero contributes $-2$. The left integral is $O(x^{-1/2})$ before normalization. |
| [Proposition 2.2](sections/recovery.tex) | First choose the half-integer $x$, then one height, then one kernel within the required mass tolerance. Only the center moves. Compactness uses the closure of the phase orbit, so no linear independence is assumed. |
| [Corollary 6.1](sections/shorter.tex) | An upper bound on the signed function controls the discarded signed tail. This argument does not need a bound in the other direction. The fixed interval ratio may depend on the level. |

## External inputs

* The proof of Theorem 1.1 covers all configurations of the nontrivial zeros by cases. It uses no numerical zero table, no bound for a negative moment and no proof of the Riemann hypothesis. The power bound in Section 2 is derived there. The half-integer Perron formula is the first line of [Titchmarsh (14.25.3), p. 370](https://sites.math.rutgers.edu/~zeilberg/EM18/TitchmarshZeta.pdf#page=190).
* Corollary 1.2 uses the strict inequalities on [p. 139 of Odlyzko and te Riele](https://ir.cwi.nl/pub/1823/1823D.pdf#page=2). No new computational record is asserted. Neither their numerical work nor the later computations cited for context were repeated here.
* Corollary 6.2 uses [OpenAI, Theorem 1.1, December 11 edition](https://github.com/openai/math/blob/0364b3e06d1c3b91010358658966a9ae79491f15/preprints/The-extended-Riemann-hypothesis-for-Dedekind-zeta-functions-December-11-2026/paper.pdf) for the field of rational numbers. This supplies the hypothesis of [Bui, Florea and Heycock, version 1, Theorem 1.4, p. 4](https://arxiv.org/pdf/2610.27591v1#page=4). With $k=1$ the latter bounds $|M(x)|/\sqrt{x}$ by a constant times $\exp(C\sqrt{\log x/\log\log x})$. For each fixed level the proof gives a multiplier depending on the level. Passing to both limiting extremes uses $w(Y)\to\infty$.
* [Barritz, version 1, Theorems 1 and 2](https://hexagonmath.org/pdf/2612.04913v1) treats the levels of magnitude $1/300$. Section 2 of that preprint is a precedent for cancellation with the theta kernel. The proof here derives the transform and the kernel bounds directly.

## Scope

The checks concern the analytic argument and the statements, versions and applicability of the cited results. They do not include rederivations of the two external preprints. OpenAI's Codex was used for separate section reviews and a whole-manuscript review. These are AI-assisted checks. The manuscript has not undergone external peer review. Auxiliary formal work on compact recurrence and truncation with assumed integral bounds does not verify the kernel construction, the contour arguments or the complete theorem. No formal result is needed to read the proof.
