# A005148: zero-index obstruction for a compact-measure Mellin route

November 12, 2026. Methodology 2, scoring 2. **No full-index continuation established; F(i) = null.** This is a provisional score-2 normalization follow-up, not a ranked theorem lead or manuscript candidate. No novelty is claimed.

## Exact structural foothold

The actual OEIS offset is 0, with a(0)=0 and a(1)=1. The pinned official export attributes the binomial convolution to Shanks and Beukers:

\[
\sum_{k=0}^n {2(n-k)\choose n-k}^{3}a(k)
=\frac1{24}{2n\choose n}\left(16^n-{2n\choose n}^{2}\right).
\]

Let A(x)=sum a(n)x^n and H(y)={}_2F_1(1/4,1/4;1;y). Summing this convolution, then applying the Pochhammer definition and [Clausen's identity](https://dlmf.nist.gov/16.12.E2), gives the exact germ

\[
A(x)=\frac1{24}\left(\frac{(1-64x)^{-1/2}}{H(64x)^2}-1\right).
\]

The coefficient identity is structural; exact exported terms were also checked independently. This is a generating-variable identity, not a continuation in n. Near zero use the square-root branch taking value 1 at zero and the hypergeometric germ H(0)=1. Along the negative real axis the square root is positive and H is positive by Euler's integral, so this continuation has no denominator zeros there. No global zero-free domain is asserted.

The other source formula, (1/24)[x^n] product(1+x^(2k-1))^(24n), must be restricted to n>=1: at n=0 it gives 1/24 rather than the required zero. The subtraction in A(x) preserves the true constant term.

## Restricted-class proposition and proof

There is no function of the form

\[
F(z)=\int_{[0,R]}t^z\,d\mu(t),\qquad \Re z>0,
\]

where R is finite, mu is a finite signed Borel measure, and F extends analytically through zero while matching **every** a(n), n>=0. Here t^z uses the real logarithm for t>0 and is defined as zero at t=0 when Re z>0.

Write M=mu([0,R]). Positive integer moments force its Stieltjes transform to equal M+A(x), initially near zero and then along the negative real axis. [Euler's integral](https://dlmf.nist.gov/15.6.E1) gives, for u>2,

\[
H(-u)=\frac1{\Gamma(1/4)\Gamma(3/4)}
\int_0^1 v^{-3/4}(1-v)^{-1/4}(1+uv)^{-1/4}\,dv
\ge c\,u^{-1/4}\log(u/2),
\]

for a fixed c>0: restrict the integral to [1/u,1/2] and use 1+uv<=2uv. Therefore (1+u)^(-1/2)/H(-u)^2 tends to zero, and A(-s) tends to -1/24 as s tends to infinity.

Dominated convergence for finite signed measures now forces mu({0})=M-1/24. A second application, as real z decreases to zero, gives F(z) -> mu((0,R])=1/24, contrary to continuity and F(0)=a(0)=0. If the ordinary zeroth moment is also required to be a(0), the forced atom at zero is -1/24. The argument does not assume or establish existence of a representing measure.

This excludes only the stated Mellin class. Generalized distributions, noncompact/nonfinite measures, other kernels and other analytic constructions are not excluded. No tail-only H(i) was calculated or promoted to F(i).

## Preceding work and actual search depth

[Newman–Shanks, with Zagier's appendix](https://people.mpim-bonn.mpg.de/zagier/files/doi/10.1090/S0025-5718-1984-0725996-9/fulltext.pdf), Math. Comp. 42 (1984), 199–217, already develops the modular structure, congruences and asymptotics. The introduction, growth discussion and relevant appendix sections were inspected, not every proof. The AMS PDF timed out; this author-hosted copy worked. Beukers's private letter and the Borwein book were not accessed.

[Brent, arXiv:2212.12515](https://arxiv.org/abs/2212.12515), connects these numbers to modular-form constant terms. Its abstract was inspected; this is not evidence of coefficient-index continuation. Searches covered the accession, Newman–Shanks/Beukers family, hypergeometric and Mellin formulations, and author/reference trails. This is not an exhaustive novelty review.

## Next bounded test and publication limit

Determine whether the hypergeometric germ admits a finite signed Stieltjes measure, using its cut discontinuity and zero structure. The proposition already shows that such a measure alone cannot produce a full-index analytic Mellin continuation. A different intrinsic prescription must recover a(0)=0 and all positive integers, have a defined admissible class and a selection theorem, and yield a substantive result beyond a routine rewrite. Any potential novelty would require a specialist comparison; the endpoint-limit argument alone is not proposed as a journal paper. No submission recommendation or policy clearance is claimed.
