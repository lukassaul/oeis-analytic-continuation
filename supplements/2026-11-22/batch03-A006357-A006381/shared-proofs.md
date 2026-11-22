# Shared proofs — breadth-first-v1, methodology2/scoring2

All positives are routine structural constructions. Literature and intrinsic selection are unassessed. Integer samples diagnose indexing, never establish the all-index identity.

## rational
For proper rational R with poles r of multiplicity m, H=(1-x/r)^m R is regular at r. Its Taylor expansion yields coefficients c(r,j)=(-r)^(m-j)H^(m-j)(r)/(m-j)! of(1-x/r)^(-j). Taylor coefficients are binomial(n+j-1,j-1)r^-n for every n>=0. This proves recorded finite spectral expression including repeated poles and actual offset3 initial0. All r positive here, fixed real logs make an entire exponential polynomial.

## polynomial
Finite binomial sum uses polynomial falling products/k!. At each integer n>=0 it is exactly defining sum; no arbitrary polynomial fit.

## cubic-plus
For t>1, x=t-t^-1 implies x^3+3x=t^3-t^-3. Choose t=(a0+sqrt(a0^2+4))/2 for a0=2,1,3,5. Induction gives T(z)=exp(3^z log t)-exp(-3^z log t) on every integer n>=0; nested exponentials are entire. A006274 is the exact difference T(z+1)-T(z). Shifted/rounded source comments are not proof and are not used.

## cubic-minus
For b>1, c=b+b^-1 implies c^3-3c=b^3+b^-3. Source even/odd identities for A006276 are B(m)-1 and B(m)+1 with B(w)=b^(3^w)+b^(-3^w), b=(3+sqrt5)/2. Cosine parity projectors select at integers; both sectors entire and regular at0. Thus full sequence, including2,4, is recovered.

## algebraic-gamma
Set u=sqrt(1-4x), u0=1. A006295 GF expands as (x/2+12x^2)(1-4x)^-4-(x/2+3x^2)(1-4x)^(-7/2); actual coefficient exponent is n-1. A006296 expands as(10x+122x^2+16x^3)(1-4x)^(-11/2)-(10x+72x^2)(1-4x)^-5; exponent n-2. Generalized binomial theorem gives coefficient of x^m in x^j(1-4x)^-a as4^(m-j)Gamma(m-j+a)/(Gamma(a)Gamma(m-j+1)). At m<j inverseGamma gives0 where numerator finite, including A006296 first term. Recorded finite Gamma sums are holomorphic Re z>-1/2 (all numerator arguments have positive real part), containing actual indices and i. Branch of GF is used only to prove integer coefficients, distinct from index continuation.

## factorial
Gamma(m+1)=m! proves A006298 formula at every actual n>=4. Numerator Gamma(2z+1) has no pole Re z>-1/2; reciprocal denominator Gamma is entire. First21 obtained exactly. No noninteger-dimensional map enumeration asserted.

## gauss
For A006318, (-n)_k(n+1)_k*(-1)^k/((2)_k*k!)=binomial(n+k,n)binomial(n,k)/(k+1). Thus2F1(-n,n+1;2;-1) is exactly the source finite sum including n0=1. At fixed argument-1 off principal cut[1,infinity), Gauss's function with fixed lower parameter2 is entire in its upper parameters: locally uniform analytic continuation from argument0 along a negative-axis path via the hypergeometric ODE. Composition with -z,z+1 yields entire z-dependence. No doubled-small-Schroeder formula is used at0.

## binet
Fibonacci Binet with phi>1, psi=-1/phi uses upper log psi. At every integer it satisfies defining recurrence and initial0,1, hence exact. Subtract3 gives A006327 at actual n>=4, including0 there.

## spectral
For proper N0/Q squarefree with nonzero poles rho, residues give coefficient -sum N0(rho)*rho^-n/(rho Qprime(rho)). Exact gcd verifies distinct roots. For A006328 divide originalGF into a constant quotient plus proper part; constant only affects n0 outside actual n>=3. For A006356 GF already proper and all initials included. Fixed root logs make finite entire exponential sums. For A006342 elementary partial fractions of its properGF give3*3^n/8+1/4+3*(-1)^n/8, including initial1.

## incomplete-gamma
Use upper incomplete Gamma recurrence GammaUpper(s+1,x)=s GammaUpper(s,x)+x^s exp(-x), fixed x=-1 with log x=+i*pi. GammaUpper(s,-1) is entire in s via continuation from an upper-half-plane path; contour starts at nonzero endpoint so no origin singularity in s. A006347 F(z)=Gamma(z+2)/2-GammaUpper(z+2,-1)/e satisfies F(n)=(n+1)F(n-1)+(-1)^n and F1=0 using integer upper-Gamma finite sums. A006348 F(z)=GammaUpper(z+3,-1)/e-Gamma(z+3)/3 similarly satisfies(n+2) recurrence and F1=0. Induction proves every actual index; Gamma(z+a) is holomorphic on stated half-plane. No rounded factorial approximation as proof.

## order-polynomial
For finite naturally labeled P of m elements, ideals in P x[n] correspond to order-preserving maps P->[n+1] (using reversed heights if necessary, equivalent count by order dual). Sort the elements by assigned value with ties in increasing natural-label order; resulting word sigma is a linear extension. Value sequence is weakly increasing with strict increase exactly required at descents of sigma. Subtracting accumulated descents counts such sequences as binomial(n+m-des(sigma),m). This is a bijection, hence sum over all linear extensions is exact for every integer n>=0 and is an explicit finite polynomial in z, degree at mostm. Product-chain natural labeling is lexicographic; Boolean lattice use increasing rank then lexicographic. At0 exactly the increasing extension contributes1. No empiricalGF or exhaustive enumeration required, and no uniqueness theorem beyond polynomial class claimed/audited.

## fourier
Period4 A006368 has even value3n/2, residue1 value(3n+1)/4, residue3 value(3n-1)/4, giving stated cos/sin expression. For A006369 finite3rd-root Fourier projector selects exact residue affine formula, including0. A006370 parity selects n/2 or3n+1. Every expression is entire and recovers every integer by the defining residue rules; no claim about iterates/Collatz convergence.
