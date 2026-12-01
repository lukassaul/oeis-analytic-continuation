# Shared all-index gates, breadth-first-v1

## polynomial
An exact defining polynomial or finite falling-factorial binomial identity agrees for every actual integer; the same polynomial is entire without branches. Origin/offset conventions are checked separately. Samples diagnose indexing, not prove this identity.

## rational
For strictly proper N/Q, Q(0)!=0, exact partial fractions sum c(lambda,j)/(1-lambda*x)^j give all coefficients c(lambda,j) binomial(n+j-1,j-1)lambda^n, n>=0. Replace binomial by its finite polynomial and lambda^n by exp(z Loglambda), using one fixed logarithm per nonzero lambda. This is entire, repeated poles included. A nonzero polynomial quotient changes finite initial terms and must not be discarded. Source GF identities must be exact, not empirical/conjectural.

## residue
For n=Mq+r, fixed floor products become polynomials p_r(n), with integer floors only on constant r. Finite filters delta_r(z)=M^-1 sum exp(2pi i k(z-r)/M) select exactly the correct residue at every integer. Sum delta_r p_r is entire. Actual offset1 uses z-1 when ordering nonnegative residues.

All full coefficient-index literature/selection audits deferred, no novelty/nonexistence claims. Scores null for unscored. No arbitrary finite or entire interpolation.

## gamma
Lagrange inversion [x^n] C(9x)^(1/3)=9^n binomial(2n+1/3,n)/(6n+1). Gamma duplication and Gamma(w+1)=wGamma(w) give36^n(1/6)_n(2/3)_n/((4/3)_n n!). Thus the stated Gamma quotient matches every n>=0, with origin1; poles excluded by Re z>-1/6, real log36.

## gamma-factorial
Defining multinomial factorial ratio equals Gamma(mz+1)/Gamma(z+1)^m at integers by Gamma functional equation, including empty-origin1. Re z>-1/m containsi and all n>=0 and avoids numeratorpoles.

## power
For positive actualinteger bases, the stated fixed principal logs reproduce real powers. Domain excludes nonpositive real ray, containsi and required n>=1; no unlisted origin imposed. A listed zero must pass holomorphy, not just a limit.

## Gamma-spectrum
Exact partial fractions of rational EGF give fixed exponential spectrum for derivatives after multiplication Gamma(z+1). Logs fixed per lambda; Gamma poles excluded by Re z>-1. a0,a1 checked exactly.

## falling-Gamma
Generalized binomial derivatives of(1+x)^alpha at0 are Gamma(alpha+1)/Gamma(alpha-n+1). ReciprocalGamma makes this expression entire in complex index with alpha=+/-i. Multiplication byx in EGF corresponds n times index n-1, with actual0 handled by prefactorz, all factors finite there.

## shifted-Laurent
The absolute Laurent expansion of the two exponentials defining cos((t-t^-1)/2) has only even coefficients c_(2r)=(-1)^r I_(2|r|)(1), I_j(1)=sum_(m>=0)2^(-2m-j)/(m!(m+j)!). Factorial coefficient decay permits differentiation after t=exp(x) and normally convergent complex index powers on fixed nonzero shifted bases. e^-x shifts bases to2r-1; cosx shifts to2r+/-i, even derivative order2n. No zero base/atom in either selected case, so origin follows from the full Laurent sum, not an arbitrary patch.

## incomplete-Gamma
Upper Gamma(s,w), w=+/-i fixed, defined along a fixed path w to1 avoiding0 then positive ray to infinity, with principal log on path, is entire in s by locally uniform convergence. Repeated integration byparts at s=n+1 gives n!e^-w sum w^j/j!, j0..n. Endpoint averaging selects even terms; fixed exp(i*pi*z) supplies (-1)^n. This proves sourceEGF coefficient identity at all n>=0 and holomorphy including targeti.
