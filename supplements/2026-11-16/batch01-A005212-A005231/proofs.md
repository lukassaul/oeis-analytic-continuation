# Structural audit, 2026-11-16

This is a supplemental audit of A005212–A005231, methodology 2 and scoring policy 2. The full master and November 7/8/9 recovery records remain unreconciled. All statements about counts concern this batch only. The raw official definitions, formulas, offsets, comments and references are pinned in `sources/`, with checksums. `review.py` reproduces integer checks and numerical illustrations. Exact finite checks support implementation; the all-index arguments below establish the two continuations. No new theorem lead or manuscript candidate is proposed.

## A005212: odd factorials

The actual offset is 0 and the sequence begins 0,1,0,6. Put

\[
 F(z)=\frac{\Gamma(z+1)}2(1-\cos\pi z).
\]

This is meromorphic on C and holomorphic on Re z > -1. Gamma and cosine have their standard single-valued meanings. At every integer n >= 0, Gamma(n+1)=n! and cos(pi n)=(-1)^n, proving the defining sequence exactly, including a(0)=0. In particular

\[
 F(i)=\tfrac12\Gamma(1+i)(1-\cosh\pi)
 \simeq -2.63747934359363+0.820610670711430i.
\]

The displayed EGF in the pinned entry, -log(cos(arcsin x)), has germ -log(1-x^2)/2. It has even coefficients (2m-1)! under EGF normalization; it is an antiderivative of the correct EGF x/(1-x^2). We use the definition and verified terms rather than applying the shifted EGF directly.

**Selection qualification.** Only in the fixed space Gamma(z+1) times span{1,cos(pi z)}, values at 0 and 1 force coefficients c0+c1=0 and c0-c1=1. This selects the formula in that space. It is not uniqueness among all meromorphic functions, nor an intrinsic uniqueness theorem derived from factorial values alone. DLMF 5.2 supplies the standard Gamma properties; this is a routine construction, provisional interest 1/5. No exact publication of this particular index formula was verified in the bounded search.

## A005213: a central-trinomial parity transform

The actual offset is 0 with a(0)=1. The pinned entry gives, with central trinomial numbers t_m,

\[
 a(2m)=t_m,\qquad a(2m+1)=(t_{m+1}-t_m)/2,
 \qquad t_m=[x^0](1+x+x^{-1})^m.
\]

For complex s define

\[
 T(s)=\frac1\pi\int_0^\pi (1+2\cos\theta)^s\,d\theta.
\]

For positive bases use the real logarithm; for negative bases fix log|t|+i*pi. The isolated zero at theta=2*pi/3 has measure zero and is interpreted by the improper integral. It is a simple zero, so the integral and its differentiated integrals converge locally uniformly for Re s > -1. This proves holomorphy there. For integers m >= 0, expand (1+e^{i theta}+e^{-i theta})^m and integrate its cosine terms; the constant term is t_m. Equivalently t_m is the finite sum over k of binom(m,2k) binom(2k,k). Thus T(m)=t_m exactly.

Set

\[
 F(z)=\frac{1+\cos\pi z}{2}T(z/2)
 +\frac{1-\cos\pi z}{4}
   \left[T((z+1)/2)-T((z-1)/2)\right].
\]

Every seed argument has real part greater than -1 when Re z > -1. The formula is holomorphic in that half-plane, including i and all required integers. At even indices only the first term survives; at odd indices the second term gives the stated half-difference. At 0 the inactive T(-1/2) term is finite, so there is no zero-times-pole assumption. This proves the full sequence. With precisely the chosen logarithms,

\[
 F(i)\simeq 3.16688909723454-0.531392763599932i.
\]

Both numerical F(i) values are uncertified quadrature/special-function evaluations at 65-digit working precision, not proofs or interval error bounds. The exact formulas define F(i).

**Selection qualification.** Push uniform theta measure forward by t=1+2cos(theta). This is a positive probability measure on [-1,3], and its Mellin seed uses the fixed upper logarithm for negative t. Consider only functions obtained by the displayed parity prescription from a finite positive measure on this fixed interval whose seed is holomorphic for Re s > -1 (in particular no atom at zero). If two such functions agree with the integer sequence, their values at z=2m force equal moments of every order m >= 0 of their measures. Polynomial density in continuous functions on a compact interval implies equal measures. Consequently their seeds and prescribed functions agree. This selects the function only in that explicit transform/prescription class. It does not single out the logarithm branch or exclude other analytic constructions. Routine catalogue contribution, provisional interest 1/5; no journal recommendation.

The entry references Hanlon, *Counting interval graphs*, Trans. AMS 272 (1982), 383–426, DOI 10.1090/S0002-9947-1982-0662044-8. The indexed abstract and entry formulas were examined; the official full PDF returned 403. No claim is made that Hanlon publishes this complex-index formula. Known graph enumeration and absent index-formula hits do not establish novelty.

## Knight paths A005220–A005223

These four entries retain `no_continuation_found`, F_i=null and provisional investigation status. Their algebraic generating functions are useful structural information, not index continuations.

Let A(x) count nonnegative paths from (0,0) back to height 0 with steps (1,+/-2),(2,+/-1), sized by horizontal coordinate. Let B(x) count the same paths ending at height 1. The empty path contributes A(0)=1; B(0)=0. Exact dynamic programming by coordinate and height independently verifies the full exported prefixes for A005220 and A005221. A coordinate horizon N never needs height above 2N, so the finite implementation's height cutoff suffices.

Baril–Ramirez, author PDF *Knights paths towards Catalan numbers*, dated January 31, 2023, sections 1–2, distinguishes horizontal size from number of steps and identifies the A005221 coefficients as paths ending at height 1. Its formulas and OEIS give

\[
 B=x^2 A^2/(1-xA),\qquad
 C=A+x^2AB+xB^2=A+x^4A^3/(1-xA)^2,\qquad
 P=1-1/A.
\]

C is the pinned GF for A005222; P is the primitive excursion GF for A005223. The equality for C follows by substituting B and using a common denominator. First-return concatenation gives A=1/(1-P). The script checks these formal identities on the exported coefficients and checks the stated quartic relation for A through degree 40. It does not infer an unverified endpoint interpretation for C. The primary paper also studies zigzag restrictions elsewhere; those restricted families must not replace the unrestricted knight paths here.

**Four restricted obstructions.** Suppose the integer values are moments of a finite positive measure on [0,infinity), with the zeroth moment interpreted as total mass when present. For A005220 and A005222, a(1)=0 and a(2)=1. A zero first moment forces such a measure to be supported at 0, making its second moment 0, a contradiction. For A005221 and A005223, a(0)=0 and a(2)=1. Zero total mass forces the positive measure to vanish, again a contradiction. These arguments exclude only this finite-positive-measure Mellin class. They do not exclude signed measures, measures with negative support, nonmoment analytic functions, or general continuations. They do not establish novel research problems by themselves.

Primary trail: Labelle–Yeh, *Dyck paths of knight moves*, Discrete Applied Math. 24 (1989), 213–221; primary publisher abstract and Baril–Ramirez author PDF sections were read. This bounded comparison is not a specialist novelty audit.

## Remaining screens and exact checks

- **A005214:** sorted union of positive squares and triangular numbers, with coincidences merged once. A finite prefix is proved complete by generating more than enough members of each monotone family. Polynomial continuation of each member family does not continue the index of the merged ordered list.
- **A005215, A005216, A005219:** labelled interval graphs, identity interval graphs, and identity unit interval graphs remain distinct. Actual offsets and source reference trails were inspected, but independent isomorphism enumeration and complex-size formulas were not established. No exported comparisons are claimed for these entries.
- **A005217:** the connected GF psi=(1+2x)/(4 sqrt(1-4x^2))-sqrt(1-4x)/4 has zero constant term. The Euler transform produces the pinned unit interval graph coefficients including the newly prepended a(0)=1. This is exact GF consistency, not independent graph enumeration or coefficient-index continuation.
- **A005218:** the radical GF germ is checked with square roots normalized to +1. Its -x transient is retained, including actual offset 1 and the initial zeros. A formula for a shifted tail is not counted as a full continuation.
- **A005224:** English ordinal self-reference depends on spelling conventions. The primary Cloitre–Sloane–Vandermast JIS 2003 abstract distinguishes numerical analogues from the English sequence. No independent prefix generator or exact analytic index formula was established.
- **A005225:** if all cycles have common length k and n=km, the count for that cycle type is n!/(k^m m!). Summing over divisors k of n proves the integer formula. Its EGF/Dirichlet structures do not define divisors of complex n or a selected index continuation.
- **A005226:** inverse Euler transformation of freshly pinned supporting A000638 verifies the exported values. In C(x)=product_{d>=1}(1-x^d)^(-a_d), logarithmic differentiation gives b_n=n c_n-sum_{j<n} b_j c_{n-j}, then a_n=(b_n-sum_{d|n,d<n} d a_d)/n. The constant convention a_0=0 is retained. These are source consistency checks, not independent subgroup enumeration. Supporting A000638 is not a new screen in this run.
- **A005227:** the stated Dirichlet deconvolution uses auxiliary b(1)=d(1)=0 and c(1)=1. For n>1, b(n)=d(n)-sum_{d|n,1<d<n} b(d)c(n/d). The actual sequence has a(0)=0 and a(1)=1. Restore that a(1) only after calculating the auxiliary convolution; feeding it into the convolution would be wrong. No continuation of species degree was proved. Naughton–Pfeiffer's primary JIS abstract/sequence list was inspected; arXiv access failed.
- **A005228:** the complement-greedy figure-figure construction gives the checked prefix exactly. Jubin's JIS 2014 abstract and arXiv metadata describe known asymptotic expansions, which do not provide an exact index continuation. No new theorem lead is inferred.
- **A005229:** the specific lag-2 nested recurrence and backward arguments were checked on the full exported prefix. The newly cited asymptotic claim in the pinned entry was not fully audited. This is not the original Conway sequence and is not promoted to an exact analytic formula.
- **A005230:** triangular blocks select the lookback length m by m(m-1)/2<n<=m(m+1)/2. Direct exact summation verifies the prefix. A square-root approximation or smoothing of these thresholds would change the sequence; no selected analytic sewing was proved.
- **A005231:** an exhaustive integer divisor-sum sieve through 17955 verifies the entire exported odd-abundant prefix, including absence of omissions. Density or inverse-linear asymptotics do not continue the enumeration index. No assumption about odd perfect or weird numbers is used. Ross's primary JIS 2024 generalized-perfect-number abstract was checked as a bounded reference trail, not as an index-continuation theorem.

All 18 unresolved outcomes are unscored/null. A missing formula or search hit is not evidence of nonexistence, novelty or research interest. The two routine positives have full structural proofs and explicit, limited selection classes; neither supplies a substantive new paper contribution. There are zero new positive proof audits deferred, but intrinsic/unrestricted uniqueness is not claimed. Remaining work includes the unresolved entries, earlier gaps, prior audits and full master reconciliation.
