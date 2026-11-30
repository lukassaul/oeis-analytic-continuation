# Reusable first-pass arguments

## polynomial
An exact defining polynomial identity at integer indices gives the same polynomial at complex z, entire with no branch. For (1-x^m)/(1-x)^(m+1), binomial coefficient extraction gives B_m(n+m)-B_m(n), B_m(w)=w(w-1)...(w-m+1)/m!. B_m(n)=0 for 0<=n<m, so this is all-index, including origin. Cube formulas use integer binomial expansion/counting and an explicit check of the formal n=0 convention. Agreement of a few terms is diagnostic, not the identity proof. Source formula/GF is used as the structural specification; independent enumeration and publication provenance audit remain deferred.

## residue-polynomial
For n=Mq+r, floor((n+j)/M)=q+floor((r+j)/M) for 0<=r<M. Thus a fixed product of floors is a polynomial p_r(n) on each residue. The finite filter delta_r(z)=M^-1 sum_(k=0)^(M-1) exp(2 pi i k(z-r)/M) is 1 at integers n congruent r, 0 otherwise, by the finite geometric sum. Sum_r delta_r(z)p_r(z) is entire and matches every required integer, including initial zeros. Integer floor values in p_r are constants, never complex floors.

## rational-tail-gate
Reduce a rational OGF and divide numerator by denominator. A nonzero polynomial quotient changes a finite set of actual initial coefficients relative to the proper partial-fraction tail. Repeated-pole coefficient tails are polynomials times fixed-base exponentials, but may not be promoted if any actual initial index differs. No arbitrary finite patch/interpolation is admitted. Tail formulas and source GFs remain candidates for an origin-compatible structural mechanism. No nonexistence is claimed.

All literature and intrinsic uniqueness/selection questions are unassessed in this cohort; source reference trails are retained, not claimed read. Zero fully audited analyses does not mean the routine identities lack proofs. Arbitrary entire interpolation is excluded throughout.
