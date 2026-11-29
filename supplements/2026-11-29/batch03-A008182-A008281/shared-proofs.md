# Shared screening mechanisms — November29,2026

For a proper rational function P(x)/Q(x), Q(0)!=0, write its partial fraction decomposition as sum c(r,j)/(1-x/r)^j over nonzero poles r with multiplicities. The entire function sum c(r,j) binom(z+j-1,j-1) exp(-z Log(r)), fixed principal logs and polynomial binomials, matches all integer coefficients by the formal geometric/binomial series identity. For an improper GF, division A(x)=B(x)+P(x)/Q(x) changes finitely many coefficients through polynomial B. The tail construction alone therefore does not establish a continuation of required initial terms. We do not use arbitrary finite patches. This run retains those candidates with full GF, quotient and exact diagnostic evidence; no all-index positive or uniqueness claim follows from finite comparisons. Graph identification and precise site definitions absent in exports remain pending.

## floor-ceiling-three
For n=3q+r,0<=r<3, floor(n/3)=q and ceil(n/3)=q whenr=0, otherwiseq+1. The geometric-sum residue projectors I_r(z)=1/3 sum(j=0..2)exp(2pi i j(z-r)/3) are entire and equal1 on their integer residue,0 on others. Combining each polynomial sector proves A008130 for every n>=0 includingfirstthreezeros. No uniqueness theorem claimed.

## floor-floor-three
For A008133, writing n=3q+r gives floor(n/3)=q, floor((n+1)/3)=q except whenr=2, whenit isq+1. The same entire residue projectors prove all integer values, includingfirstthreezeros. No reliance on the empirical GF is needed.

## floor-products-four
Write n=4q+r. Each defining floor((n+j)/4)=q+floor((r+j)/4), where the latter floor is only a fixed constant in a four-sector sum. For8238 ceil(n/4)=floor((n+3)/4). Entire finite geometric-sum residue projectors select the required polynomial sector at all integers. This proves all actualn>=0 includingfourinitialzeros, without empiricalGFs.

## stockhausen-moments
All bases1+t²/2 and1+t are>=1 fort>=0, usingreal logarithms. Uniform bounds on any compact z-set reduce all log-differentiated integrands to polynomial growth times exp(-t), proving entire parameter dependence. At nonnegative integers finite binomial expansion and integral t^m exp(-t)dt=m! prove A008269. For8270 use (2k+1)(2k+1)!= (2k+2)!-(2k+1)! in the source finite sum, yielding the recorded signedmoment for alln>=1. For8273 use sum binom(n,k)k*k!=n sum binom(n-1,j)(j+1)! and remove the k0constant1. This proves every required positiveindex, includinga1=0. No uniqueness or complex-index publication claim.
