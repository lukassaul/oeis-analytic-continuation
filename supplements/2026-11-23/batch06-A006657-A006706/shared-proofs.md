# Shared first-pass structural arguments

## rational
For an exact proper rational GF N/Q, Q(0)!=0, all nonzero poles r have finite multiplicities m_r. Partial fractions c(r,j)/(1-x/r)^j yield coefficients c(r,j) binomial(n+j-1,j-1)r^(-n) for EVERY n>=0 by binomial theorem. Taylor expansion of H_r=(1-x/r)^m_r N/Q at r gives the recorded derivative constants. Finite sums extend entire in z with fixed Log(r), upper log on negative poles; fixed-lower binomials are polynomials. Shifted GF index n=z-h uses same formula with z-h. Source exact identities, not empirical fits, are required. Initial terms and actual offsets are checked separately. This is a formula construction, not intrinsic uniqueness or independent enumeration.

## legendre-moment
For c>1 let b(theta)=c+sqrt(c^2-1)cos(theta)>0. The angular integral of b^n has GF integral 1/(1-x*b), equal to (1-2cx+x^2)^(-1/2) by elementary integral, for small x; hence all coefficients equal Legendre P_n(c). Positivity and a positive lower bound make integral b^z entire by compact-uniform differentiation. For EGF coefficients multiply by Gamma(z+1), holomorphic off negative integers. At n0 gives1 exactly. This handles actual EGF6438, OGF6442, not ambiguous6453.

## triple-block
For each integer m>=1, k in [m^2,(m+1)^2) with m|k are exactly m^2,m(m+1),m(m+2). These blocks are ordered with no overlap, giving a(3m-2),a(3m-1),a(3m). Fourier selector E_r(n) is1 for n=r mod3 and0 otherwise. k_r=(n+3-r)/3 equals m on active residue. Entire finite sum recovers all actual n>=1. No initial correction needed.

## composition
An asserted all-integer source polynomial transformation B(n)(B(n)+1)/2 transfers directly from the verified entire continuation B, including n0. Polynomial composition preserves holomorphy.

## parity
Selectors (1+cos pi z)/2,(1-cos pi z)/2 restrict to even/odd integers. Insert the exact source sector formulas with k=z/2 or(z-1)/2; fixed positive real powers and polynomials are entire, including inactive sectors. Check first index in each sector. No floor functions analytically substituted.

## polynomial
Exact defining or asserted source polynomial identities extend entire by replacing n by z, with fixed-lower binomials interpreted by finite falling products. Samples test offsets; the source identity, rather than fitted samples, is the all-index input. Primary enumeration/publication audit is separately deferred.

## gamma
Factorial identities use m!=Gamma(m+1) at every integer argument in source domain. Polynomial arguments of Gamma are holomorphic away from the explicit inverse images of its nonpositive integer poles; reciprocal Gamma is entire. Every actual index and target i must belong to the stated domain. Powers of positive constants use real logarithms. No initial term omitted or patched by interpolation.

## binet
A constant recurrence has characteristic roots lambda and its finite Binet expressions use exp(z Log(lambda)) with each log fixed once; equality at all integers follows from the recurrence and the required initial conditions. Polynomial factors, sums and finite products preserve entirety. Integer real/imaginary parts of conjugate powers are represented by symmetric/antisymmetric holomorphic sums, not Re(F(z)). Nested fixed-positive-base exponential definitions remain entire by composition. For6490 the recurrence continued backward gives F(-1)=1, exactly recovering a1=1. For6516 algebra simplifies the defining product to(4^n-2^n)/2 at every n>=0. For6504 the finite coefficient is sum(k=2..4) (n)_k/k!*binomial(k,4-k), yielding stated polynomial for every integer n>=1. For6523 evaluate the binomial sum at-2 with odd input2n-1, as recorded.

## finite-fourier
For fixed positive m, E(m,n)=1 if m divides integer n and0 otherwise by the geometric sum of roots of unity. Replace only finitely many source divisibility indicators by these entire sums. Polynomial coefficient functions preserve entirety, and the exact source quasipolynomial proves equality at every index in its declared range.6533 source program formula covers n1 upward;6561 theorem range n>=3 leaves a mismatch at2 and is NOT promoted.

## binomial-moment
J(z) as recorded splits at t=1/sqrt2 with upper negative log. At t0, 1-(1-2t²)^z=O(t²) compact-uniformly in z, so division by t is integrable. At the internal zero, |1-2t²|^Re z and all logarithmic derivatives are integrable for Re z>-1. At infinity exp(-t) dominates every compact-bounded polynomial power of t. These bounds justify holomorphic parameter integration. For integer n>=0, finite binomial expansion and Gamma(2j)=int exp(-t)t^(2j-1)dt give exactly sum(j1..n)(-1)^(j+1)binomial(n,j)2^j(2j-1)!, with J0=0. Subtracting J from Gamma(2z+1) yields6563 on Re z>-1/2 including origin1. For6548 the same finite binomial sum without i-dependent factorial equals1-(-1)^n, yielding recorded Gamma parity formula including n1=0. No convergence of a conjectural infinite binomial sum is used.

## geometric-moments
For rho=1/2 or3/2, (3-2exp(x))^rho=3^rho*sum(k>=0) binomial(rho,k)(-2/3)^k exp(k*x) near x0, since |(2/3)exp(x)|<1. Termwise derivatives are justified by geometric compactuniform bounds. For each positive integer n, constant k0 drops; nonzero k derivatives are k^n. The resulting fixedweight series sum w_k exp(z log k) is entire in z because weights decay geometrically times a polynomial, dominating k^Re z and log derivatives on compacts. Exact source EGF and actualoffsets n>=1 for6677, n>=2 for6681 therefore prove full actualindex identity; no claim is made that unused n0 equals an artificial positive-index germ. For6677 EGF is1-sqrt(3-2exp(x)); source exp(x)/sqrt(3-2exp(x)) is its derivative and uses shiftedoffset0. For6681 EGF is(-4+3exp(x)+(3-2exp(x))^(3/2))/3, whose positive derivatives include1 from exp(x). Source initial actual terms retained. For6675 use harmonic identity Hn=digamma(n+1)+EulerGamma, including n0; domain excludes all digamma/Gamma poles. For6695 cosh(2u)=2cosh(u)^2-1 proves evenrecurrence from2, with oddsubsequence exact2B-1, then parityselectors; both sectors entire.
