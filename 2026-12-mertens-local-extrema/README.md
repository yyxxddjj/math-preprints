# Extreme values of the normalized Mertens function on logarithmic intervals

**Kun He** · Renmin University of China · [hekun2023@ruc.edu.cn](mailto:hekun2023@ruc.edu.cn)

**Wenjie Jian** · Beijing Institute of Technology · [1120233310@bit.edu.cn](mailto:1120233310@bit.edu.cn)

[English preprint · 12 pages](2026-12-mertens-local-extrema-en.pdf) · [Source ZIP](2026-12-mertens-local-extrema-en-source.zip) · [Main TeX file](main.tex) · [Sections](sections/) · [Bibliography](refs.bib) · [Proof checks](VERIFICATION.md)

First posted 29 December 2026.

## How long can a gap between large values be?

Write $M(x)=\sum_{n\le x}\mu(n)$ and $f(n)=M(n)/\sqrt n$. Fix any $c>0$. [Theorem 1.1](sections/introduction.tex) gives

$$
\lim_{Y\to\infty}\max_{Y\le n\le cY\log Y} f(n)=\limsup_{n\to\infty}f(n),
\qquad
\lim_{Y\to\infty}\min_{Y\le n\le cY\log Y} f(n)=\liminf_{n\to\infty}f(n).
$$

Here $Y$ is real, $n$ is integral and the limits can be infinite. Every level strictly below the upper limit is exceeded in every sufficiently late interval of this form. Each such interval also contains a value below any fixed level strictly above the lower limit. The starting point may depend on the levels and on $c$.

For instance, the [global bounds of Odlyzko and te Riele, p. 139](https://ir.cwi.nl/pub/1823/1823D.pdf#page=2) give integers with $f(n)>1.06$ and $f(n)<-1.009$ in each such interval. The paper determines neither the magnitudes of the limiting extremes nor a numerical starting point.

## Proof

[Section 2](sections/localization.tex) reduces the result to two estimates for positive averages. [Section 3](sections/theta.tex) isolates a conjugate pair of zeros, keeping its multiplicity. If all nontrivial zeros are simple and on the critical line, [Section 5](sections/recovery.tex) recovers a strict crossing by a finite weighted sum. Its large values recur with bounded gaps on the logarithmic axis.

The key step in [Section 4](sections/interpolation.tex) is to realize that sum by an average with doubly exponential tails. After truncation, two translates of the theta kernel restore positivity. Their total mass tends to zero and their transforms vanish at the selected zeros.

[Section 6](sections/shorter.tex) gives two refinements. A finite one-sided limiting extreme can be approached on that side in $[Y,Yw(Y)]$ for every $w(Y)\to\infty$. Corollary 6.2 uses two additional preprint results to obtain both limits in $[Y,Yw(Y)\sqrt{\log Y/\log\log Y}]$. The [verification note](VERIFICATION.md) identifies these inputs and the scope of the checks.

OpenAI's Codex assisted with mathematical development, reference checks, writing and separate reviews. This is a preprint without external peer review or a formal verification of the complete proof.

## Building the paper

The source ZIP contains the main file, the six section files and the BibTeX database. With a standard TeX Live installation, run the following command in the extracted directory.

~~~sh
latexmk -pdf -interaction=nonstopmode -halt-on-error main.tex
~~~

The output is named `main.pdf`.
