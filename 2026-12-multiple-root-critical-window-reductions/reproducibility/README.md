# Reproducibility Package: Norm-7 Order-6 First-Negative Certificates

This directory contains the dual independent exact-arithmetic verification pipelines and certified 18-regime table accompanying **Theorem 1.7** and **Section 6** of *Critical Shrinking-Window Reductions, Sufficient Criteria, and Certified Long-Waiting Instances for Multiple-Root Positivity and Continuous Skolem*.

The sequence studied is the minimal order-6 integer recurrence family
$$u_n(K) = 14^n \left[K n \bigl(1 - \operatorname{Re}\rho^n\bigr) - \frac{\operatorname{Im}\rho^n}{\sqrt{3}}\right], \qquad \rho = \frac{11 + 5i\sqrt{3}}{14} = e^{2\pi i \alpha}, \qquad \alpha = \frac{\arctan(\sqrt{3}/5)}{\pi}.$$

## Contents

- `first_negative_table.csv`: Certified 18-regime table of exact first negative indices $n_-(K) = q_j$ for all integers $1 \le K \le 2{,}101{,}917$ (ending at $q_{764\,710}$ of $1{,}309{,}551$ binary bits, $q_{764\,710} \equiv 556{,}269{,}907 \pmod{10^9+7}$).
- **Pipeline 1 (Pure integer Machin + binary-splitting $\arctan(\sqrt{3}/5)$ + global cylinder verification):**
  - `prefix-check.py`: Original Python script using `python-flint` (tested with `python-flint 0.9.0`).
  - `verify_machin_gmp.c`: Exact C/GMP port executing the identical integer Machin + binary-splitting + global cylinder verification algorithm with zero Python dependencies (runs in ~2.4 s on Apple Silicon).
- **Pipeline 2 (Outward-rounded MPFR $\arccos(11/14)/(2\pi)$ + exact GMP block-Euclidean verification):**
  - `verify_top2_mpfr.c`: Independent MPFR+GMP verifier certifying the two largest regimes ($j = 562{,}646$ and $j = 764{,}710$, ~7.7 s on Apple Silicon).
  - `verify_all18_mpfr.c`: Full 18-regime MPFR+GMP verifier emitting the complete CSV table directly from outward-rounded $\arccos(11/14)/(2\pi)$ (~7.7 s on Apple Silicon).

## Build and Verify

On macOS (with Homebrew `gmp` and `mpfr`) or Linux (with `libgmp-dev` and `libmpfr-dev`):

```bash
# On standard Linux (with libgmp-dev and libmpfr-dev):
cc -O2 verify_machin_gmp.c -lgmp -o verify_machin_gmp
cc -O2 verify_top2_mpfr.c -lmpfr -lgmp -o verify_top2_mpfr
cc -O2 verify_all18_mpfr.c -lmpfr -lgmp -o verify_all18_mpfr

# On macOS with Homebrew (Apple Silicon), add GMP/MPFR include and library paths:
# cc -O2 -I"$(brew --prefix gmp)/include" -L"$(brew --prefix gmp)/lib" verify_machin_gmp.c -lgmp -o verify_machin_gmp
# cc -O2 -I"$(brew --prefix gmp)/include" -I"$(brew --prefix mpfr)/include" -L"$(brew --prefix gmp)/lib" -L"$(brew --prefix mpfr)/lib" verify_top2_mpfr.c -lmpfr -lgmp -o verify_top2_mpfr
# cc -O2 -I"$(brew --prefix gmp)/include" -I"$(brew --prefix mpfr)/include" -L"$(brew --prefix gmp)/lib" -L"$(brew --prefix mpfr)/lib" verify_all18_mpfr.c -lmpfr -lgmp -o verify_all18_mpfr

./verify_machin_gmp > out_machin.csv
./verify_all18_mpfr > out_mpfr.csv
./verify_top2_mpfr

diff -u first_negative_table.csv out_machin.csv
diff -u first_negative_table.csv out_mpfr.csv
```

Both `diff` commands should exit with status `0` and produce zero output (exact byte-for-byte agreement across all 18 regimes). If `python-flint` is installed, you may additionally run:

```bash
python3 prefix-check.py > out_py.csv
diff -u first_negative_table.csv out_py.csv
```

## Scope Reminder

These programs certify finite properties up to convergent denominator $q_{764\,710}$ ($1 \le K \le 2{,}101{,}917$, and nonnegativity through $n \le q_{764\,710}$ for $K \ge 2{,}101{,}918$). They make no claim about Positivity for $K \ge 2{,}101{,}918$ or Ultimate Positivity for any $K \ge 1$.
