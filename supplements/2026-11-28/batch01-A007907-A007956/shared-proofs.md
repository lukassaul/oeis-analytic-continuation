# Shared proofs — breadth-first-v1, November28

## rational-trig
Expand each term's geometric/trigonometric generating series and combine. For A007909 the result is (1-x)/((1-2x)(1+x²)); for A007910 it is1/((1-2x)(1+x²)). These are defining GFs, so equality of formal coefficients proves all indices, including constant1. Exponential/trigonometric expressions are entire, with real log2. No independent combinatorial enumeration or selection theorem claimed.

## double-factorial
For even w=2k, w!!=2^k Gamma(k+1); for odd w=2k-1, w!!=2^k Gamma(k+1/2)/sqrt(pi). Cosine parity projectors select these expressions at integers. D(z-1)-D(z-2) therefore matches A007911 for all actual n>=3. Numerator Gamma poles are real<=1 after shifts, so deleting that real ray gives a domain containing i and all required indices. Fixed real log2; no assertion at unrequired earlier indices.

## cyclic-decimal
Let C_s be the infinite decimal .d_s d_(s+1)... with d_j=1+(j mod9). Then C_s is the integer cyclic word of9digits dividedby10^9-1. Removing the first n digits proves the concatenation is10^n C_s-C_(s+n). The start s=n(n-1)/2 mod9 depends only on n mod9, since increasing n by9 changes it by9n+36. Finite Fourier residue projectors therefore yield the recorded entire formula for every integer n>=1. No arbitrary interpolation.

## factorial-quotient
A007946's defining factorial quotient becomes the recorded Gamma expression exactly for every integer n>=0, with a0=2. Numerator Gamma poles have real z<=-1 and z+3 only vanishes outside Re z>-1; reciprocal Gamma is entire. Thus holomorphic on that half-plane, containing i and allrequired integers.

For A007945, sum the sine/cosine geometric series: 5*x/(1-x+x²)+3*(1-x/2)/(1-x+x²)-1/(1-x) equals(2-x-2x²)/((1-x)(1-x+x²)), proving all coefficients and a0=2.
