# Shared proofs, breadth-first-v1, December3

## power
For each positive real base b in record, exp(z log b) is entire and equals b^n for every integer n, initial1 included. logb real fixed. No intrinsic uniqueness claim.

## rational
For strictly proper N(x)/Q(x), Q(0)!=0, write exact partial fractions sum_(lambda,j) c_(lambda,j)/(1-lambda*x)^j. Lambda are reciprocals of nonzero roots ofQ, j up to each multiplicity, c uniquely determined by rational identity. Define R(z;N,Q)=sum c_(lambda,j)*[product_(h=1..j-1)(z+h)/(j-1)!]*exp(z Loglambda), fixed principal logarithms (negative real lambda usesupper log). This is a finite entire expression. Binomial series gives equality to all ordinary coefficients n>=0, repeated poles and origin included. Polynomial quotient is never discarded: nonzero quotient means candidate normalization pending, not positive. Exact N,Q,division and diagnostic coefficients in rational-gfs.json. Source rational GF is the structural integer identity; no independent graph enumeration or publication novelty audit claimed.

## laguerre
1F1(-n;1;1)=sum_(k=0..n) (-1)^k*binomial(n,k)/k!=L_n(1) by the Laguerre polynomial identity. Thus Gamma(z+1)1F1(-z;1;1) matches defining a(n) at every actualn>=0, including0=1,1=0. The 1F1 series converges normally on compact z (ratio grows factorially in denominator), so it is entire in z; Gamma holomorphic Re z>-1. No branch.

## residue
At integer n=3q+r the insertion definition gives a(3q)=2q,a(3q+1)=q,a(3q+2)=2q+1. Finite Fourier delta_r(z) equals1 or0 on appropriate integer residues. The record formula is entire, uses only integer polynomial powers, and covers actualinitial0,0,1. No complex floors.
