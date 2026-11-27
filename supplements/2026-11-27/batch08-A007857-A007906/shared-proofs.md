# Shared structural arguments — breadth-first-v1
These arguments extend exact identities in the pinned official entries, not independent combinatorial enumeration. Literature and intrinsic selection remain unassessed.

## parity-cubic
For n even, n(n+2)(2n-1) is divisible by8. For odd n it is3 modulo8 (checking n modulo8 suffices). Subtracting3(1-(-1)^n)/16 therefore gives exactly the defining floor for every integer n>=1. Replace(-1)^n with exp(i*pi*z); the polynomial/Fourier formula is entire and gives a1=0. The printed GF has an offset issue and is not used.

## shifted-exponential
The integral for A007526 is locally normally convergent for all z: base1+t>=1 and the exponential density dominates every fixed power and log derivative. Finite binomial expansion gives int((1+t)^n-1)e^-t dt=sum_(k=1..n)binom(n,k)k!, exactly the source formula, including n0=0. No isolated initial adjustment. Equivalently integration by parts gives the defining recurrence with origin0.

## polynomial
A007531 and A007533 are defined by the recorded polynomials at every actual index; algebraic expansion proves equality. A007531 includes zeros0,1,2; its correct GF is6x³/(1-x)^4, not the shifted printed6x². A007533 includes a0=2. Both are entire.

## geometric-moments
For A007555 write cosh(x/sqrt2)-sqrt2*sinh(x/sqrt2)=A exp(-x/sqrt2)(1-q exp(sqrt2*x)), A=(1+sqrt2)/2,q=(sqrt2-1)^2. Its EGF is A^-2 exp((sqrt2-1)x) sum_(k>=0)(k+1)q^k exp(sqrt2*k*x). This expansion is locally uniform near0, so differentiation proves every integer moment, including n0=1 since A(1-q)=1. Each base sqrt2(k+1)-1 is positive and bounded below by sqrt2-1>0. Geometric decay in k dominates all powers/log derivatives on compact z sets, proving an entire complex-index moment sum with real logs. Branch prescription does not imply uniqueness.

## fuss-catalan
For A007556 the exact defining count is binom(8n,n)/(7n+1). Factorial cancellation gives Gamma(8n+1)/(Gamma(n+1)Gamma(7n+2)) for all n>=0, including origin1. Gamma numerator has no poles in Re z>-1/8 and reciprocal Gamma factors are entire. Hence the recorded quotient is holomorphic there, containing i and every actual integer. No claim of intrinsic selection.

## gamma-product
A007559 product of3k+1 is3^n Gamma(n+1/3)/Gamma(1/3) by Gamma recurrence, including emptyproduct1. Real log3; no numerator poles Re z>-1/3.

## affine-exponential
For A007566 letu=(a+2n+1)/2. Its source recurrence givesu_n=2n*u_(n-1)+1, u0=1. Integration by parts shows int_0inf e^-t(1+2t)^n dt has precisely these initials and recurrence. Compact domination by exp(-t) times fixed powers/logs of1+2t proves entire dependence. Hence2u(z)-2z-1 matches every n>=0, includinga0=1, with no floor or arbitrary patch.

## binet
Fix B(z) with phi positive real log and psi negative log=log(-psi)+i*pi. It is entire and matches all nonnegative Fibonacci integers by the recurrence/initials. CompositionB(B(z)) for A007570 and squareB(z)^2 for A007598 are entire and recover all actual integers, includinga0=0. No uniqueness asserted.

## finite-powers
A007572,7581,7582,7583 defining exact expressions are finite sums/products of positive-base powers and fixed(-1)^n phase. Replace these by exp(z real-log-base) or exp(i*pi*z). Algebraic equality at all integers proves matching, including actual origins5,1,1,1 respectively. Entire, no transient.

## repeated-rational
A007574 source exact rational GF has numeratorN and denominatorQ ofequal degree6, quotient-2. Subtracting this constant leavesP=N+2Q proper. All actual indices>=1 are therefore unchanged. Q has three distinct nonzero roots, each multiplicity2. Partial fractions define constantsc_rj uniquely by P/Q=sum c_rj/(1-x/r)^j. The binomial series gives coefficients c_rj binom(n+j-1,j-1)r^-n for every n>=0. Its binomial is a polynomial inj-1=0or1; fixedprincipalrootlogs give an entire sum. No required initial term is discarded because the only affected coefficient is auxiliaryn0 outside the actual sequence.

## figurate
A007584–7587 are defined by the recorded cubic polynomials for all n>=0; A007588 is n(2n²-1). Algebraic substitution therefore proves all-index matching, including origin0. A007590 floor(n²/2) equals(2n²+(-1)^n-1)/4 since squares are0or1mod2. Replace its parity factor by fixedexp(i*pi*z); all functions are entire. Samples do not supply proof.

## catalan-parity
C(w)=4^w Gamma(w+1/2)/(sqrt(pi)Gamma(w+2)) equals Catalan(k) for every k>=0. A007595 has actualn>=1; the factor(1-exp(i*pi*z))/2 selects odd n and kills even n. At all positive integers bothC(n)andC((n-1)/2)are finite, so the sourceparityidentity yields the recorded formula exactly. All possible numerator poles of theseGamma terms lie on the nonpositive realaxis; remove that ray to obtain a domain containingi and every actual positive index. Real log4 fixes powers. No selection theorem.

## gamma-plus
A007611 is exactlyn!+2^n for all n>=0. Gamma recurrence givesGamma(n+1)=n!, so the recorded expression matches all integer indices including origin2. HolomorphicRe z>-1, real log2; includesi. No uniqueness audit.

## digital-cycle
For A007612 iteration residuesmod9 are1,2,4,8,7,5andreturn1after6steps, with digitalroots those exactnonzeroresidues. Sum of increments27, divisibleby9, so induction proves a(6k+r+1)=27k+c_r, c=[1,2,4,8,16,23]for allk>=0. The fixed6-Fourier projectors equal residueindicators at integers by geometric sums. Therefore their affine combination is entire and matches every actual index>=1, includingseed1; this is an exactfinite-stateproof, not a fittedperiod. Digitalrootnever0or9onthisorbit. No interpolationtransient.

## multifactorial
For m=3or4, n=mk+r. At r0, n!_m=m^k Gamma(k+1), including n0=1. At r>0 the product r(r+m)...(r+mk)=m^(k+1)Gamma(k+1+r/m)/Gamma(r/m). In both cases this is Gamma(n/m+1)m^(n/m)d_r with recordedd0=1,dr=m^(1-r/m)/Gamma(r/m). FiniteFourierprojectors select the exact residue for every integern>=0. All sectors share numeratorGamma(z/m+1), so are regular Re z>-m, includingi and actualintegerseeds. Real logm; no arbitrary zero-sector patch.

## pell-powers
A007667's exact source exponential formula uses positive reciprocal bases sqrt3+-sqrt2. It is entire with real logs. Equivalently its characteristic roots are1,98+-sqrt(9600); the stated recurrence99(a(n-1)-a(n-2))+a(n-3) and the same first threevalues prove all actualindices>=1 by induction. It is not applied at an invented requiredn0.

## gamma-polynomial
A007680/81 are exactly(2n+1)^r n!,r=1,2, alln>=0. Gammafunctionalidentity gives the recorded polynomialGamma holomorphic Re z>-1, includingorigin1andi.

## barnes-product
Usebinom(2k,k)=4^kGamma(k+1/2)/(sqrtpi Gamma(k+1)). Multiplyingk1..n and BarnesG(w+1)=Gamma(w)G(w),G(1)=G(2)=1 gives2^(n(n+1))pi^(-n/2)G(n+3/2)/(G(3/2)G(n+2)), including emptyproduct1. G(z+2)hasnozeros Re z>-2; constantspositive and logsreal. This meromorphic quotient is holomorphicthere and containsi/allactualn>=0. No fractional square root ofGornewuniqueness theorem.

## gamma-product-four
A007696 product(4k+1),k0..n-1 is4^nGamma(n+1/4)/Gamma(1/4) byGamma recurrence, includingempty1. Holomorphic Re z>-1/4; real log4. This is different from quadruplefactorial over allresidues.

## rational-four
A007698 exactrecurrence and firstfouractualterms imply its sourceGF N/Q. DegreeN=degreeQ=4, quotient-5/11, soP=N+5Q/11proper and affects onlyauxiliaryn0. Q(0)=1 andexactgcd(Q,Q')=1, so simple nonzeropolesr. Partialfractions yieldcoefficient -P(r)/(rQ'(r))*r^-n for every actualn>=1. FixedprincipalLogroots yieldentireformula. ThisdoesnotapplyA007699, explicitlydifferentafter1402agreements. No fitted recurrencepromotion.

## quartic-trees
A007715's coefficientGFx(1+2x+2x²)/(1-x)^5 gives binom(n+3,4)+2binom(n+2,4)+2binom(n+1,4)=n(n+1)(5n²+n+6)/24 for allactualn>=1 (the binomialpolynomial zeros correctly handle firstindices). A007742 is defined asn(4n+1). Both extendentire with actualfirst1ororigin0; an unrelated erroneousfloorcomment is not used.

## factorial-quotients
A007724 factorialmultinomial/(n(2n-1)(2n+1)) for allactualn>=2 gives the exact recordedGamma quotient. Remove realray<=1/2 to avoid rationalfactor polesandallnumeratorGamma poles, retainingi andactualindices. A007744's exactbinomialproduct cancelsGamma(z+4), givingGamma(2z+4)/(6Gamma(z+1)^2), holomorphicRe z>-2, origin1. A007746's exactsourcefactorialpolynomial identity foractualn>=4 givesrecordedGamma quotient; numeratorregularRe z>-1/2, reciprocalGamma factorsentire, includingi. These are extensions of explicit exact sourceintegeridentities, not independentenumeration or sampledproofs. No variablepowers/branchneeded.

## pell-rational
For A007750/51/52 use their individual exactproperrationalGFs. EachQ(0)=1, andgcd(Q,Q')=1checkedexactly. Therefore allpolesrnonzero/simple; partialfractioncoefficient-P(r)/(rQ'(r)) produces entirefixed-logsum. Binomial/geometricseriesextractionprovesallactualintegers, including0for7750/51 andfirst1atindex1for7752. Properness ensuresnoinitialtransientdiscarded. The proof usesexactGFidentities, notfittofivevalues.

## power-poly
A007758 is exactlyn²2^n, yieldingentirez²exp(zlog2)includingorigin0. A007798 exactsourceidentity(5^n-2*3^n+1)/4 likewisegivesentirefixedreal-logexponentialsincludingzerosn0,1. A007758secondarysumk2^kfailsatn2(10vs16)andisnotused.

## rough-residues
Everypositiveintegercoprime30is30k+c_r, c=[1,7,11,13,17,19,23,29], inthisorder, hencea(8k+r+1)=30k+c_rforallk>=0. Fourierprojectorsselectresidueatallactualintegers; affinecombinationentire, includesfirst1. No initialtransient.

## binet-affine
The fixed-logentireBinetB(w)usedearliermatchesallnonnegativeintegerFibonacciindices. At actualn>=0,6n+3isaninteger, soB(6z+3)/2isentireandmatchesA007805includinga0=1. No fractional/square-rootbranch fromalternativeformulasneeded.

## strip-rational
A007786 uses the exactproperGFinsource. A007787 uses the explicit27-coefficientrecurrenceand27initialvaluescopiedinextra.py: Q=1-sum c_jx^j, andNisthedegree<=27partofQsum_(n=1..27)a_nx^n. MultiplyingtherecurrenceprovesA=N/Qforallactualindices, notmerelyfiniteprefixmatching. A007800 exactGF degreeequalsdenominator; itsquotientconstantonlyaffectsauxiliaryn0, outsideactualn>=1. RemoveitanduseproperP=rem(N,Q). InallthreecasesQ(0)nonzero, rootsnonzero, finitepartialfractionsP/Q=sum c_rj/(1-x/r)^j. Coefficientextractiongivesc_rj binom(n+j-1,j-1)r^-n; binomialpolynomialentireandfixedrootlogs giveanentirefunction. Repeatedrootsareincluded, no simple-poleassumption. Firstintegerdiagnosticscheckindexingonly; all-indexproofistherecurrence/GFidentity. No independentrook-pathexhaustionoruniquenessclaim.

## gamma-two-moment
A007808 sourceEGF=(exp x-2x)/(1-x)^2. Gamma(shape2,rate1)randomvariableT hasMGF(1-x)^-2, so exp x/(1-x)^2=Eexp(x(1+T)); differentiatinggivesint t e^-t(1+t)^n dt. The remainingEGFterm2x/(1-x)^2 has nthderivative2n*n!, givingrecordedF. The integralentirebynormalcompactdomination; subtractedGamma termholomorphicRe z>-1. Allindexmatchingincludinga0=a1=1followscoefficientidentity, no floorfit.

## sphere-gamma
A007816 exactfactorialformula gives(z+3)(z+2)Gamma(4z+2)/(2Gamma(3z+4)). NumeratorregularRe z>-1/2, reciprocalGammaentire. Actualfirstindex1gives1; allindexmatchingbyfactorialidentityandGamma recurrence, notnumericalenumeration.

## band-gamma
A007817 sourceexactformulaatn>=5 usesbinom(2n-5,n-1)=Gamma(2n-4)/(Gamma(n)Gamma(n-3)). Substitutiongivesrecordedformula. AllGamma numeratorpolesand rationalfactorpoles lieontherealray<=3; removingitretainsi andeveryactualinteger>=5. Powers4usereallog; firstn5gives1. No claimofvalidityatunrequiredsmallerintegers.

## walk-rational
A007829 exactproperGF P/Q, Q(0)=1andgcd(Q,Q')=1checkedexactly. Nonzerosimplepoles givefixed-logpartialfractionexponentialswithcoefficient-P(r)/(rQ'(r)). Geometriccoefficientidentityprovesalln>=0, includingfiveinitialzeros. No newindependentwalkinterpretationproof.

## shifted-power
For A007830 principalLog(z+3)isholomorphiconthecomplexplaneminustherealray<=-3. Onactualn>=0itisreal log(n+3), so exp(zLog(z+3))matches(n+3)^natallindices, includingorigin1; iisinthisdomain.

## tilted-sech
Thebaseprobabilitydensitysech(pi*t/2)/2hasMGFsec x(byBetaintegral). Exponentialtiltbytheta=pi/4normalizedbysec(theta)=sqrt2givesf(t)=exp(pi*t/4)sech(pi*t/2)/(2sqrt2), MGF1/(cosx-sinx). Thus E[e^((T+i)x)+e^((T-i)x)-e^(Tx)]=(2cosx-1)/(cosx-sinx), the exactA007836 EGF, provingallnonnegativeintegermomentsincludingorigin1. Shiftedbasesstaydistance>=1fromzeroandusefixedprincipalLogs. ForunshiftedrealT useupperLognegativetandrealLogpositivet; t0isnull. Near0 |t|^Re z log^j|t|isintegrableRe z>-1; exponentialtailscontrolallcompactzsets. TherecordedcombinedintegralisholomorphicRe z>-1, includesiandeveryactualinteger, withoutnonholomorphicRe/Imoperators. Nointrinsicselectionclaim.

## weyl-catalan
A007851 exactsource(n+3)Catalan(n)/2-1forallactualn>=1 extendsviaCatalanGammaquotient, holomorphicRe z>-1/2 withreal log4. Includesfirst1andi. Valueatunrequiredn0neednotbealtered.

## plane-gamma
A007857 defining coefficient identity a(n+1)=2 binom(3n,n)/(n+1)-Catalan(n) becomes the recorded Gamma quotients by factorial identities for all n>=0. Excluding the real ray through 2/3 avoids numerator poles, includes i and every required positive integer; no variable powers. First a(1)=1.

## involution-normal
Inversion acts on S_n with orbits (n!+number of involutions)/2 by Burnside. The standard normal MGF gives E(1+X)^n as involution numbers, exp(t+t²/2). The fixed upper logarithm on negative 1+X matches integer powers. Near X=-1 the integrand is locally |1+X|^Re z with smooth density; exponential tails and differentiated logarithmic bounds give holomorphy Re z>-1. Gamma term has same domain; origin gives1. This is a structural moment identity, no selection theorem.

## clock-fourier
For a defining period L word d, I_r(z)=L^-1 sum_j exp(2 pi i j(z-r)/L) is entire and equals the residue indicator at integers by the finite geometric sum. Thus sum d_r I_r(z-offset) matches all integer indices. A007877 is its cosine form; A007879/7883/7884 use the stated 12hour clock cycle and explicit phase. A007887's deterministic Fibonacci recurrence modulo9 returns its initial pair at24,25; induction proves period24, with no minimal-period assertion.

## kutz-fourier
Write n=mk+r, 0<=r<m. Then n-(m-1)floor(n/m)=(n+(m-1)r)/m. Squaring and using the entire finite residue projectors proves the formula for all n>=1, including residue0. No arbitrary interpolation.

## diamond-parity
For A007904, algebraic summation of the recorded cubic-parity polynomial gives exactly the pinned proper rational GF -(x^4+2x³+4x²+2x+1)/((x-1)^2*(x²-1)*(1-x)). Equality of formal series proves all integer coefficients, with constant1. This does not use the tentative Cayley-graph identification.
