# Optional local Lean checks

These four files import `Init` only. They were run with Lean 4.37.1. Each file can be compiled independently. From this directory, with `lean` and `leanchecker` from the same toolchain on the path, run

```sh
set -e
for module in PierceCore PierceLevels PierceCover PierceSigns
do
    lean -j1 -o "$module.olean" "$module.lean"
    LEAN_PATH=. leanchecker -v "$module"
done
```

The `.olean` outputs are disposable build files. The source includes `#print axioms` for selected declarations. Kernel replay of these files checks the stated Lean propositions. The interpretation of the arithmetic expressions and the passage from matrices to scalar hypotheses remain part of the mathematical argument in the [paper](../main.pdf).

## What each file covers

- [PierceCore.lean](PierceCore.lean) proves ring identities and order implications for selected steps, including the determinant of the two-vector Gram matrix, the crossed weights, and the final chord summation. Its variables are scalars. It does not construct a minimizing matrix.
- [PierceLevels.lean](PierceLevels.lean) checks reference values in orders 5 through 100 using the recurrence $I_k=n^k-k I_{k-1}$. Its higher derivative tests start at order 9.
- [PierceCover.lean](PierceCover.lean) recomputes the two-dimensional rectangle cover in Appendix B by rational comparisons. A split requires both children. The depth budget is 16. The signed tests use $D=X^2+Y-Zu$ and $G=D^2-4X^2Y-Z^2V$ as in the paper. It also checks the small-order substitutions.
- [PierceSigns.lean](PierceSigns.lean) tests packed integer expressions for the derivative estimates, localization bounds and chord comparisons. Its local variable names may differ from the paper. It obtains second derivatives from the quadratic term in a truncated series. For the homogeneous curve, `rho` at the terminal step represents $((k-1)b)^k P_k(a/b)$.

## Interpreting the packed sign tests

For each coordinate with rational endpoints $a/c,b/c$, substitute $(a+bT)/(c(1+T))$. Each expression carries a positive common denominator, four degree bounds, the value of the cleared integer numerator, and a bound on the sum of the absolute coefficients of this numerator. Addition aligns denominators and degrees, multiplying by a missing power of $1+T$ as necessary. Each such linear factor increases the norm bound by a factor of two. Products multiply bounds by the triangle inequality.

Choose $B=2^b$ with the bit width specified in the file. For degree bounds strictly smaller than $n_1,n_2,n_3,n_4$, respectively, evaluate the four transformed variables at $B,B^{n_1},B^{n_1n_2},B^{n_1n_2n_3}$. Distinct monomials occupy distinct digit positions in base $B$. Each test requires the norm bound to be less than $B/2$, the evaluated integer to be positive and the top bit of every digit to be zero. If a negative coefficient occurred, the lowest position with a negative coefficient would have no carry or borrow from lower digits. Its digit would exceed $B/2$, a contradiction. All coefficients are therefore nonnegative and some coefficient is positive.

This argument proves strict positivity on the open box. The large-order chord tests use slightly enlarged $y$ intervals $(0,0.051)$ and $(0.049,0.112)$ for the two formulas for $\tau$. The code retains some factors that are positive in the interior, such as $y(M-1)$ in the gap test. The primary checker [verify.py](../verify.py) instead performs exact divisions where needed and tests all coefficients on the closed boxes in the paper. It covers the strict boundary comparisons as well. The Lean calculations are supplementary and do not amount to a formal proof of Pierce's conjecture.
