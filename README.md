# Math Preprints

Research manuscripts in combinatorics, probability, algorithms, and theoretical computer science by **Wenjie Jian**.

> **Verification & methodology note:** Manuscripts in this repository were developed with an AI-assisted structured proving workflow and independently checked at the lemma/node level prior to manuscript drafting. Please check individual papers and report any issues or comments via GitHub Issues.

## Quantitative Exponential Geometry

**Kun He and Wenjie Jian** · [QEG I · Foundations (PDF)](2026-12-quantitative-schanuel/quantitative-schanuel-en.pdf) · [QEG II · Exact computation (PDF)](2026-12-quantitative-exponential-geometry/quantitative-exponential-geometry-en.pdf) · [QEG II sources](2026-12-quantitative-exponential-geometry/)

**Expanded 15 December 2026.** [Open problems and proposed answers](#1-open-problems-with-proposed-first-solutions-via-qeg) · [Related unconditional results](#related-answers-independent-of-lifting) · [Classical problems revisited](#2-alternative-qeg-proofs-and-algorithms-for-major-classical-problems)

The [three-page problem index](2026-12-quantitative-exponential-geometry/sections/questions.tex) follows the abstract in QEG II (pp. ii–iv). Page iii links the new results on unit equations, power predicates, repeated visits and root order to their proofs.

When many polynomial equations on an exponential graph are nearly satisfied, can one small change make them all exact? QEG I gives conditions for such a change. QEG II uses it to decide signs, count real roots and study when dynamical systems reach a target.

> **Status.** These are research preprints. The results using lifting retain the arithmetic hypotheses stated in the papers. The lifting estimates rely on [QEG I, External Inputs 2.5–2.6](2026-12-quantitative-schanuel/sections/sec02_prelim.tex#L146-L193) from OpenAI's [*Effective Zilber–Pink for Mixed Shimura Varieties*](https://github.com/openai/math/blob/0a7d702ba75db81ba09de7600adeefcd637588c1/preprints/Effective-Zilber-Pink-for-mixed-Shimura-varieties-December-11-2026/paper.pdf). We rank each list by mathematical scope and the reach of the result.

### 1. Open problems with proposed first solutions via QEG

These eight entries are proposed first solutions in the stated regimes to the best of our knowledge. They retain the arithmetic assumptions of the linked theorems. Related questions that follow from the same theorem share a row. The links go to the original questions and to the exact statements in QEG II.

| Rank | Question in the literature | Answer in QEG II |
|---|---|---|
| 1 | **Three power predicates in Presburger arithmetic** · [Nieuwveld, p. 15](https://arxiv.org/pdf/2608.24410#page=15) | Decide existential sentences with addition, order and membership in the powers of 2, 3 and 5. This holds for any three integer bases greater than one. Longer lists may be multiplicatively independent or have rank at most two. [Theorem 35.1](2026-12-quantitative-exponential-geometry/sections/several-powers.tex#L18) |
| 2 | **Counting real roots of a tetranomial** · [Koiran, §5, Q2](https://arxiv.org/pdf/1709.03294v3#page=13) | Count distinct real roots and total multiplicity in deterministic polynomial time for every fixed term bound. This also decides [four-term real feasibility, Bihan–Rojas–Stella, §1.2](https://arxiv.org/pdf/0901.4400v2#page=3). [Theorem 6.1](2026-12-quantitative-exponential-geometry/sections/sparse.tex#L39-L52) · [Direct four-term argument](2026-12-quantitative-exponential-geometry/sections/sparse.tex#L625) |
| 3 | **Multiple reachability with two growth rates and a rotation** · [Goel, Question 8.1(2)](https://hexagonmath.org/pdf/2612.00955v1#page=26) | Decide whether one starting point can visit an ordered list of targets under a diagonalizable real algebraic matrix of modulus rank at most two. The number of visits is arbitrary. [Theorem 36.1](2026-12-quantitative-exponential-geometry/sections/returns.tex#L31) |
| 4 | **Matrix powering positivity (PosMatPow)** · [Galby, Ouaknine & Worrell, p. 330](https://drops.dagstuhl.de/storage/00lipics/lipics-vol030-stacs2015/LIPIcs.STACS.2015.329/LIPIcs.STACS.2015.329.pdf#page=2) | Decide $f(M^n)\ge 0$ in polynomial time in every fixed dimension. The integer matrix, linear functional and exponent are all binary inputs. [Theorem 5.2](2026-12-quantitative-exponential-geometry/sections/digits.tex#L89-L106) |
| 5 | **The sign of the A-discriminant of a tetranomial** · [Bihan, Rojas & Stella, §1.2](https://arxiv.org/pdf/0901.4400v2#page=3) | Determine the sign of the toric discriminant in polynomial time at every fixed sparsity. The test for zero handles nonreal multiple roots and needs no lifting assumption. [Theorem 10.2](2026-12-quantitative-exponential-geometry/sections/discriminants.tex#L41) · [Four-term test](2026-12-quantitative-exponential-geometry/sections/discriminants.tex#L255) |
| 6 | **The sign of a trinomial at a rational point** · [Koiran, §5, Q1](https://arxiv.org/pdf/1709.03294v3#page=13) | Compute the exact sign in polynomial time for every rational argument and every fixed term bound. This covers the [four-term case discussed by Boniface, Deng & Rojas, §1.2](https://arxiv.org/pdf/2202.06115v2#page=4). [Theorem 6.4](2026-12-quantitative-exponential-geometry/sections/sparse.tex#L226) |
| 7 | **Positivity with real algebraic input** · [Ouaknine & Worrell, §5](https://www.cs.ox.ac.uk/people/james.worrell/simple-eff.pdf#page=27) | For simple recurrences of each fixed order, nonnegativity at every index is in coNP. Decide eventual nonnegativity in polynomial time and return a threshold when it holds. Both conclusions extend to strict positivity. [Theorem 19.7](2026-12-quantitative-exponential-geometry/sections/algebraic-positivity.tex#L12) |
| 8 | **Digit length of a recurrence term** · [Hirvensalo, Karhumäki & Rabinovich, Problem 24](https://www.math.tau.ac.il/~rabinoa/pub/power-algebraic.pdf#page=21) | Compute $\lfloor\log_b u_n\rfloor$ for $u_n>0$ in polynomial time. The integer recurrence and radix may vary at each fixed order bound. [Theorem 5.2](2026-12-quantitative-exponential-geometry/sections/digits.tex#L89-L106) also gives leading digits. Problem 25 on the middle digit remains separate. |

**Scope.** The sparse algorithms use [affine lifting](2026-12-quantitative-exponential-geometry/sections/input.tex#L76-L91). The general counting algorithm uses finite tables depending only on the term bound and gives no procedure to generate them from that bound. Previous guarantees include [probability-one counting](https://arxiv.org/pdf/1101.2642#page=2) and [sign evaluation outside the ill-conditioned case](https://arxiv.org/pdf/2202.06115v2#page=3). The recurrence algorithms use [separation at fixed algebraic arguments](2026-12-quantitative-exponential-geometry/sections/input.tex#L162-L173). The all-index result also uses [discrete lifting](2026-12-quantitative-exponential-geometry/sections/input.tex#L94-L118).

#### Further consequences in the expanded paper

- **Unit equations and lattices.** [Theorem 33.1](2026-12-quantitative-exponential-geometry/sections/unit-equations.tex#L20) bounds the exponent values in a normalized minimal zero sum polynomially in degree and logarithmic height for fixed term and generator counts, with generators independent modulo torsion. [Theorem 34.1](2026-12-quantitative-exponential-geometry/sections/affine-lattices.tex#L12) outputs finite unions of affine lattices in polynomial time for a fixed number of products and bases, including [several matrix clocks](2026-12-quantitative-exponential-geometry/sections/affine-lattices.tex#L235).
- **Common zeros in positive characteristic.** For effectively presented modules annihilated by a given positive integer, [Corollary 35.9](2026-12-quantitative-exponential-geometry/sections/several-powers.tex#L532) combines the independent-base case with [Dong–Shafrir, Theorems 1.3 and 1.6](https://arxiv.org/pdf/2609.03127v1#page=4). There is no two-prime restriction on the annihilator.
- **Real roots across several equations.** With a fixed term bound per polynomial, [Theorem 10.6](2026-12-quantitative-exponential-geometry/sections/ordered-roots.tex#L68) gives all signs and coincidences in order. The algorithm compares [rational powers of positive roots](2026-12-quantitative-exponential-geometry/sections/ordered-roots.tex#L137) and counts [common real roots by multiplicity](2026-12-quantitative-exponential-geometry/sections/ordered-roots.tex#L165).
- **Limits of the visit theorem.** For the separate matrix diag(2,3,5) in [Goel, Question 8.1(1)](https://hexagonmath.org/pdf/2612.00955v1#page=26), the argument covers two, three and four visits. The proof leaves the arbitrary-visit case open. The three exponents in a single visit share one time index.

#### Related answers independent of lifting

- **Infinite visits from one point.** [Theorem 37.1](2026-12-quantitative-exponential-geometry/sections/returns.tex#L407) answers [Goel, Question 8.1(3)](https://hexagonmath.org/pdf/2612.00955v1#page=26) and computes the closure of all successful initial points for diagonalizable real algebraic matrices. The additional [uniform cutoff with a margin](2026-12-quantitative-exponential-geometry/sections/returns.tex#L692) uses discrete lifting.
- **The cost of an explicit Newton starting point.** [Proposition 10.10](2026-12-quantitative-exponential-geometry/sections/ordered-roots.tex#L283) gives an unconditional output obstruction for four terms. Under affine lifting, [Theorem 10.9](2026-12-quantitative-exponential-geometry/sections/ordered-roots.tex#L208) produces rational Smale starting points for trinomials with nonzero constant term.
- **Integer powers of a fixed positive algebraic base.** [Theorem 18.1](2026-12-quantitative-exponential-geometry/sections/predicate.tex#L14-L27) settles this case of [Gallego-Hernández & Mansutti's complexity question, §8](https://lmcs.episciences.org/20143/pdf#page=52). The resulting existential theory is polynomial-time equivalent to the existential theory of the reals.
- **Bounded zeros, MFCS 2026, Open Problem 1.** [Theorem 32.1](2026-12-quantitative-exponential-geometry/sections/presentations.tex#L28) constructs a computable discrete real field with a fixed presentation over which zero detection on $[0,1]$ is undecidable at order two. Order one is decidable.
- **Nonnegativity on the half-line, MFCS 2026, Open Problem 2.** Over the same presented field the problem is decidable through order two and undecidable at order three, even for a fixed differential equation. [Theorem 32.1](2026-12-quantitative-exponential-geometry/sections/presentations.tex#L28) answers both [questions of Collins, Hanzon & Neumann, §5](https://doi.org/10.4230/LIPIcs.MFCS.2026.65).

Both MFCS answers concern a field with infinitely many independent generators. [Theorem 32.2](2026-12-quantitative-exponential-geometry/sections/presentations.tex#L134) separates the effect of changing the presentation from that of deciding bounded zeros in a standard presentation. Under the compact-box theorem of QEG I, the degrees obtained on this one field are exactly the computably enumerable Turing degrees.


### 2. Alternative QEG proofs and algorithms for major classical problems

These results recover or extend existing arguments. The links in the middle column give other treatments, including contemporaneous preprints. Several routes share upstream arithmetic inputs.

| Rank | Classical problem and other work | QEG route |
|---|---|---|
| 1 | **Schanuel's conjecture** · [OpenAI, Theorem 1.1](https://github.com/openai/math/blob/0a7d702ba75db81ba09de7600adeefcd637588c1/preprints/Schanuels-conjecture-December-11-2026/build/main.tex#L155) | A bound independent of precision leaves only finitely many possible integer relations. Passing to a limit yields the complex transcendence-degree inequality. [I, Corollary 1.10](2026-12-quantitative-schanuel/sections/consequences.tex#L20-L44) |
| 2 | **Skolem's problem and effective Skolem–Mahler–Lech** · [OurGoldbachProofs](https://github.com/OurGoldbachProofs/general-skolem-decidability/blob/84394d001887e96981db3c21e7f17722d67af652/paper/main.tex) | Compute the full zero set of an integer linear recurrence of any order, including repeated roots. [I, Corollary 1.12](2026-12-quantitative-schanuel/sections/consequences.tex#L79-L96) gives decidability and [II, Theorem 19.3](2026-12-quantitative-exponential-geometry/sections/discrete.tex#L98) gives polynomial time in fixed order. |
| 3 | **Tarski's real exponential field problem** · [Macintyre–Wilkie reduction](https://github.com/openai/math/blob/0a7d702ba75db81ba09de7600adeefcd637588c1/preprints/Schanuels-conjecture-December-11-2026/build/main.tex#L343-L363) | Apply the reduction to the real case of [I, Corollary 1.10](2026-12-quantitative-schanuel/sections/consequences.tex#L20). The polynomial bound in [II, Theorem 16.1](2026-12-quantitative-exponential-geometry/sections/real.tex#L1015) concerns a unit box with a fixed total number of variables. |
| 4 | **Four exponentials and algebraic independence of logarithms** · [OpenAI, Corollary 1.3](https://github.com/openai/math/blob/0a7d702ba75db81ba09de7600adeefcd637588c1/preprints/Schanuels-conjecture-December-11-2026/build/main.tex#L281) | Apply Schanuel's inequality to logarithms of algebraic numbers, then use the determinant identity for four products. [II, §3.4](2026-12-quantitative-exponential-geometry/sections/input.tex#L245-L273) |
| 5 | **Positivity for simple linear recurrences** · [Earlier positivity manuscript](2026-12-simple-lrs-positivity/) | Decide nonnegativity at every index for simple integer recurrences of any order. In fixed order, compute an eventual nonnegativity threshold when one exists. [II, Corollary 19.5 and discussion](2026-12-quantitative-exponential-geometry/sections/discrete.tex#L198-L222) |
| 6 | **Simple continuous Skolem and semialgebraic reachability** · [Mixed exponential orbits](2026-12-mixed-exponential-orbits/) | For diagonalizable real algebraic systems, decide whether visits occur and whether they occur arbitrarily late. Continuous time and integer samples have different dimension thresholds. [II, Theorem 20.1](2026-12-quantitative-exponential-geometry/sections/continuous.tex#L38-L56) |
| 7 | **Independence of five classical constants** · [OpenAI, Corollary 1.2](https://github.com/openai/math/blob/0a7d702ba75db81ba09de7600adeefcd637588c1/preprints/Schanuels-conjecture-December-11-2026/build/main.tex#L227) | Prove joint algebraic independence of $e,\pi,\log\pi,e^\pi,\pi^e$ with specified Lambert values and exponential cycles, with a quantitative lower bound. [II, Theorem 11.1](2026-12-quantitative-exponential-geometry/sections/constants.tex#L10-L36) |
| 8 | **Pellarin's question on exponential fixed points** · [Waldschmidt, slide 10](https://webusers.imj-prg.fr/~michel.waldschmidt/articles/pdf/VariationsSchanuel.pdf#page=10) | The known consequence of Schanuel for distinct fixed points extends to finite unions of complete periodic orbits. [II, Theorem 11.1](2026-12-quantitative-exponential-geometry/sections/constants.tex#L10-L45) |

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
| 2026-12 | **Quantitative Exponential Geometry and Exact Computation** | Computational Algebra / Transcendence Theory | [PDF](2026-12-quantitative-exponential-geometry/quantitative-exponential-geometry-en.pdf) · [TeX](2026-12-quantitative-exponential-geometry/main.tex) · [ZIP](2026-12-quantitative-exponential-geometry/QEG-II-source.zip) |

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

### Quantitative Exponential Geometry and Exact Computation
- **Authors** — Kun He and Wenjie Jian
- **Question** — Can one count real roots when writing down a rational separator between two of them can require exponentially many bits?
- **Main result** — Under Assumption 3.2, for every fixed term bound there is a deterministic polynomial-time algorithm for counting the real roots of a nonzero sparse integer polynomial in a rational interval. It gives the multiplicity distribution and correctly rounds a root specified by rank. The proof counts roots within a cluster using symmetric functions.
- **New applications in Parts IX and X** — Sections 33–35 derive exponent bounds for unit equations, compute affine lattices of solutions and decide the three-power-predicate problem. Sections 36–37 study ordered visits and infinitely many visits from a single initial point. The [problem index](#quantitative-exponential-geometry) gives the hypotheses and links to individual results.
- **Arithmetic inputs** — Section 3 identifies the lifting hypotheses and their dependence on the first paper. Theorem 17.1, the algebraic-base case of Theorem 18.1, Theorem 32.1 and Theorem 37.1 require no lifting.
- **AI disclosure and draft status** — GPT-6.3 Astra produced the core proof of the main theorem. We used AI tools to check intermediate claims and to draft and revise the manuscript. This research draft has not been formally verified.
- **Files** — [PDF, 197 pages](2026-12-quantitative-exponential-geometry/quantitative-exponential-geometry-en.pdf) · [LaTeX source](2026-12-quantitative-exponential-geometry/) · [Download source ZIP](2026-12-quantitative-exponential-geometry/QEG-II-source.zip)
