# Complete Rational, Cubic, and Local-Embedding Classification of Hodge Classes on Four Hypergeometric Fourfold Families

**Kun He** · Renmin University of China · [hekun2023@ruc.edu.cn](mailto:hekun2023@ruc.edu.cn)

**Wenjie Jian** · Beijing Institute of Technology · [1120233310@bit.edu.cn](mailto:1120233310@bit.edu.cn)

[English preprint · 78 pages](2026-12-hypergeometric-fourfold-rational-classification-en.pdf) · [LaTeX](main.tex) · [Sections](sections/) · [Bibliography](refs.bib) · [Exact Verification Code](code/)

## Abstract

We completely classify the lowest-weight rational $(2,2)$-Hodge classes and establish the rational Hodge conjecture in every codimension on every smooth projective compactification across all nonzero rational parameters $u \in \mathbb{Q}^\times$ (including the singular parameter $u = 1$) for four classical rank-$5$ hypergeometric double-cover fourfold families with infinity monodromy $\Phi_2^5$, $\Phi_2^3\Phi_4$, $\Phi_2^3\Phi_3$, and $\Phi_2\Phi_3\Phi_4$. Across all $u \in \mathbb{Q}^\times$, a nonzero lowest-weight rational $(2,2)$-class occurs at precisely nine parameters—$\{-1024, -4, -1/4, -1/1024\}$ for $\Phi_2^5$, $\{1/16\}$ for $\Phi_2^3\Phi_4$, $\{-27, 27/64\}$ for $\Phi_2^3\Phi_3$, and $\{-27/16, -1/48\}$ for $\Phi_2\Phi_3\Phi_4$—where the space is $1$-dimensional and spanned by the difference of two $\mathbb{Q}$-rational splitting surfaces. For the first family $\Phi_2^5$, we further prove that no new jump parameter arises over any algebraic number $u \in \overline{\mathbb{Q}}^\times$ of degree $[\mathbb{Q}(u):\mathbb{Q}] \le 3$, nor over any algebraic parameter $u \in \overline{\mathbb{Q}}^\times$ of arbitrary degree, height, and ramification whose field $\mathbb{Q}(u)$ embeds into $\mathbb{Q}_{13}$ and $\mathbb{Q}_{17}$ (or satisfies explicit mod-$13$ and mod-$17$ residue conditions).

We strictly separate classical geometric results from arithmetic exclusions: the construction of all nine $\mathbb{Q}$-rational surfaces with elementary, self-contained compact $4$-cycle pairings—including all three previously open odd-denominator fibers ($\Phi_2^5$ at $-1/1024, -1024$ via the cluster pentagon identity and $\Phi_2\Phi_3\Phi_4$ at $-1/48$ via a cubic elliptic section)—together with the exact $(2,2)$-drop theorem at $u = 1$ are completely self-contained and unconditional on recent preprints or computer searches. Excluding all remaining rational, degree-$\le 3$, and local-embedding parameters combines integral equivariant models, mod-$2$ and mod-$3$ arithmetic covers, Pell sieves, derived de Rham period denominator bounds, crystalline Frobenius sign rigidity, and horizontal $D_{\mathrm{pst}}$ transport with mixed-motive Mumford–Tate and Galois-transport theorems from recent December 2026 preprints of Goel and Barez, backed by eight reproducible exact-arithmetic scripts.

## Main results

### Part I: Completely classical & unconditional geometric results (zero external preprints, zero computer searches)

* **[Theorem 1.1](sections/01-intro.tex) (Explicit $\mathbb{Q}$-rational surfaces at all nine jump points and exact $(2,2)$-drop at $u = 1$):**
  1. **All nine nonzero rational jump parameters:** For each of the nine parameters below, we construct an explicit pair of $\tau$-conjugate irreducible closed $\mathbb{Q}$-rational surfaces $S_\pm \subset V_u$ whose anti-invariant difference $[S_+] - [S_-]$ pairs nonvanishingly with an explicit compact $4$-cycle in $H_4(V_u, \mathbb{Q})$, proving $\dim_{\mathbb{Q}} E(u) = 1$, generation by $[S_+] - [S_-]$, and the rational Hodge conjecture in every codimension on every smooth projective compactification of $V_u$:

     | Family | Jump $u \in \mathbb{Q}^\times$ | Discriminant $D$ | Prior status | Proof in Section 4 |
     |---|---|---|---|---|
     | $\Phi_2^5$ | $-1/4, -4$ | $5$ | rStation 312, §3.1 | Limit torus ([Proposition 4.1](sections/04-explicit-surfaces.tex)) |
     | $\Phi_2^5$ | $-1/1024, -1024$ | $41$ | Open (rStation 314) | Cluster pentagon ([Theorem 4.2](sections/04-explicit-surfaces.tex)) |
     | $\Phi_2^3\Phi_4$ | $1/16$ | $15$ | rStation 312, §3.2 | Limit torus ([Proposition 4.3](sections/04-explicit-surfaces.tex)) |
     | $\Phi_2^3\Phi_3$ | $27/64$ | $37$ | rStation 312, §3.3 | Rational intervals ([Proposition 4.4](sections/04-explicit-surfaces.tex)) |
     | $\Phi_2^3\Phi_3$ | $-27$ | $7$ | rStation 314 (Arb) | $2$-isogeny & cube-root $4$-cycle ([Theorem 4.5](sections/04-explicit-surfaces.tex)) |
     | $\Phi_2\Phi_3\Phi_4$ | $-27/16$ | $43$ | rStation 312, §3.4 | Reciprocal torus ([Proposition 4.6](sections/04-explicit-surfaces.tex)) |
     | $\Phi_2\Phi_3\Phi_4$ | $-1/48$ | $3$ | Open (rStation 314) | Cubic elliptic section ([Theorem 4.7](sections/04-explicit-surfaces.tex)) |

  2. **Exact $(2,2)$-drop at $u = 1$:** In all four families (and generally in any five-factor product double cover with at least three unit exponents), $V_1$ is smooth and connected, $h^{j,4-j}(W_4 H^4(V_1, \mathbb{Q})) = h^{j,4-j}(W_4 H^4(V_u, \mathbb{Q})) - \mathbf{1}_{j=2}$, hence $h^{2,2}(W_4 H^4(V_1, \mathbb{Q})) = 0$, $E(1) = 0$, and every smooth projective compactification of $V_1$ satisfies the rational Hodge conjecture in every codimension ([Theorem 3.4](sections/03-cohomology-and-u1.tex)).
* **[Section 7](sections/07-padic-periods.tex) (Classical $p$-adic period engine for $\Phi_2^5$):** Unconditionally proves the uniform derived de Rham denominator-$24$ bound via Beilinson/Bhatt–Morrow–Scholze ([Proposition 7.2](sections/07-padic-periods.tex)), exact period derivatives at $a \in \{-1/4, -1/1024, -1024\}$ ([Theorem 7.4](sections/07-padic-periods.tex)), and Frobenius-graph PD-envelope divisibility ([Lemma 7.5](sections/07-padic-periods.tex)).

### Part II: Global rational, cubic, and unbounded-degree local-embedding classifications

Invoking the mixed-motive Mumford–Tate and Galois-transport theorems of Goel (`2612.04102v1`, `2612.05194v1`) and Barez (`2612.04513v1`) as detailed in [Fact 5.3](sections/05-arithmetic-framework.tex) and [Table 2](sections/01-intro.tex):

* **[Theorem 1.2](sections/01-intro.tex) (Complete rational classification across all $u \in \mathbb{Q}^\times$):** In all four families and for every $u \in \mathbb{Q}^\times$ (including $u = 1$, with no height bound), every smooth projective compactification of $V_u$ satisfies the rational Hodge conjecture in every codimension, and $\dim_{\mathbb{Q}} E(u) = 1$ if and only if $u$ is one of the nine parameters in Table 1 ($E(u) = 0$ otherwise).
* **[Theorem 1.3](sections/01-intro.tex) (Complete degree-$\le 3$ classification for $\Phi_2^5$):** For every nonzero algebraic number $u \in \overline{\mathbb{Q}}^\times$ of degree $[\mathbb{Q}(u):\mathbb{Q}] \le 3$ (with no restriction on height, ramification, discriminant, or Galois group), $E(u) = 0$ unless $u \in \{-1024, -4, -1/4, -1/1024\}$, and every smooth projective compactification of $V_u$ satisfies the rational Hodge conjecture in every codimension.
* **[Theorem 1.4](sections/01-intro.tex) (Unbounded-degree two-prime local criterion for $\Phi_2^5$):** For any algebraic number $u \in \overline{\mathbb{Q}}^\times$ of arbitrary degree, height, and ramification whose field $K = \mathbb{Q}(u)$ embeds into $\mathbb{Q}_{13}$ and $\mathbb{Q}_{17}$ (or more generally satisfies explicit mod-$13$ and mod-$17$ residue and valuation conditions in Theorem 1.4), $E(u) = 0$ unless $u \in \{-1024, -4, -1/4, -1/1024\}$.

## Exact external dependency boundary

| Result | Goel `2612.04102v1` (Thms. B, 8.1(2)) | Goel `2612.05194v1` (Prop. 1.2) | Barez `2612.04513v1` (Thm. C direct) |
|---|---|---|---|
| **Theorem 1.1** (all 9 surfaces $+ u = 1$) | **None** | **None** | **None** |
| **Sections 3, 4, and 7** (all classical geometric & $p$-adic foundations) | **None** | **None** | **None** |
| **Theorem 6.2** ($\Phi_2^5$, all $u \in \mathbb{Q}^\times$) | No | Yes ($\ell \in \{3, 5\}$) | No |
| **Theorem 6.5** ($\Phi_2^3\Phi_4$, all $u \in \mathbb{Q}^\times$) | Yes | Yes | No |
| **Theorem 6.9** ($\Phi_2^3\Phi_3$, all $u \in \mathbb{Q}^\times$) | Yes | Yes | No |
| **Theorem 6.15** ($\Phi_2\Phi_3\Phi_4$, all $u \in \mathbb{Q}^\times$) | Yes | Yes | Yes |
| **Theorems 1.3, 1.4, and 8.6** ($\Phi_2^5$, deg $\le 3$ & local) | Yes | Yes | Yes |

*Note on transitive dependencies and preprint status:* Goel [`2612.05194v1`](https://hexagonmath.org/pdf/2612.05194v1), Proposition 1.2 is deduced in that preprint from Barez [`2612.04513v1`](https://hexagonmath.org/pdf/2612.04513v1), Theorems A–B and Corollary 5.2 (which in turn relies on Goel [`2612.04102v1`](https://hexagonmath.org/pdf/2612.04102v1)). Goel (`2612.04102v1`, `2612.05194v1`) and Barez (`2612.04513v1`) are recent December 2026 preprints that have not undergone journal peer review; moreover, as explicitly noted in Barez `2612.04513v1`, §2 and Remark 2.1, those theorems rely on an affine monodromy comparison assertion extracted from an OpenAI Lean archive whose geometric interpretation has not been independently certified by Comparator. We do **not** use mixed-Hodge Zilber–Pink bounds or the uniform integral index theorem (`2612.05194v1`, Theorem 1.1(1)).

## Reproducible exact verification code

All **8 standalone exact-arithmetic scripts** backing Sections 6–8 plus an **independent symbolic audit script** (`independent_audit_checks.py`) are archived in [`code/`](code/) with zero floating-point approximation anywhere in the proof chain. On an Apple Silicon (arm64 macOS) workstation running Python 3.12.9, NumPy 2.4.6, and Homebrew GMP (`DYLD_LIBRARY_PATH=/opt/homebrew/lib`), all 8 primary scripts exited with status `0` in `3m 15s` combined, and `independent_audit_checks.py` verified all 9 surfaces, Jacobians, Descartes sign tables, Tables 4–6, mod-9/mod-2/mod-5 reductions, and Wronskian mod-$p^2$ computations in `1.58s`. See [`code/README.md`](code/README.md) for exact commands and per-script timings.

## Verification & AI assistance

This manuscript was developed within an AI-assisted mathematical research and verification workflow, in which proof discovery, dependency decomposition, exact script verification, and manuscript auditing were conducted interactively with large language models and verified line-by-line by independent mathematical review (including four separate fresh-context section and full-manuscript adversarial referee audits) and exact symbolic/integer recomputation under human mathematical supervision. All cited external theorems and primary texts were verified directly against their sources without independently re-proving external preprints. This preprint has not undergone external journal peer review or formal verification in a proof assistant.

## Rebuild

With TeX Live (`pdflatex`, `bibtex`, `latexmk`), run from this directory:

```sh
latexmk -pdf -halt-on-error main.tex
```

This compiles `main.pdf` (78 pages, posted here as `2026-12-hypergeometric-fourfold-rational-classification-en.pdf`) with zero errors and zero warnings. Figure 1 is drawn in TikZ and all bibliography entries are local in `refs.bib`.
