# Shared structural proofs and scope

## gamma-factorial
Gamma(m+1)=m! at every nonnegative integer. A007004 defining (3n)!/((n+1)(n!)^3) equals Gamma(3z+1)/(Gamma(z+1)^2 Gamma(z+2)) at all n>=0. On Re z>-1/3 numerator has positive real argument; denominator reciprocal Gammas are entire, so holomorphic and includes i and n0=0. A007019 similarly Gamma(2z+2)2^-z on Re z>-1. The positive constant2 uses real log. Values at0 are1; no finite initial patch or uniqueness claim.

## parity-polynomial
Let E,O be recorded even/odd source polynomials divided by d. Then ((E+O)+(E-O)exp(i*pi*z))/(2d) is entire and gives exactly the appropriate polynomial at every integer. For A007009 and A007010 the integer identities are independently checked as formal rational GF identities, not fitted samples: sum n^k x^n=(x d/dx)^k(1/(1-x)); split polynomial into parity average/difference, substitute -x for alternating component. Symbolic simplification equals the printed exact GF. This proves all coefficient identities including actual offset1 and first1. Six small comparisons per entry only diagnose indexing. Fixed upper log(-1)=i*pi is a prescription, not intrinsic uniqueness.

All literature/selection and expensive enumeration audits deferred. No arbitrary entire interpolation, nonexistence or novelty claim. Negative outcomes mean only the per-row bounded structural attempt failed.

## rational-spectral
An exact proper rational GF P/Q with simple nonzero roots r has partial fraction coefficients c_r=-P(r)/(r Q'(r)). Geometric coefficient identity gives all a(n)=sum c_r r^-n. Fixed principalLog(r) makes exp(-zLogr) entire. For A007068 the polynomial quotient is constant, only at unused n0, so all actual n>=1 retained. For A007039 the same argument yields Lucas(n)+2cos(pi*n/3), n>=1; unused n0 is4 rather than auxiliary EGF0. A007051 follows its defining (3^n+1)/2. A007052 and7070 solve their defining second order recurrence and two initial values with roots2+-sqrt2. Exponential initial solutions satisfy recurrence identically, hence all integer values by induction; not sample fitting. No intrinsic selection claim.

## signed-moment
A007043 source exact moment integral uses normalized Marchenko-Pastur density sqrt(t(4-t))/(2pi*t) with polynomialp=t²-3t+1. Both roots are simple interior points; negativeinterval uses fixedupperlog. Near each root integrable powers iff Re z>-1, endpoints density integrable and p nonzero. Parameter derivatives dominated on compactsubsets, proving holomorphy containing i/alln>=0. Source character integral sin(5x)/sinx=16cos^4x-12cos²x+1 agrees aftert=4cos²x with sin²x weight. Source doublebinomial formula is rejected: atn1 it gives -1 versusactual0; it is not the proof. All-index equality uses the exact source integral/character identity.

For A007060, D_m=int_0^infinity (t-1)^m exp(-t)dt from expansion and D_m=m!sum_j=0^m(-1)^j/j!. Inclusion-exclusion for spouses gives sum_k(-1)^(n-k)binom(n,k)D_(2k), hence by binomialtheorem integral(t(t-2))^n exp(-t)dt. All-index n0=1,n1=0 follow exactly. Chooseupperlog for negativebase on(0,2). Simplezeros0,2 requireRe z>-1; at infinity exp(-t) dominates any compactfamily of powers/logderivatives. Thus holomorphic including i, no initialpatch.

## geometric-moment
Expand exp(2x)/(2-exp x)=sum_k>=1 exp((k+1)x)/2^k near0. Coefficient identity gives every integer moment. Complex series sum(k+1)^z/2^k normally converges onallcompactz sets (polynomial growth versusgeometric decay), hence entire with real log(k+1). n0=sum2^-k=1, n1=3. For A007054 Gamma duplication applied to defining factorial quotient gives6*4^z Gamma(z+1/2)/(sqrtpi Gamma(z+3)), domainRe z>-1/2, alln>=0 includinga0=3; no source shifted Bessel EGF needed.

## catalan-parity
For A007123 write m=n-1>=0. At m=2k, duplication gives binom(2k,k)=2^m Gamma(m/2+1/2)/(sqrtpi Gamma(m/2+1)); at m=2k+1 it gives binom(2k+1,k)=2^m Gamma(m/2+1)/(sqrtpi Gamma(m/2+3/2)). Cosineparity selects E/O atallinteger m, and C(m) is ordinaryCatalanGammaquotient. Source exactintegeridentity then provesfullF(n)=(C(m)+B(m))/2. All numeratorpoles in z lie in {1/2,0,-1/2,...}; excludingthese suppliesdomaincontainingiandalln>=1, withreal log2. At n1, bothactiveC0=E0=1, giving1; inactiveO0finite. Nooriginpatch,numericalfit,oruniquenessclaim.

## explicit-entire
A007155 uses integer exponentlaws to rewrite 2^(2^n)3^(3^n-2^n) as exp(log3*exp(nlog3)+log(2/3)*exp(nlog2)). Composition of entirefunctions and fixedreal constants is entire, matches all n>=0 including2at0.

## gamma-dissection
A007160 defining binom(n+3,4) binom(2n+4,n-1)/n cancels to (n+1)(n+2)(n+3)Gamma(2n+5)/(24Gamma(n)Gamma(n+6)) for every n>=1. NumeratorGamma has no poles Re z>-5/2; reciprocalGammas entire. Domain containsi and allactualindices; n1=1. No unusedorigin condition.

## fourier-binomial
For A007173 source modernexactintegerformula, replace binom(u,v) by Gamma quotient and residueclassindicator by Dr(z)=(1+2cos(2pi(z-r)/3))/3, parity by(1+-cospi*z)/2. At integern these indicators select exactly the terms in source formula, so everyintegeridentity is preserved. Inactive sectors at n>=1 have finiteGamma arguments; they never multiply an undefinedpole. NumeratorGamma poles lie among nonpositive multiples1/6 and rational denominators at0,-1/2,-1; excluding nonpositive multiples1/6 givesa holomorphicdomainincludingi andallactualn>=1. Firstn1=1, all-index identity uses exactsourceformula, not thefive diagnosticcomparisons oroldHeringtable. No uniqueness/noveltyclaim.

A007179 follows exactGFbygeometric/coefficientexpansion: even n=2k gives2^(2k-1)-2^(k-1), oddn=2k+1 gives2^(2k). RecordedentireFourierexpression yieldsbothincludinga0=0. Fixedreal log2 anduppernegativephase used.
