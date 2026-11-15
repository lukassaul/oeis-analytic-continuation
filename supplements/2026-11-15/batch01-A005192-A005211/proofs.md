# Structural screens — November15

Methodology2/scoring2. No new manuscript or novelty claim. The only full-index continuation established in this batch is the routine finite-spectrum A005207. Other entries remain provisional no_continuation_found, not nonexistence. Numerical agreement alone is never the proof gate.

## A005207: exact transfer and entire continuation

Let M be the4-by4 matrix with ones on the main diagonal and immediately adjacent diagonals, zeros elsewhere. A Motzkin walk of length n with heights0..3 starts/ends at0 precisely when it contributes to (M^n)_(1,1). The empty walk gives a(0)=1. This convention agrees with the actual newly prepended OEIS term, and is not the shifted sequence beginning1,2,4,9.

The sine vectors v_k(j)=sqrt(2/5) sin(j*k*pi/5), j,k=1..4, diagonalize M with distinct nonzero eigenvalues lambda_k=1+2cos(k*pi/5). Orthogonality follows from finite sine orthogonality, and the eigen-equation from the sine addition formula and boundary values j0,j5=0. Therefore a(n)=(2/5)sum_k sin(k*pi/5)^2 lambda_k^n for all n>=0. The characteristic polynomial is x^4-4x^3+3x^2+2x-1; exact script checks its identity and gcd with its derivative. Its recurrence and initial1,1,2,4 also prove the same sequence from the pinned OEIS integer identities.

Fix L_k=real log(lambda_k) for three positive eigenvalues and log|lambda_k|+i*pi for the negative eigenvalue. Define F(z)=(2/5)sum_k sin(k*pi/5)^2 exp(z L_k). This is entire and recovers every actual n, including0, because exp(nL_k)=lambda_k^n. F(i) is this exact formula at i; a65-working-digit approximate display is retained, with no interval-certified error claim. The formula's negative branch is essential: replacing the negative root by its absolute value would not recover odd indices.

Selection theorem: in the explicitly fixed space span{exp(zL_k):k1..4}, equality at n0..3 forces equal coefficients by the Vandermonde determinant product_(j<k)(lambda_k-lambda_j), which is nonzero. This is not uniqueness in all entire functions or among alternate logarithm branches. Felsner–Heldt, JIS18(2015),15.1.3, is preceding work on these path-graph spectra/trigonometric sums; exact complex-index publication was not verified. Routine catalogue contribution only.

## Exact integer structure in the forest block

Let r_n count rooted unlabelled trees, R(x)=sum r_n x^n, r0=0,r1=1. Root decomposition into a multiset of branches gives R=x exp(sum_(k>=1)R(x^k)/k). Logarithmic differentiation gives (n-1)r_n=sum_(j=1..n-1)(sum_(d|j)d r_d) r_(n-j). Otter unrooting gives u_n=r_n-(sum_(i=0..n)r_i r_(n-i)-[n even]r_(n/2))/2. These are exact integer combinatorial structures, not complex-index continuations.

For any component counts c_j, the bivariate multiset GF is E_c(x,y)=product_(j>=1)(1-y*x^j)^(-c_j). Coefficients at y1 count forests. Differentiating with respect to y at1 gives E_c(x,1)*sum_(j>=1)c_j*x^j/(1-x^j), the sum of numbers of components. Use c=u for A005195/196, c=r for A005197, and c1=0,c_j=r_(j-1) for j>=2 for A005198/199. Deleting the planted degree1 root explains the latter shift. The auxiliary empty forest at0 is not added to offset1 sequences.

The Euler transform recurrence n e_n=sum_(k=1..n)(sum_(d|k)d c_d)e_(n-k) and its marked coefficient counterpart verify every exported term exactly. This is a proof of coefficient identities; it does not produce F(z), F(i), or a branch prescription for noninteger coefficient number. No implication from a GF natural boundary to index nonexistence is made.

For A005200/201 the source formal equations A=R(1+A-A(x^2)) and B=R(1-A(x^2))-A(x^2) give triangular exact coefficient computations. They are checked for all exported values, but the original automorphism-statistic theorem was not independently rederived or fully read. A005202's bivariate planted fixed-point program and triangle were inspected; no independent enumeration or index construction established, so zero independently checked terms is recorded. A planted fixed-point statistic cannot be replaced by simply shifting the rooted statistic.

## Source qualifications and other exact finite checks

A005192 has five counts at actual offset2 and an inaccessible underlying counting model; finite interpolation is excluded. A005193's truncated factorial-power sum is checked at integers, but moving floor(n/2) to complex n is not justified. Factorial extension alone does not handle the sum's truncation.

A005194 has a genuine source inconsistency: printed S(n,j)=j!*j^floor((n-2)/2) gives10 at n4, whereas the source sequence has6. Replacing its exponent by floor(n/2)-j gives all exported values at n>=2; a1=1 must still be supplied separately (the printed odd formula would give2 there). This is only an unproved candidate correction, supported by exact finite comparisons. Sheppard full text returned403, so no published theorem or full-index identity is asserted for the correction. It is not a research novelty lead.

A005203: if Fibonacci words concatenate w_n=w_(n-1)w_(n-2), their numerical encodings satisfy V_n=V_(n-1)*b^(length(w_(n-2)))+V_(n-2). Word lengths are Fibonacci numbers. Seed0,1 and actual offset0 give the binary sequence; actual offset1 with words1,10 and b3 gives A005205. Old A005205 examples use an offset0 convention, which is not the actual OEIS offset. A005204's third-order coding recurrence uses N0=N1=N2=1,N_n=N_(n-1)+N_(n-3), V0=V1=V2=0,V3=1 and V_n=2^(N_(n-4))*V_(n-1)+V_(n-3) for n>=4. The original1977 Table2 value158022 is arithmetically inconsistent:64*4937+38=316006. The corrected value is retained. Gould–Kim–Hoggatt's primary coding tables and recurrences were read. Extending a Binet length, base parameter or iteration time does not automatically continue the encoded word index.

A005208: a minimum expression tree over +,* and exponentiation uses positive integers and ones. A binary tree with k leaves has k-1 operations. Trivial operations involving1 can be removed from a minimum; all useful operands in an operation producing n>1 are smaller than n. Dynamic programming over sums, factorizations and exact perfect powers therefore checks the complete finite exported prefix. No holomorphic minimization is asserted.

A005209: the rank inverse of accept-i/reject-i blocks is T_i(j)=2j-((j-1) mod i)-1. Writing j=q*i+r+1,0<=r<i, gives2q*i+r+1, exactly the r+1-st retained position in the q-th block pair. Later stages i>=k leave the first k ranks intact; composing T_(k-1),...,T_1 starting at k yields the kth ultimate survivor. This proves the finite integer algorithm, not a complex number of composition stages.

A005210: actual a1=a2=1 and a_n=|a_(n-1)+2a_(n-2)-n|. Exact strict records give A005211; record indices are stored. Neither a holomorphic absolute-value replacement nor infinitude of records has been established. A recurrence-time extension would not itself continue record number.

## Restricted obstruction for A005206

Known Beatty identity: G(n)=floor((n+1)/phi), phi=(1+sqrt5)/2, including G0=0. Nested recurrence and an exact isqrt formula independently agree on the exported prefix; the global Beatty theorem is preceding Hofstadter-G literature, not inferred from those checks. Let d_n=G(n+1)-G(n), which is binary and has mean1/phi, irrational. If G(n) were samples of any finite exponential polynomial sum_j P_j(z)exp(alpha_j z), then d_n would obey a constant-coefficient finite recurrence. Its finite binary recurrence windows take only finitely many states and deterministic forward evolution forces eventual periodicity. An eventual binary period has rational mean, contradicting1/phi. Thus only this defined class is excluded. No general index-continuation impossibility or novelty follows. Dropping the floor changes the actual sequence.
