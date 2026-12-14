# Math Preprints

Research manuscripts in combinatorics, probability, algorithms, and theoretical computer science by **Wenjie Jian**.

> **Verification & methodology note:** Manuscripts in this repository were developed with an AI-assisted structured proving workflow and independently checked at the lemma/node level prior to manuscript drafting. Please check individual papers and report any issues or comments via GitHub Issues.

## Manuscripts

| Date | Title | Area | Files |
|---|---|---|---|
| 2026-11 | **Almost $4$-Covers of High-Dimensional Hypercubes** | Combinatorics | [PDF](2026-11-hypercube-four-cover/Almost-4-Covers-of-High-Dimensional-Hypercubes.pdf) · [TeX](2026-11-hypercube-four-cover/Almost-4-Covers-of-High-Dimensional-Hypercubes.tex) |
| 2026-12 | **An $O(n^{3/2})$ Average-Case Upper Bound for Three-Pass Shellsort** | Algorithms | [PDF](2026-12-three-pass-shellsort/three-pass-shellsort.pdf) · [TeX](2026-12-three-pass-shellsort/three-pass-shellsort.tex) |
| 2026-12 | **Cutoff for the Adjacent Beta Resampling Chain on the Simplex in the Non-Log-Concave Regime** | Probability | [PDF](2026-12-simplex-beta-resampling-cutoff/simplex-beta-cutoff-en.pdf) · [TeX](2026-12-simplex-beta-resampling-cutoff/simplex-beta-cutoff-en.tex) |
| 2026-12 | **Popular Differences for Mixed-Rank Three-Point Matrix Patterns in Integer Grids** | Additive Combinatorics | [PDF](2026-12-mixed-rank-popular-differences/mixed-rank-popular-differences-en.pdf) · [TeX](2026-12-mixed-rank-popular-differences/mixed-rank-popular-differences-en.tex) |
| 2026-12 | **Sorting $X+Y$ in $O(n^2 \log n / \log\log n)$ Expected Time on the Exact Real RAM without Floor** | Algorithms | [PDF](2026-12-x-plus-y-sorting/xy-sorting-en.pdf) · [TeX](2026-12-x-plus-y-sorting/xy-sorting-en.tex) |
| 2026-12 | **Decidability of the Skolem Problem for Integer Linear Recurrence Sequences** | Number Theory / Computability | [PDF](2026-12-skolem-decidability/skolem-decidability-en.pdf) · [TeX](2026-12-skolem-decidability/skolem-decidability-en.tex) |
| 2026-12 | **Effective Noncancellation and Positivity for Simple Linear Recurrences** | Number Theory / Computability | [PDF](2026-12-simple-lrs-positivity/simple-lrs-positivity-en.pdf) · [TeX](2026-12-simple-lrs-positivity/simple-lrs-positivity-en.tex) |
| 2026-12 | **Uniform Decidability of the Simple Continuous Skolem Problem in Arbitrary Dimension** | Dynamical Systems / Computability | [PDF](2026-12-simple-continuous-skolem/simple-continuous-skolem-en.pdf) · [TeX](2026-12-simple-continuous-skolem/simple-continuous-skolem-en.tex) |
| 2026-12 | **Effective Separation on Mixed Exponential Orbits: Skolem Problems, Positivity, and Semialgebraic Reachability with a Shared Clock** | Number Theory / Dynamical Systems / Computability | [PDF](2026-12-mixed-exponential-orbits/mixed-exponential-orbits-en.pdf) · [TeX](2026-12-mixed-exponential-orbits/mixed-exponential-orbits-en.tex) |
| 2026-12 | **A Quantitative Strengthening of Schanuel's Conjecture** | Transcendence Theory / Computability | [PDF](2026-12-quantitative-schanuel/quantitative-schanuel-en.pdf) · [TeX](2026-12-quantitative-schanuel/quantitative-schanuel-en.tex) |

---

### Almost $4$-Covers of High-Dimensional Hypercubes
- **Author:** Wenjie Jian
- **Open problem addressed:** Asymptotic $k=4$ case of the **Clifton–Huang conjecture** (*On almost $k$-covers of hypercubes*, Combinatorica 40, 2020) for real affine hyperplane covers of $\{0,1\}^n \setminus \{0\}$ avoiding the origin; breaks the **Sauermann–Wigderson (2022)** polynomial degree barrier $n + 2k - 3 = n + 5$.
- **Main result:** There exists $n_0$ such that for all $n \ge n_0$, the minimum size of an almost $4$-cover of $\{0,1\}^n$ is $f(n,4) = n + 6$.
- **Keywords:** Boolean hypercube, almost $k$-cover, hyperplane covering, Clifton–Huang conjecture, Sauermann–Wigderson barrier, Alon–Füredi theorem, Combinatorial Nullstellensatz.
- **Files:** [Almost-4-Covers-of-High-Dimensional-Hypercubes.pdf](2026-11-hypercube-four-cover/Almost-4-Covers-of-High-Dimensional-Hypercubes.pdf) · [LaTeX source](2026-11-hypercube-four-cover/)

### An $O(n^{3/2})$ Average-Case Upper Bound for Three-Pass Shellsort
- **Author:** Wenjie Jian
- **Open problem addressed:** Average-case comparison complexity of three-pass $(h, g, 1)$-Shellsort (**Yao 1980**; **Janson–Knuth 1997**, *Shellsort with Three Increments*, Random Structures & Algorithms 10, `arXiv:cs/9608105`, which proved $O(n^{23/15})$ and predicted $O(n^{3/2})$ at $h = \Theta(n^{1/2})$, $g = \Theta(n^{1/4})$).
- **Main result:** For every oblivious coprime increment sequence with $h(n) = \Theta(n^{1/2})$ and $g(n) = \Theta(n^{1/4})$, the expected number of comparisons of three-pass $(h,g,1)$-Shellsort is $\mathbb{E}[C_n(h(n), g(n))] = O(n^{3/2})$, matching the $\Omega(n^{3/2})$ lower bound.
- **Keywords:** Shellsort, three-pass Shellsort, $(h, g, 1)$-Shellsort, average-case analysis, Janson–Knuth conjecture, Yao (1980), Spearman's footrule, inversions.
- **Files:** [three-pass-shellsort.pdf](2026-12-three-pass-shellsort/three-pass-shellsort.pdf) · [LaTeX source](2026-12-three-pass-shellsort/)

### Cutoff for the Adjacent Beta Resampling Chain on the Simplex in the Non-Log-Concave Regime
- **Author:** Wenjie Jian
- **Open problem addressed:** Small-parameter ($0 < \alpha < 1$) cutoff conjecture of **Caputo, Labbé, and Lacoin (2020)** (*Mixing Time of the Adjacent Walk on the Simplex*, The Annals of Probability 48(5), 2449–2493, `arXiv:1904.01088`, Theorem 2 and Remark 3), which proved total-variation cutoff at $\frac{1}{\pi^2} N^2 \log N$ for $\alpha \ge 1$ and conjectured the same for all $0 < \alpha < 1$ where the $\mathrm{Beta}(\alpha,\alpha)$ density is neither log-concave nor unimodal.
- **Main result:** For every fixed $0 < \alpha < 1$ and $0 < \varepsilon < 1$, the continuous-time adjacent $\mathrm{Beta}(\alpha,\alpha)$ resampling chain on the simplex $\Delta_{N-1}$ exhibits total-variation cutoff at $\frac{1}{\pi^2} N^2 \log N$, i.e., $\lim_{N \to \infty} T_{N,\alpha}(\varepsilon)/(N^2 \log N) = 1/\pi^2$, together with a self-contained matching lower bound for all $\alpha > 0$.
- **Keywords:** Markov chain mixing time, cutoff phenomenon, adjacent walk on the simplex, Beta resampling chain, Dirichlet distribution, non-log-concave regime, Caputo–Labbé–Lacoin conjecture, monotone grand coupling, exponential tilting, maximal coupling.
- **Files:** [simplex-beta-cutoff-en.pdf](2026-12-simplex-beta-resampling-cutoff/simplex-beta-cutoff-en.pdf) · [LaTeX source](2026-12-simplex-beta-resampling-cutoff/)

### Popular Differences for Mixed-Rank Three-Point Matrix Patterns in Integer Grids
- **Author:** Wenjie Jian
- **Open problem addressed:** Mixed-rank case ($\operatorname{rank}_{\mathbb{Q}} M_1 = 2$, $\operatorname{rank}_{\mathbb{Q}} M_2 = 1$, $\det(M_2 - M_1) \ne 0$) of **Conjecture 7.6 of Ackelsberg, Bergelson, and Shalom (2022)** (*Khintchine-Type Recurrence for 3-Point Configurations*, Forum of Mathematics, Sigma 10, e107, `arXiv:2201.03924`) and **Conjecture 1.22 of Ackelsberg (2025)** (*Khintchine-Type Double Recurrence in Abelian Groups*, Ergodic Theory and Dynamical Systems 45, `arXiv:2307.04698`). Together with **Berger–Sah–Sawhney–Tidor (2022)** (`arXiv:2102.01684`) and the rank-one case of ABS (2022), this completely resolves Conjecture 7.6 for all nonzero $2\times 2$ integer matrix pairs with $\det(M_2 - M_1) \ne 0$.
- **Main result:** For every $\alpha \in (0, 1]$, $\varepsilon > 0$, sufficiently large $N$, and $A \subseteq \{1,\dots,N\}^2$ with $|A| \ge \alpha N^2$, there exists $d \in \mathbb{Z}^2$ with $M_1 d \ne 0$ and $M_2 d \ne 0$ such that $|\{x \in \mathbb{Z}^2 : x, x + M_1 d, x + M_2 d \in A\}| > (\alpha^3 - \varepsilon) N^2$.
- **Keywords:** additive combinatorics, popular differences, three-point matrix patterns, mixed-rank matrices, Khintchine-type recurrence, Ackelsberg–Bergelson–Shalom conjecture, arithmetic regularity lemma, Bohr sets, Fourier analysis.
- **Files:** [mixed-rank-popular-differences-en.pdf](2026-12-mixed-rank-popular-differences/mixed-rank-popular-differences-en.pdf) · [LaTeX source](2026-12-mixed-rank-popular-differences/)

### Sorting $X+Y$ in $O(n^2 \log n / \log\log n)$ Expected Time on the Exact Real RAM without Floor
- **Author:** Wenjie Jian
- **Open problem addressed:** Uniform time complexity of sorting pairwise sums $X+Y$ for arbitrary real inputs (**Harper–Payne–Savage–Straus 1975**; **Berlekamp / Fredman 1976**; **The Open Problems Project, Problem 41**; **Lambert 1992**; **Steiger–Streinu 1995**; **Kane–Lovett–Moran 2019**), breaking the naive $O(n^2 \log n)$ uniform time barrier in the standard unit-cost exact real RAM model without floor.
- **Main result:** An exact Las Vegas randomized algorithm on the standard unit-cost exact real RAM without floor sorting $X+Y$ for arbitrary real inputs in $O(n^2 \log(n+2)/(1 + \log\log(n+4)))$ expected time for every fixed input and $O(n^2 \log(n+2))$ worst-case time, alongside deterministic worst-case $o(n^2 \log n)$ algorithms for three structured input families. *(Scope note: deterministic $o(n^2 \log n)$ for arbitrary real inputs remains open, and the algorithm uses unit-cost exact arithmetic on super-logarithmic real register magnitudes audited explicitly in the paper.)*
- **Keywords:** $X+Y$ sorting, pairwise sums, Fredman (1976), Open Problems Project Problem 41, real RAM without floor, Las Vegas algorithm, Lanczos projection, backwards analysis, integer sumsets.
- **Files:** [xy-sorting-en.pdf](2026-12-x-plus-y-sorting/xy-sorting-en.pdf) · [LaTeX source](2026-12-x-plus-y-sorting/)

### Decidability of the Skolem Problem for Integer Linear Recurrence Sequences
- **Authors** — Wenjie Jian and Kun He
- **Open problem addressed** — The Skolem problem asks whether a given integer linear recurrence sequence has a zero term.
- **Main result** — This research draft presents a uniform algorithm for computing the complete zero set of an integer linear recurrence of arbitrary order, including repeated characteristic roots. It represents the zeros as a finite set and finitely many arithmetic progressions.
- **AI disclosure and draft status** — GPT-6.3 Astra produced the core proof of the main theorem. The Lean verification covers the four-terminal crossing lemma. The authors plan to revise the entire manuscript over the next few weeks.
- **Keywords** — Skolem problem, linear recurrence sequences, decidability, arithmetic tensor geometry, Witt vectors, proof search.
- **Files** — [skolem-decidability-en.pdf](2026-12-skolem-decidability/skolem-decidability-en.pdf) · [LaTeX source](2026-12-skolem-decidability/)

### Effective Noncancellation and Positivity for Simple Linear Recurrences
- **Authors** — Kun He and Wenjie Jian
- **Problem** — Given an integer linear recurrence sequence with distinct, nonzero characteristic roots, is every term nonnegative?
- **Main result** — This preprint gives an alternative proof of decidability in arbitrary order. It reduces the search for a cutoff to at most one lower-bound query for the squared modulus of a power sum on the unit circle. The proof uses a single derivation and Vandermonde inversion to control cancellation at a prescribed complex embedding.
- **Arithmetic input** — The argument uses the logarithmic Jacobian inequality for algebraic charts in OpenAI's preprint on Vojta's conjecture. The manuscript specifies this input in Section 4.1.
- **AI disclosure and draft status** — GPT-6.3 Astra produced the core proof of the main theorem. The authors plan to revise the manuscript over the next few weeks.
- **Files** — [PDF](2026-12-simple-lrs-positivity/simple-lrs-positivity-en.pdf) · [LaTeX source](2026-12-simple-lrs-positivity/)

### Uniform Decidability of the Simple Continuous Skolem Problem in Arbitrary Dimension
- **Authors** — Kun He and Wenjie Jian
- **Problem** — Simple continuous Skolem problem (Chonev–Ouaknine–Worrell, ICALP 2016 / JACM 2023): given real algebraic parameters specifying a constant-coefficient real exponential sum $f(t) = \sum_{j=1}^m e^{a_j t}(c_j\cos(b_j t) + d_j\sin(b_j t))$—equivalently, a diagonalizable real algebraic continuous linear dynamical system $\dot x = Ax$ and a real algebraic hyperplane through the origin—decide whether $f(t) = 0$ for some real $t \ge 0$ across arbitrary numbers of terms, real parts, and frequency ranks.
- **Main result** — Unconditionally establishes an effective torus trichotomy, two-sided exponential Hausdorff convergence, a bound of at most $s$ full-torus degenerations, and a computable codimension-one uniform waiting bound $(A_0, L_0)$ via moving real-root graphs and Taylor-certified crossings (Theorem 1.6). Combining this geometric pipeline with affine-frame conjugation on level-four Kummer direct sums and dimension-only Henkin–ultrapower refutation search yields a computable exponent $B(r)$ depending solely on the frequency rank $r$ (Theorem 1.4), proving uniform decidability and boundedness classification for the simple continuous Skolem problem in arbitrary dimension without separately assuming Schanuel's conjecture or on-graph representative correction (Theorem 1.2 and Corollary 1.3).
- **External arithmetic-geometric input** — The torus trichotomy, Hausdorff convergence, integer algebraic envelopes, and codimension-one waiting bound (Theorem 1.6) are completely unconditional and self-contained. Only the high-codimension transcendence bound and full decision procedure (Theorems 1.2 and 1.4, Corollary 1.5) invoke as their sole external input the finite-precision comparison theorem for affine gapped representatives in model $\mathrm{R}$ from OpenAI's December 2026 preprint *Effective Zilber–Pink for Mixed Shimura Varieties*, whose exact scope and Lean 4 formalization boundary are documented in Assumption 3.3 and Remark 3.4.
- **AI disclosure and draft status** — GPT-6.3 Astra produced the core proof of the main results. The manuscript has not been formally verified in Lean.
- **Keywords** — continuous Skolem problem, exponential sums, continuous linear dynamical systems, torus trichotomy, Kronecker approximation, level-four Kummer path systems, affine-frame conjugation, Henkin–ultrapower proof search.
- **Files** — [PDF](2026-12-simple-continuous-skolem/simple-continuous-skolem-en.pdf) · [LaTeX source](2026-12-simple-continuous-skolem/)

### Effective Separation on Mixed Exponential Orbits: Skolem Problems, Positivity, and Semialgebraic Reachability with a Shared Clock
- **Authors** — Kun He and Wenjie Jian
- **Problem** — One linear system updates at integer times while another evolves continuously. When does their joint state reach a semialgebraic target?
- **Main result** — For diagonalizable systems with real algebraic data, the paper gives an unconditional algorithm to decide whether every sufficiently late interval of some fixed length contains a visit. When this holds, the algorithm computes a waiting bound.
- **Arithmetic input** — Using the finite-precision comparison theorem in OpenAI's preprint *Effective Zilber–Pink for Mixed Shimura Varieties*, the authors also decide whether the target is ever reached and compute a cutoff when visit times are bounded. The same separation estimate yields algorithms for the discrete Skolem problem, Positivity for simple recurrences, and the simple continuous Skolem problem. Arithmetic Input 14.3 specifies the dependency.
- **AI disclosure and draft status** — GPT-6.3 Astra produced the core mathematical arguments. The manuscript is a research draft and has not been formally verified.
- **Files** — [PDF, 63 pages](2026-12-mixed-exponential-orbits/mixed-exponential-orbits-en.pdf) · [LaTeX source](2026-12-mixed-exponential-orbits/)

### A Quantitative Strengthening of Schanuel's Conjecture
- **Authors** — Kun He and Wenjie Jian
- **Problem** — If several polynomial equations hold approximately on an exponential graph, can a single small change to the arguments make all of them exact?
- **Main result** — Under the arithmetic assumptions below, the paper gives a simultaneous correction that leaves discrete algebraic powers and multiplicative shifts fixed. When sufficiently many projections satisfy approximate equations, it bounds the total logarithmic length of independent integer relations at the corrected point, independently of the requested precision.
- **Consequences** — Section 1.5 derives Schanuel's inequality, a quantitative estimate for exponential towers, an algorithm for computing all zeros of an integer linear recurrence, and polynomial-time feasibility for densely encoded sign conditions on the real exponential graph over a unit box of fixed dimension.
- **Arithmetic input** — The results rely on the finite-precision comparison theorem and supporting results in OpenAI's preprint *Effective Zilber–Pink for Mixed Shimura Varieties*. External Inputs 2.5 and 2.6 specify the assumptions.
- **AI disclosure and draft status** — GPT-6.3 Astra produced the core proof of the main theorem. The manuscript is a research draft and has not been formally verified.
- **Files** — [PDF, 75 pages](2026-12-quantitative-schanuel/quantitative-schanuel-en.pdf) · [LaTeX source](2026-12-quantitative-schanuel/)
