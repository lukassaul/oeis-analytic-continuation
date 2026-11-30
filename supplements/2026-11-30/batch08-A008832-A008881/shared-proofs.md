# Reusable first-pass arguments

## polynomial
An exact defining polynomial identity at integer indices gives the same polynomial at complex z, entire with no branch. For (1-x^m)/(1-x)^(m+1), binomial coefficient extraction gives B_m(n+m)-B_m(n), B_m(w)=w(w-1)...(w-m+1)/m!. B_m(n)=0 for 0<=n<m, so this is all-index, including origin. Cube formulas use integer binomial expansion/counting and an explicit check of the formal n=0 convention. Agreement of a few terms is diagnostic, not the identity proof. Source formula/GF is used as the structural specification; independent enumeration and publication provenance audit remain deferred.

## residue-polynomial
For n=Mq+r, floor((n+j)/M)=q+floor((r+j)/M) for 0<=r<M. Thus a fixed product of floors is a polynomial p_r(n) on each residue. The finite filter delta_r(z)=M^-1 sum_(k=0)^(M-1) exp(2 pi i k(z-r)/M) is 1 at integers n congruent r, 0 otherwise, by the finite geometric sum. Sum_r delta_r(z)p_r(z) is entire and matches every required integer, including initial zeros. Integer floor values in p_r are constants, never complex floors.

## rational-tail-gate
Reduce a rational OGF and divide numerator by denominator. A nonzero polynomial quotient changes a finite set of actual initial coefficients relative to the proper partial-fraction tail. Repeated-pole coefficient tails are polynomials times fixed-base exponentials, but may not be promoted if any actual initial index differs. No arbitrary finite patch/interpolation is admitted. Tail formulas and source GFs remain candidates for an origin-compatible structural mechanism. No nonexistence is claimed.

All literature and intrinsic uniqueness/selection questions are unassessed in this cohort; source reference trails are retained, not claimed read. Zero fully audited analyses does not mean the routine identities lack proofs. Arbitrary entire interpolation is excluded throughout.

## gamma-product
For m,b>0, Gamma(z+b/m)m^z/Gamma(b/m) is holomorphic Re z>-b/m with real logm, and Gamma recurrence gives every finite product product_(k=0)^(n-1)(mk+b), including empty product1 at0.

## gamma-binomial
Pascal symmetry proves the integer subset count 4^n-binomial(2n+1,n); Gamma quotient Gamma(2z+2)/(Gamma(z+1)Gamma(z+2)) agrees at all n>=0 and is holomorphic Re z>-1, containing i and origin.

## proper-rational
For strictly proper N/Q with Q(0)!=0, exact partial fractions sum c(lambda,j)/(1-lambda*x)^j gives all coefficients c binomial(n+j-1,j-1)lambda^n for all n>=0. Each binomial is a finite polynomial and exp(z Loglambda) uses one fixed logarithm per nonzero lambda. Repeated poles require all j. This proves an entire coefficient-index continuation, conditional on the exact source GF identity used as the specification, with independent combinatorial/GF-provenance audit deferred. Polynomial quotients are never silently discarded.

## residue-recurrence
If a recurrence a(n+M)=a(n)+c holds at all required indices, an entire function F satisfying the same shift identity and exact first M values matches all integer terms by induction. The A008611 formula has M3,c1 and initial1,0,1; cosine is3-periodic.

## floor-residue
For fixed modulus M such that an integer polynomial numerator P_r(n) has fixed parity/periodic constants on n=Mq+r and P_r(n)-P_r(r) divisible D, floor(P_r(n)/D)=(P_r(n)-R_r)/D, R_r=P_r(r) modD. Finite Fourier selection of these polynomial pieces is entire and covers every integer. M40,D40 and M12,D12 used here have explicitly integer polynomial differences.

## calendar-Fourier
Gregorian leap years are exactly multiples of4 except multiples100 unless multiples400. Addition400 preserves the predicate and all month lengths. Januaryyear1 and January2001 coincide modulo400. Thus length4800months is an all-index structural period. Root-of-unity filters over those specified month constants prove the entire finite-Fourier formula at every actualn>=1. This does not authorize periodic continuation of a finite one-year or weekly calendar list.

## exponential
An exact fixed first-order recurrence a(n)=c a(n-1) with a(0)=A proves A c^n at all integers by induction. c>0 uses exp(z logc), real logc, entire. Source integer recurrence identification is retained separately from intrinsic uniqueness or a numerical Pisot-prefix fit.

## shifted-power
For c>0 and actualn>=0, exp(z Log(z+c)) on principal slit C minus real<=-c is holomorphic including0 and i, and at integers gives(n+c)^n. For unshifted z^(z+d), merely a finite zero limit at0 does not remove the logarithmic singularity; these remain candidates.

## Barnes-product
Standard Barnes G satisfies G(w+1)=Gamma(w)G(w), G1=1, entire with zeros only nonpositive integers. Telescoping MacMahon product gives G(n+1)^3 G(3n+1)/G(2n+1)^3, including empty n0 product1. Denominator is zero-free for Re z>-1/3. No branch or newly proved intrinsic selection asserted.

## factorial-moment
Exponential generating function exp(e^t-1)=e^-1 Sum_(k>=0) exp(kt)/k! proves Dobinski for integern>=1. Excluding zeroatom is permissible when actualoffset>=1; it must not silently replace an actuala0. The positive k series exp(zlogk)/k! converges normally on compact sets, with log derivatives also normally convergent, so is entire. A008827 starts atn2 and subtracts two trivial partitions for every requiredn.

## Pell-exponential
Let L=log(1+sqrt2) be real. Hyperbolic square expressions from odd Pell-unit powers satisfy a(n+2)=34a(n+1)-a(n)+c exactly; c16,-8,48 and the recorded two initial values prove all terms by induction. Hyperbolic functions of affine z are entire, no negative-base logarithm choice.

## ordered-residues
For a specified congruence modulo M, finite exact residue certification gives sorted complete solution list s0,...,s(h-1). Ordered nonnegative solutions are Mq+s_r. Actualoffset1 means n=hq+r+1. Fourier selection in z-1 yields entire linear-residue formula matching every required index. Initial0 remains the value at index1; offset0 row formulas must be shifted.
