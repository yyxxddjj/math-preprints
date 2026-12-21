# Effective Strong Bombieri–Lang and Integral Points on Surfaces

**Kun He** · Renmin University of China · [hekun2023@ruc.edu.cn](mailto:hekun2023@ruc.edu.cn)

**Wenjie Jian** · Beijing Institute of Technology · [1120233310@bit.edu.cn](mailto:1120233310@bit.edu.cn)

[English preprint](effective-arithmetic-lang-en.pdf) · [Main source](main.tex) · [Sections](sections/) · [Bibliography](refs.bib)

## The arithmetic problem

A height inequality may discard subvarieties that still contain points we want to find. The intrinsic Lang exceptional locus of a projective pair consists of its boundary and all positive-dimensional geometric subvarieties that fail to be of log general type relative to that boundary. Our first problem is to list the points on its complement. On surfaces we also ask for the solutions inside the discarded set.

## Results and references

The paper uses the following results. We have not independently verified the proofs of the cited preprints.

* **(V)** is the effective truncated height inequality with a computable exceptional set and constant in [OpenAI, *Vojta’s conjecture and strong Bombieri–Lang*, Theorem A](https://raw.githubusercontent.com/openai/math/25d68c071b4859f800ddbe07a3d51f37830104d2/preprints/Vojtas-conjecture-and-strong-Bombieri-Lang-December-11-2026/paper.pdf#page=2).
* **(G)** is the geometric algorithm, including base change and, for a pair of log general type with a given ample bundle, a positive coefficient for marked maps, in [He and Jian, *Computing the Geometric Lang Exceptional Locus*, Theorem 1.1](https://raw.githubusercontent.com/yyxxddjj/math-preprints/c0f74282bab597f70b80b94dedcd06d6c263f617/2026-12-geometric-lang-locus/geometric-lang-locus-en.pdf#page=2). Section 1 derives the model comparison required by that algorithm from [OpenAI, *Log abundance in characteristic zero*, Theorem 11.1 and Lemma 2.2](https://raw.githubusercontent.com/openai/math/25d68c071b4859f800ddbe07a3d51f37830104d2/preprints/Log-abundance-in-characteristic-zero-September-24-2026/paper.pdf).
* **(S)** is finiteness of the Tate–Shafarevich groups of the elliptic curves needed for complete genus-one branches. This is a special case of [OpenAI, *Finiteness of Tate–Shafarevich groups of abelian varieties over number fields*, Theorem 1.1](https://raw.githubusercontent.com/openai/math/25d68c071b4859f800ddbe07a3d51f37830104d2/preprints/Finiteness-of-Tate-Shafarevich-groups-of-abelian-varieties-over-number-fields-December-19-2026/paper.pdf#page=1).

**[Theorems 1.1 and 1.2](sections/intro.tex)** use (V) and (G). We compute the [height constant](sections/heights.tex) on the intrinsic open for bounded relative degree and any rational slope promised below the geometric threshold. For each specified finitely generated field of characteristic zero we list the rational points there when the boundary is empty. For an integral model we list the qualifying sections over the entire specified finitely generated domain. [One closed fibre](sections/recovery.tex) yields a list of possible values. Linear algebra recovers the lifts, and recursion in smaller dimension recovers the part missed by that fibre.

**[Theorem 1.3](sections/intro.tex)** uses (V) and only where needed (S). It gives [finite descriptions](sections/curves.tex), Zariski closures and [growth orders](sections/count.tex) for all solutions over a number field on surfaces of log general type and on smooth geometrically nonspecial surfaces. We treat sections of the given model and, for projective targets, unrestricted rational points. The affine case uses (V) alone. For an infinite set the algorithm computes the exact rational exponents $a,b$ for which the count up to multiplicative height $T$ is bounded above and below by positive constant multiples of $T^a(\log T)^b$ for large $T$.

**[Theorem 8.1](sections/special.tex)** decides geometric Campana specialness and weak specialness of smooth quasi-projective surfaces independently of these inputs. Minimum and gcd multiplicities serve different purposes. [Proposition 9.1](sections/orbifold.tex) uses (V) on a curve to compute a finite set of fibres for the nonspecial case below log general type.

**[Theorem 10.1](sections/affine.tex)** uses (V) and (G) for the uniform exceptional set in log general type. In the reverse direction a fixed degree bound and fixed set of allowed places suffice to defeat each proposed exceptional set, independently of those inputs. The witnessing extension can depend on the proposed set. **[Theorem 11.1](sections/density.tex)** proves potential density using classical results in log Kodaira dimension zero for affine surfaces and in negative log Kodaira dimension for special smooth affine surfaces. We leave open the general positive direction for special smooth affine surfaces of log Kodaira dimension one.

The algorithms establish termination. We give no practical running time guarantee or general implementation.

## Use of AI

OpenAI’s Codex assisted with proof development, literature checks, writing and revision. Separate AI reviews covered individual sections and the assembled manuscript. The manuscript has not undergone journal peer review or formal verification.

## Build

With a standard TeX Live installation, run the following command from this directory.

```sh
latexmk -pdf -jobname=effective-arithmetic-lang-en main.tex
```

All figures are typeset from source. The build requires no network access.
