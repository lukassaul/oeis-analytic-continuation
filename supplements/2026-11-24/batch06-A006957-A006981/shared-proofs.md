# Breadth-first proof scope

No positive claim in batch01. The sigma/theta and shifted algebraic-GF candidates require the exact all-index and target-domain gates, not sample agreement. Unresolved structural clues and next tests are retained per row. Prior common handlers are admissible only when definition/offset and exceptional terms match. Literature unassessed except bounded percolation definition check noted separately; known source sigma construction is not a novelty claim.

## jacobi-moment
Let D e_j=j e_j on ell²(N), S the unilateral shift, J=D+S+S*. Bounded perturbation makes J selfadjoint on DomD, finite sequences a core. Compact resolvent follows from D and resolvent identity. Its quadratic form on finite sequences is sum(j>=1)|v_j+v_(j+1)|²+sum(j>=3)(j-2)|v_j|². By closure it is nonnegative, zero form forces v_j=0 forj>=3 and then v2=v1=0. Compact resolvent plus lower bound means lowest spectral value is attained; zero kernel excludes0, so infspecJ=delta>0. The positive e1 spectral measure mu has moments <e1,J^n e1>. Nearestneighbor path expansion equals the defining J-fraction (weighted Motzkin paths), yielding every integer coefficient, not a fitted prefix. Each J^n e1 has finite support, so all even integer moments finite. Those dominate all positive real powers, while lambda>=delta bounds negativepowers. On any compact z set, log derivatives are controlled by slightly larger powers. Thus F(z)=int lambda^z dmu is entire and F(n)=a(n) foralln>=0, withF0=1. Fi=int exp(i loglambda)dmu uses positive real log. Finite sections are only indexing diagnostics; no claim that their complexpowers certify F. This is a structural operator moment, not arbitrary interpolation, and no intrinsic uniqueness/publication audit is asserted.

## secant-moment
Substituteu=exp(2pi*x) in int_R exp(t*x)sech(pi*x)dx. The integral becomes(1/pi)int_0^infty u^(t/(2pi)-1/2)/(1+u)du=sec(t/2), |Re t|<pi, by Euler beta integral. Thus X densitysech(pi*x) has MGFsec(t/2). Independent symmetricshift±c withc=sqrt3/2 multipliesMGFbycosh(c*t), exactlysourceevenEGF. Density symmetric, so all evenmoments are integral_0^infty y^(2n)[sech(pi(y-c))+sech(pi(y+c))]dy. Forcomplexz, integrability near0 requiresRe z>-1/2 andexponentialtails handleinfinity; logarithmicderivatives have compactuniformintegrabledominants, provingholomorphy. n0integral1,n1=E X²+c²=1/4+3/4=1. Noarbitraryoriginpatch. Targeti belongsdomain.

## gamma-parity
Catalan integeridentity C_n=Gamma(2n+1)/(Gamma(n+1)Gamma(n+2)) extends meromorphically. ScaledC(w)=3^w C_w usesreal log3. Sourceevenindices areC(n)/2; oddindicesn=2k-1 are(C(n)+C(k-1))/2. Hence recordedcosine parityexpression atEVERYactualn>=1. Excluding nonpositivehalf-integers in z excludesallpossible numeratorGamma poles inbothsectors, giving a domaincontainingallpositiveindices andi. Formulaat1=2,at2=9. Noassertion atunusedn0, no intrinsicuniqueness.

## polynomial
A006857 follows directly by cancellation of its defining binomialproduct. A006858 and A006859 follow coefficient extraction in their exact rationalGFs: [x^n](1-x)^(-m)=binom(n+m-1,m-1), expandingfinite numerator and simplifying finite polynomials yields displayedformula identically. For6858, numeratorhaszero coefficients n0 correctly; binomialpolynomial vanishes for all necessary boundaryterms. These are symbolic coefficient identities foralln>=0, not finitefits.

## rational-simple
For each recordedproper P/Q, Q(0)=1, gcd(Q,Qprime)=1, Pdegree<Qdegree. Unique partialfractions P/Q=sum_r c_r/(1-x/r) withc_r=-P(r)/(r Qprime(r)). Formalgeometric expansion givesa_n=sum c_r*r^(-n) foralln>=0. Allrootsnonzero; chooseeach principalLogr once, exp(-zLogr) entire, henceactualpositiveindicesand i. Actualoffset1 respectszero coefficientat0notrequired. Simplepole condition checkedexactlysymbolically. This doesnotinferpublishedGFfromsamples.

## double-factorial
For n=2k the sinefactorvanishes and Gamma(k+1)*2^k=(2k)!!. For n=2k+1 it equals1, yielding2^(k+1/2)*sqrt(2/pi)*Gamma(k+3/2)=(2k+1)!!. n0=n1=1. Gammaargument haspositive realpart onRez>-2; everyotherfactor entire and positiveconstants have fixedreal logs. Domaincontainsi.

## lognormal-shift
LetT normal(mean m=+-log2/2,variancev=log2), X=expT. EX^k=exp(km+k²v/2)=2^[k(k+-1)/2]. Binomialtheorem gives E(1+X)^n=sourcefinite sum foralln>=0, includingn0=1. SinceY=1+X>=1 and E Y^M finite foreachpositiveintegerM, complexpowerswithreal logY and allzderivatives admitcompactuniformbounds bylargerpositiveintegerpowers. Dominatedholomorphicparameterintegration provesentireF. This choiceismoment-based, nointrinsicuniquenessclaim or momentdeterminacyassumption.

## hypergeometric
At z=n>=0, 1F1(-n;n+1;1)=sum_k=0^n (-n)_k/((n+1)_k k!), with(-n)_k=(-1)^k*n!/(n-k)!, (n+1)_k=(n+k)!/n!. MultiplyingGamma(2n+1)/Gamma(n+1) yields exactly(2n)! sum(-1)^k*binom(n,k)/(n+k)!. HolomorphyonRez>-1/2 followsGammaandconfluenthypergeometric lowerparameterholomorphy, poleparametersavoided. n0=n1=1 andi included.

## shifted-binet
A006904 hasactualoffset4. Setm=n-4, then displayedrationalGFcoefficientidentity gives(7*2^m+(-1)^m*(3m+2))/9 forallm>=0. This can beverifiedasidentityofrationalfunctions using sums1/(1-2x),1/(1+x),-x/(1+x)^2; notsampleproof. Equivalently fullGF polynomialquotient hasdegree3, supportingonlyunusedindicesbelow4. Fixedexp(i*pi*m) suppliesentirebranch, valuesat4,5,6 are1,1,4.

## cubic-parity
At evenintegers theexp(i*pi*n) termis1, reducingformula to n(n+2)(n+4)/24; atoddintegers itis-1, reducingto(n+1)(n+2)(n+3)/24=binom(n+3,3)/4. These arethedefiningparitypolynomials foreachactualn>=0, henceallindexproof. n0=0,n1=1; fixedexponentialentireandtargeti included. Auxiliaryshiftedcommentsdonotoverrideactualoffset.

## repeated-two-pole
For m=5,6,7, coefficient extraction of (1-x)/(1-2x)^m yields 2^n[binom(n+m-1,m-1)-binom(n+m-2,m-1)/2]. The second finite binomial polynomial vanishes at n=0, so a0=1 is retained. Exact rational GF coefficient identity proves every n>=0; fixed real log2 gives an entire exponential polynomial. This handles repeated poles explicitly.

For A006979/6980, Q_m(x)=1-sum(j=1..m,x^j) enumerates compositions with parts<=m by sequences of allowed parts. Hence max part exactly m has GF1/Q_m-1/Q_(m-1)=x^m/(Q_m Q_(m-1)); empty compositions cancel. Numerator degree m < denominator degree2m-1. Exact gcd checks show simple poles; rational-simple proof applies, including leading zeros for6979 and all actual n>=6 for6980. Six coefficient comparisons per row are indexing diagnostics only.
