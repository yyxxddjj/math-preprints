# Reproducible Exact Verification Scripts

This directory contains all **8 standalone exact-arithmetic Python scripts** backing the finite-field character sums, periodic Pell congruence sieves, and certified outward rational interval bounds in Sections 6–8 of the paper, plus **1 independent symbolic audit script** (`independent_audit_checks.py`) that re-verifies all nine explicit $\mathbb{Q}$-rational surfaces, Jacobians, Descartes sign tables, finite-field tables, mod-2/mod-5/mod-9 reductions, and Wronskian mod-$p^2$ computations from scratch.

> **Scope note:** Theorem 1.1 (all nine explicit $\mathbb{Q}$-rational surfaces and the exact $(2,2)$-drop at $u = 1$) uses **none** of the eight search/sieve scripts—every identity in Section 4 is verified algebraically by hand (and independently cross-checked symbolically in `independent_audit_checks.py`).

## Environment & Dependencies

- **Python 3.10+** (tested with Python 3.12.9 on Apple Silicon arm64 macOS)
- **NumPy** (tested with NumPy 2.4.6; used by `s17_five_quadratic_all.py`, `s17_five_cubic_all.py`, `s17_two_prime_degrees.py`)
- **GMP (`libgmp`)** (used via `ctypes.util.find_library('gmp')` in `s17_five_cubic_all.py` and `s17_two_prime_degrees.py`, and optionally in `s17_five_quadratic_all.py` which has a pure-Python fallback)
  - On macOS with Homebrew GMP (`/opt/homebrew/lib/libgmp.dylib`), export `DYLD_LIBRARY_PATH=/opt/homebrew/lib` so Python's `ctypes.util.find_library('gmp')` locates `libgmp` automatically.
- **SymPy** (required only for `independent_audit_checks.py`)

All arithmetic in all nine scripts is 100% exact integer, rational, or symbolic arithmetic with **zero floating-point approximation** anywhere in the proof chain.

## Scripts and Observed Runtimes

Tested on Apple Silicon (arm64 macOS), Python 3.12.9, NumPy 2.4.6, Homebrew GMP (all 8 primary scripts exited with code `0` in `3m 15s` combined; `independent_audit_checks.py` exited with code `0` in `1.58s`):

| Script | Paper Reference | Certified Output | Runtime |
|---|---|---|---|
| `s17_cubic_sieve.py` | Theorem 6.9 | 6th-power sieve $\to 2$; mod-$72$ sieve $10368 \to 20$; $-3^{-9}$ excluded | 0.53 s |
| `s17_mixed_node.py` | Proposition 6.12(3) | 7 power sums at $p=5, u=1$; $C(25)C(-25)/25^8 \equiv 6 \pmod{(\mathbb{Q}^\times)^2}$ | 16.09 s |
| `s17_mixed_sieve.py` | Proposition 6.10(3) | $S_p(r)$ for $p \le 19$ ($37 \to 2$); provides `table(p)` ($p \le 37$) to `s17_pell_sieve.py` | 0.45 s |
| `s17_pell_sieve.py` | Proposition 6.13, Theorem 6.15 | $37 \to 2$ finite list; periodic Pell sieves for $D \neq 3$ and $D = 3$ | 8.02 s |
| `s17_five_interval.py` | Theorem 7.4 | 152-digit outward integer intervals for exact period derivatives; errors $< 3 \times 10^{-115}$ | 0.67 s |
| `s17_five_quadratic_all.py` | Theorem 8.6 | $42 \to 3$ norms over $\mathcal{P}$; norm-$1$ sieve $94 \to 3 \to 2$ over $\mathcal{Q}$ | 15.49 s |
| `s17_five_cubic_all.py` | Theorem 1.3 | $62 \to 13 \to 0$ norms across $p \in \{11, 13, 17\}$ | 75.66 s |
| `s17_two_prime_degrees.py` | Theorem 1.4 | $411$ ($p=13$) vs. $895$ ($p=17$) non-exceptional orbits: $0$ common square classes | 77.59 s |
| `independent_audit_checks.py` | Sections 4, 6, 8 & Appendix A | Independent SymPy/Python re-verification of all 9 surfaces, Jacobians, Descartes sign tables, Tables 4–6, mod-9/mod-2/mod-5 reductions, and Wronskian mod $p^2$ | 1.58 s |

## Quick Reproduction

Run from inside this `code/` directory:

```bash
# On macOS with Homebrew GMP:
export DYLD_LIBRARY_PATH=/opt/homebrew/lib

for s in \
  s17_cubic_sieve.py \
  s17_mixed_node.py \
  s17_mixed_sieve.py \
  s17_pell_sieve.py \
  s17_five_interval.py \
  s17_five_quadratic_all.py \
  s17_five_cubic_all.py \
  s17_two_prime_degrees.py \
  independent_audit_checks.py; do
  echo "=== Running $s ==="
  python3 "$s"
done
```
