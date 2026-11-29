# Shared screening mechanisms — November29,2026

For a proper rational function P(x)/Q(x), Q(0)!=0, write its partial fraction decomposition as sum c(r,j)/(1-x/r)^j over nonzero poles r with multiplicities. The entire function sum c(r,j) binom(z+j-1,j-1) exp(-z Log(r)), fixed principal logs and polynomial binomials, matches all integer coefficients by the formal geometric/binomial series identity. For an improper GF, division A(x)=B(x)+P(x)/Q(x) changes finitely many coefficients through polynomial B. The tail construction alone therefore does not establish a continuation of required initial terms. We do not use arbitrary finite patches. This run retains those candidates with full GF, quotient and exact diagnostic evidence; no all-index positive or uniqueness claim follows from finite comparisons. Graph identification and precise site definitions absent in exports remain pending.

## floor-ceiling-three
For n=3q+r,0<=r<3, floor(n/3)=q and ceil(n/3)=q whenr=0, otherwiseq+1. The geometric-sum residue projectors I_r(z)=1/3 sum(j=0..2)exp(2pi i j(z-r)/3) are entire and equal1 on their integer residue,0 on others. Combining each polynomial sector proves A008130 for every n>=0 includingfirstthreezeros. No uniqueness theorem claimed.

## floor-floor-three
For A008133, writing n=3q+r gives floor(n/3)=q, floor((n+1)/3)=q except whenr=2, whenit isq+1. The same entire residue projectors prove all integer values, includingfirstthreezeros. No reliance on the empirical GF is needed.
