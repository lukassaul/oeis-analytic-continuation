# Shared structural proofs — breadth-first-v1, 2026-11-18

Methodology2/scoring2 unchanged. These are routine constructions, not novelty or intrinsic uniqueness claims. Sources are pinned official OEIS definitions/formulas/reference trails. Publication contents and selection theorems are not audited in this cohort; every full investigation stays provisional. Exact F(i) means substitution in the recorded formula with the specified branch; numerical evaluation is deferred. Small checks only diagnose indexing. Candidate GFs/tails are never promoted by their samples.

## parity

A005359 is n! for even n and0 for odd n, actual offset0. Gamma(n+1)=n! and cos(pi*n)=(-1)^n prove F(z)=Gamma(z+1)(1+cos(pi*z))/2 at every required integer, including a0=1. It is meromorphic on C and holomorphic Re z>-1. Standard single-valued Gamma and cosine are used. F(i)=Gamma(1+i)(1+cosh(pi))/2.

## hoggatt

For d=4,5,6,7,8 in A005362–366, use the finite S(d,n) formula retained in A005364 and cross-referenced by the other entries. Its r-th term, r>=1, divided by the preceding term is binom(n+d-r,d)/binom(d+r-1,d). This equals product_{j=0..d-1}(n+j-r+1)/(r+j). Starting at term0=1, these are exactly the ratios of dF(d-1)(-n,-n-1,...,-n-d+1;2,3,...,d;(-1)^d). The d negative upper factors contribute (-1)^d, canceled by the argument. The -n parameter terminates after n, so the proof includes every n>=0 and a0=1, not just the sampled terms.

For complex z the lower parameters are fixed positive integers. The excess is d^2-1+d*z. On Re z>-d+1/d it has positive real part. Standard Gamma-ratio estimates give locally uniformly absolutely convergent series there, hence holomorphy in z; this is a sufficient domain containing i and every actual index. Terminating parameter values extend through their removable coefficient zeros. This does not assert any recurrence-based uniqueness or new publication. The large recurrences are retained as source evidence but not needed for this proof.

## exponential

A005367's defining 2(2^n+1)(2^(n+1)-1) expands exactly to4^(n+1)+2^(n+1)-2. Fix real logs for2,4. The finite exponential expression is entire and includes a0=4.

## pronic

A005369 is the indicator of n=m(m+1), including0. The pinned entry credits Peter Bala for a trigonometric index expression for n>=1; we check its zero-index behavior explicitly rather than patch it arbitrarily. Let

F(z)=-sin(pi*z)*tan(pi*sqrt(1+4*z)/2)/sqrt(1+4*z).

The tangent quotient is even in the square root, so it is a single-valued meromorphic function of1+4z. The apparent square-root singularity at z=-1/4 is removable because tan(pi*s/2)/s tends to pi/2 at s0. Its only poles occur where sqrt(1+4z) is an odd integer, namely z=m(m+1), m>=0. These are simple poles. Near z0=m(m+1), put s0=2m+1 and use tan(pi*s/2)~-2/(pi*(s-s0)), s-s0~2*(z-z0)/s0. Thus F(z)~sin(pi*z)/(pi*(z-z0)), which tends to(-1)^z0=1 since every pronic z0 is even. At every other nonnegative integer, the tangent quotient is finite and sine vanishes. All poles therefore cancel; the formula is entire after filling the removable values and gives the full indicator, including F(0)=1.

This is the source's explicit arithmetic-argument formula with a structural pole/cancellation proof, not a fit or an arbitrary sum interpolating prescribed samples. It is routine; no uniqueness or novelty follows. The infinite product/theta GF is a separate GF-variable identity and is not used as index continuation.

## composition

Fix phi=(1+sqrt5)/2 with real log(phi). Define B(w)=(exp(w log(phi))-exp(w(-log(phi)+i*pi)))/sqrt5, and L(w)=exp(w log(phi))+exp(w(-log(phi)+i*pi)). These are entire and the integer Fibonacci/Lucas seeds by their elementary recurrence and initial values. The logarithm of the negative Binet base is fixed to -log(phi)+i*pi. For every actual n>=0 the inner indices in A005370–372 are nonnegative integers. Hence B(B(z+1)+1), L(L(z)), and L(L(z+1)+1) prove the stated nested definitions at all required integers. Composition of entire functions is entire. Their actual zero terms are1,3,3 respectively. No complex logarithm of a varying inner expression is taken, and branch prescription is not uniqueness.

## polynomial

A005408, A005448 and A005449 are explicitly defined by2n+1,3n(n-1)/2+1, and n(3n+1)/2 respectively. Polynomial substitution is entire and proves all required integer values, using actual offsets0,1,0. Alternate shifted combinatorial interpretations do not alter these offsets. Exact F(i) is immediate by substitution.

## reversal

For a binary word of length n-1, n>=1, reversal has two group elements. Identity fixes2^(n-1) words; reversal fixes2^ceil((n-1)/2)=2^floor(n/2). Burnside therefore gives A005418(n)=2^(n-2)+2^(floor(n/2)-1), including a1=1. Let E(z)=(1+cos(pi*z))/2 and O(z)=(1-cos(pi*z))/2. Then F(z)=2^(z-2)+E(z)2^(z/2-1)+O(z)2^((z-3)/2), with real log2, is entire and gives exactly both parity formulas. The actual offset is1 despite a conflicting alternate interpretation/comment. There is no need to define a0 as a sequence term.

## normal

For A005425 put F(z)=(2*pi)^(-1/2) integral_{-infinity..infinity} exp(-t^2/2)(t+2)^z dt. Fix real log for positive t+2 and log|t+2|+i*pi for negative t+2, interpreting the point -2 by an improper integral. Gaussian tails dominate every polynomial/log derivative uniformly on compact z sets; local integrability at -2 holds for Re z>-1. Hence F is holomorphic there, including i and all required indices.

At integer n the integrals are moments of a shifted standard normal. Its MGF is exp(2u+u^2/2), giving m0=1,m1=2 and m_n=2m_(n-1)+(n-1)m_(n-2). Those are exactly the defining recurrence and initial values. Recurrence induction, not numerical quadrature, proves every integer match.

## gamma

For A005429/430, the defining n^k*binom(2n,n), k3/1 respectively, is z^k Gamma(2z+1)/Gamma(z+1)^2. The factorial identities prove all integers including a0=0. This is meromorphic C, and holomorphic Re z>-1/2, a sufficient domain through i and all required indices. Standard Gamma is single-valued; the polynomial factor has no branch. This does not imply other similarly named Apery sequences have the same formula.

## gamma-binet

A005442/443 are defined by n!*Fibonacci(n+1) and n!*Fibonacci(n). Multiplying Gamma(z+1) by B(z+1) or B(z) from the composition proof gives all integer samples, with a0=1 or0 respectively. The functions are meromorphic and holomorphic on Re z>-1. Fix the same Binet base logs; standard Gamma adds no branch. This is routine product closure, with no uniqueness result claimed.

## Deferred safeguards

Rational GFs asserted for geometric/transfer counts and protruded partitions remain candidates where their all-index combinatorial identity has not been proved in this first pass. The actual candidate formulas or mechanisms are retained in the ledger and full source. Rounded Stirling terms, prime-factor selections, numerator/denominator extraction and GF-variable Bessel/Lambert expressions are not silently replaced by their smooth parent functions. A005409 and A005431 have explicit exceptional-index mismatches; A005436 contains both a restricted tail formula and a repeated a4 label. A005416's relation to A000698 must not inherit a tail Mellin continuation as a full sequence. No new obstruction theorem was pursued and no inherited specialist record was changed.

## gamma-polynomial

A005460 is defined by (3n+4)(n+3)!/24. Replace the factorial by Gamma(z+4); this proves every actual n>=0 and a0=1. It is meromorphic C and holomorphic Re z>-4. Standard Gamma is single-valued.

## stirling-diagonal

For fixed integer defect d>=1 define the following explicit finite polynomial. Sum over nonnegative m_1,...,m_d satisfying sum_{j=1..d} j*m_j=d, put K=sum_{j=1..d}(j+1)*m_j and c=product_{j=1..d}((j+1)!)^m_j*m_j!. Let falling(w,r)=product_{j=0..r-1}(w-j), with falling(w,0)=1. Then

P_d(w)=sum falling(w,K)/c,
Q_d(w)=sum falling(w-d-1,K-d-1)/c.

Here d+1<=K<=2d, so Q_d is a polynomial with only nonnegative integer product lengths, and P_d(w)=falling(w,d+1)*Q_d(w) identically. This definition fixes its coefficients exactly; no fitted polynomial or quotient at its zeros is required.

A partition of an N-element set into N-d blocks has m_j non-singleton blocks of size j+1. The remaining N-K elements are singleton blocks. For any feasible type the count is N!/((N-K)!c)=falling(N,K)/c; when K>N, falling(N,K)=0. Hence P_d(N)=Stirling2(N,N-d) at all relevant integers, including the low boundary.

The pinned source identities for A005462/463/464 are (n-s)!*Stirling2(n+2,n-s+1), with s=3,4,5 respectively, so d=s+1=4,5,6. Gamma(z-s+1)*falling(z+2,d+1)=Gamma(z+3) by repeated Gamma recurrence. Thus the explicit continuation Gamma(z+3)*Q_d(z+2) proves every actual integer n>=s. It also removes apparent poles at0 and nearby positive integers before evaluation. It is holomorphic Re z>-3, including i, and meromorphic globally.

A005461 similarly has the source identity (n-1)!*Stirling2(n+3,n), n>=1. The block types of defect3 give P_3(w)=binom(w,4)+10binom(w,5)+15binom(w,6)=w(w-1)(w-2)^2(w-3)^2/48. Multiplication by Gamma(z) at w=z+3 simplifies identically to z(z+1)Gamma(z+4)/48. Actual first index1 gives1. This is a reusable fixed-defect argument, not an assumption that arbitrary moving Stirling indices admit the same continuation. Original simplex interpretation is taken from the pinned unconditional Stirling identity; independent simplex enumeration/publication theorem audit is deferred.

## dobinski

For fixed positive r, let M_r(z)=exp(-1)*sum_{k>=0}(k+r)^z/k!, with real logarithms of positive bases. On any compact z set, the terms are bounded by a fixed power of k+r divided by k!, so the series converges locally uniformly and is entire. Its integer-moment EGF is exp(r*x+exp(x)-1), by summing exp((k+r)x)/k! near x0. Thus M_2 and M_3 prove exactly A005493 and A005494, including a0=1. The defining EGF for A005465 is exp(2x+exp(x)-1)-exp(3x), so M_2(z)-3^z proves its entire continuation, including a0=a1=0. These are true coefficient-index identities obtained from a moment representation; they are not mere continuation of the EGF variable. No moment-selection theorem is asserted in this cohort.

## q-plus

For A005477 and integer n>=1,

product_{j=1..n-1}(2^j+1)=2^(n(n-1)/2)*product_{j=1..n-1}(1+q^j), q=1/2.

Splitting the convergent infinite product gives product_{j=1..n-1}(1+q^j)=(-q;q)_infinity/(-q^n;q)_infinity. Insert it into the defining exponential prefactor to obtain the formula in the ledger. All q-powers use q^w=exp(-w log2). The denominator infinite product converges locally uniformly and vanishes only at z=-k+(2m+1)*pi*i/log(q), k>=0, m integer. Its reciprocal is meromorphic and the complement of this discrete lattice contains i and every required nonnegative integer. At0 the ratio is1/2 and the factor2^z-1 vanishes, giving actual a0=0 without an arbitrary correction.

## Additional polynomial cases and obsolete records

A005475/476 and A005491 are explicitly defined quadratic/cubic polynomials. A005492 has an explicit quartic source identity on its actual n>=4 range; direct substitution is entire. The first five terms diagnose indexing and agree exactly. No smaller-index values are required by that record. No intrinsic polynomial-class selection theorem is counted as audited here.

A005466/467 are explicitly finite/full source lists and require clarification of their finite stochastic-matrix coefficient meaning; their small values are not all row-sum counts. A005497 is explicitly dead and erroneous. It is screened as an obsolete source record, with failed investigation status; that is neither a mathematical negative nor a review of the external replacement accession. All other unresolved records retain bounded attempts and next tests; no new impossibility theorems were pursued.
