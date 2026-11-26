# Structural proof scope

## polynomial-fourier
For an exact rational GF with denominator (1-x)^m and possibly (1+x), coefficient extraction uses [x^n](1-x)^-m=binom(n+m-1,m-1), and the latterfactor adds (-1)^n. For A007202 recorded cubic plusparity and A007204 recordedquartic, the reusable symbolic identity sum n^k x^n=(x d/dx)^k(1/(1-x)) simplifies exactly to the sourceGF, proving every n>=0, includingorigin1. Replace (-1)^n byexp(i*pi*z), entire withfixedupperlog. Five coefficient comparisons perrow are indexingdiagnostics, notproofs orindependentlatticeenumeration. No uniquenessclaim.

## gamma-binomial
B(u,v)=Gamma(u+1)/(Gamma(v+1)Gamma(u-v+1)) matchesbinomial(u,v) atnonnegativeinteger u,v inrange; reciprocalGamma treatsbinomialzero cases byanalytic zeros. For perforationpatterns source exactintegerformula is a(n)=1/n sum_{d|gcd(n,m)}phi(d)binom(qn/d,(n+m)/d). Becausegcd(n,m) dividesfixedm, sum overfixeddivisorsd|m and insert I_d(n)=1/d sum_{j=0}^{d-1}exp(2pi*i*j*n/d). FiniteFourierorthogonality gives1exactlywhen d|n and0otherwise. For allactualn>0 the numeratorGammaargumentsqn/d+1 arepositive; inactive sectors arefinite, with reciprocalGamma zerosallowed. Thus everyinteger identity is preserved, not inferredfromsamples. Gamma numeratorpoles lieamongnonpositive multiples1/24 for q=2,3,4 andd|m,m<=4; removeall suchpoints, including rationalpole0. Thisdomaincontainsi andallactualpositiveindices. FiniteFourierexponentials areentire andrequire no additionalvariablelog. Theprogram's divisor conventionk|b retained evenwhere7229 discussesanalternativetheoreticalcount; no exactpublication ornoveltyclaim.

A007226/7228 separately haveexplicitfull-indexformula(q-1)*binom(qn,n)/(n+1),q=3,4, includingn0=2or3. Gamma quotient(q-1)Gamma(qz+1)/(Gamma(z+2)Gamma((q-1)z+1)) holomorphicRe z>-1/q, no powersorbranches, agreesbyfactorialidentity foralln>=0. This doesnotpatchthe1/zpatternformula at0 or relyonemptydeterminantnormalization.

Allnewrecords remainprovisional forliterature/selection. No arbitraryentireinterpolation, generalnonexistence ormanuscriptclaim. Sources arepinnedfullOEISexports; primaryreferencecontentsnotread unless explicitlynoted.

## super-ballot
For A007272 duplicationGamma(2z+1)=4^z Gamma(z+1/2)Gamma(z+1)/sqrtpi convertsdefiningfactorialratio to60*4^z Gamma(z+1/2)/(sqrtpi Gamma(z+4)). All n>=0 preserved including10at0;Re z>-1/2 containsi andalln, real log4 fixed. Beta-integralrepresentationisconsistentbut intrinsicselectionnotaudited.

## cyclotomic
Phi1155hasdistinctprimitive1155throots r_k, gcd(k,1155)=1,constant1,positive degree480. Thus1/Phi1155 properpartialfractions=sum c_k/(1-x/r_k) with c_k=-1/(r_k Phi1155prime(r_k)). Formalgeometriccoefficientidentity provesEVERY n>=0, notonlythe6diagnostics. UsefixedLogr_k=2pi*i*k/1155 and exp(-zLogr_k), finiteentiresumwithF0=1. No zero roots orrepeatedpoles; polynomialgcdcheckedexactly. This is a structuralrational continuation, not arbitraryfiniteFourierfit.

## elementary
A007283 followsdefining3*2^n, use3exp(zlog2); no secondaryincorrectbinomialsumneeded. A007290 factorialcancellation2binom(n,3)=n(n-1)(n-2)/3 covers requiredn0,1,2zeros. A007291 polynomialp(n)=n(n-1)(11n²-13n+3)/6 coversactualn>=2; exactsum p(n+2)x^n computed by(xd/dx)^k(1/(1-x)) equalsshiftedGF(7+28x+9x²)/(1-x)^5. ThusGFconstant7mapsactualn2, not0. A007310 n=2k+1 gives6k+1,n=2k+2 gives6k+5; these enumerateallpositive1or5mod6 in order. Entireparityexpressionwithfixedupperlog(-1) followsallindices.

## shifted-sech
X densitysech(pi*t/6)/6 hasMGFsec(3u) for|Re u|<pi/6 byEulerbetaintegral substitution exp(pi*t/3). Complexshifts X+-ia multiplyMGFbyexp(+-iau). Hence difference/(2i) gives sin(au)sec(3u), sum/2 givescos(bu)sec(3u). The recordedmomentfunctional with(a,b)=(1,2) or(2,1) equals eachdefiningEGF atEVERYinteger derivative, includingn0=1 andn1=a. For complexz useexp(zLog(t+-ia)) withprincipalLog, well-definedoffrealaxis, |base|>=a>=1. Oncompactz sets absolutevalueboundedbyconstant*(1+|t|)^M; logarithmicderivativesabsorbedbyslightlyhigherpolynomial. Exponentialsechdecay givesuniformintegrabledominants, soentireF. This is a structuralcomplexmoment, not the nonholomorphic Re/Imofproposedcomplexformula and not arbitraryinterpolation. No uniquenessaudit.

## rational
Definingorder3recurrence forA007307/7309 witha0=0,a1=1,a2=c givesGFx(1+cx)/(1-x²-x³), c2/4. Denominator simple nonzeroroots (gcdchecked), numeratorproper. Partialfractionsc_r=-P(r)/(rQ'(r)) proveallcoefficientsforalln>=0; finitefixedLogrootpowersgiveentireextension. Initialvaluesandrecurrencealsocharacterizetheintegersequencebyinduction.

## noncrossing-gamma
ForA007297 sourceexacttwo-steprecurrence is A(n)a(n)+36(n-1)a(n-1)-B(n)a(n-2)=0, A=n(n-1)(3n-4), B=12(3n-8)(3n-1)(3n-7). SetU(n)=4^(n-1)Gamma(3n/2-1)/(Gamma(n/2+1)Gamma(n)), V(n)=4^(n-1)Gamma((3n-1)/2)/(Gamma((n+1)/2)Gamma(n+1)). Gammafunctionalrelationsgive U(n-1)=nV(n)/(3(3n-5)), V(n-1)=nU(n)/(4(3n-4)), U(n-2)=n(n-1)U(n)/(12(3n-4)(3n-8)), V(n-2)=n(n-1)V(n)/(12(3n-5)(3n-7)). Substitution shows coefficients ofU andV vanishidentically (checkedasrationalidentities). Forn>=3 denominatorsnonzero; U(1)-V(1)=1 andU(2)-V(2)=1. Thusallintegersequencevaluesfollowbyrecurrenceinduction, nofit. PossibleGamma numeratorpoles are amongz=k/3,k<=2; reciprocalGammasentire. Removingthesepoints givesholomorphicdomainincludingi andallactualpositiveintegers, real log4.

## shifted-catalan
ForA007317, Catalanmoments ofMarchenko-PasturY on[0,4] shiftedtoX=1+Y give J(k)=sum_j=0^k binom(k,j)Catalan(j), densitysqrt((5-t)/(t-1))/(2pi) on[1,5]. Sourceactualoffset1 means a(n)=J(n-1), also shownbyGF xM(x)=(1-sqrt((1-5x)/(1-x)))/2; auxiliaryGFadds1 atunused0. RecordedF(z)=J(z-1) matchesa1=1,a2=2, allindicesbybinomialtheorem. Sincepositivecompactintervalboundedaway0 andendpointdensityintegrable, logarithmicparameterderivatives uniformlyboundedoncompactz sets: entire. Sourceoffset0momentformula not blindlyusedatn1.

## quartic-residues
A007333's four source formulas specify all integer residues, with actual n>=1. The finite Fourier projector I_r(n)=1 if n=r mod4 and 0 otherwise, by the geometric sum. Therefore its polynomial-Fourier sum equals the appropriate quartic at every actual integer. Each summand is entire. No eventual recurrence or initial-value interpolation is needed: the formulas give zero at actual n=1 through8 and 4 at9. These are routine formulas from the pinned entry, not a new proof of Owens' graph bound or a primary-publication audit.

## contracted-cayley
A007334 defines a(n)=2 n^(n-3) for n>=2 via contracted complete-graph spanning trees. The fixed principal logarithm is analytic on C\(-infinity,0], contains i and every actual integer, and equals real log n at positive n. Thus 2exp((z-3)Log z) recovers every actual term, including n2=1. Offset-zero forest/EGF descriptions use a reindexed sequence and are not imposed here. No uniqueness assertion.

## factorial-subtraction
A007339 is n!-n^3 for all n>=0. Gamma(z+1)-z^3 is holomorphic in Re z>-1, and Gamma(n+1)=n! by its recurrence and Gamma(1)=1. It recovers a0=1 and all later terms. This is a routine full-index formula with no variable branch or exceptional patch; no selection or novelty audit.

## constant
A007395 is defined to be all2, at every actual n>=1. The constant entire function2 gives each value; other interpretations and their exceptional primes are not used. No uniqueness audit.

## calkin
Use the exact defining identity in A007403 for every n>=0. The central binomial coefficient equals 4^n Gamma(n+1/2)/(sqrt(pi)Gamma(n+1)), by Gamma recurrence/duplication (or induction from n0). Substitution gives the recorded formula. Gamma(z+1/2) has no poles in Re z>-1/2, reciprocalGamma is entire, and powers2 use real log2. At z0 the first term is1 and second is0. Hence this full-index formula includes the actual origin and i. Calkin's original proof was not re-read: this is the pinned OEIS exact identity, not independent enumeration.

## dowling
Expand exp(x+(exp(2x)-1)/2)=exp(-1/2) sum_(k>=0) exp((2k+1)x)/(2^k k!). This expansion and all x derivatives converge locally uniformly. Coefficient comparison gives every actual integer moment including n0=1. For z in a compact set, |(2k+1)^z| is at most a fixed power of(2k+1); the factorial denominator dominates it and every logarithmic derivative. Thus the recorded series is entire in z. The bases are positive and use real logarithms. The moment formula is already stated in the source. No uniqueness or new literature claim.

## reciprocal-sine
The coefficient of x^n in e^(-x)sin x is Im((-1+i)^n)/n!. For n=0mod4 this is0, and the sequence prescribes0 instead of reciprocal. For other n its reciprocal, multiplied by 2^(n/2)/n!, has the exact8-periodic values c=[0,sqrt2,-1,sqrt2,0,-sqrt2,1,-sqrt2]. This follows directly from (-1+i)=sqrt2 exp(3pi i/4); it is not a sampled period. Fourier projectors recover c at every integer, so Gamma(z+1)2^(-z/2) sum c_r I_r(z) matches every term, including a0=0. It is holomorphic Re z>-1 and includes i; the log2 is real. No arbitrary initial-term adjustment.

## berstel
The defining recurrence and a0=a1=0,a2=1 imply Q(x)A(x)=x² exactly, Q=1-2x+4x²-4x³. Its constant term is1, and gcd(Q,Q')=1 (checked exactly), so all poles r are nonzero and simple. Partial fractions x²/Q=sum_r[-r/Q'(r)]/(1-x/r). Coefficient extraction proves every n>=0, with no polynomial quotient since numerator degree2<degree3. Fixed principal logs of roots give entire exponentials exp(-zLog r). This recovers the recurrence initials as well as all later terms. No uniqueness inference from the finite samples.

## imaginary-motzkin
Let X have semicircle probability density sqrt(4-t²)/(2pi) on[-2,2], with moments E X^(2j)=Catalan(j), odd moments0. The moments M_k=E(-1+iX)^k are the Motzkin moment polynomials with parameters a=-1,b=-1, either by binomial expansion or their quadratic moment generating equation M=1-xM-x²M². The branch M(0)=1 gives xM=(-1-x+sqrt(1+2x+5x²))/(2x), the exact A007440 sourceGF. Thus a(n)=M_(n-1) for every actual n>=1, including1,-1,0; unshifted source alternatives are not used. Define Log(-1+it) separately by principal logs on t>0 and t<0, fixing any value at t0 (a null set). Each fixed-base power is entire in z; |base|>=1 and <=sqrt5, and the chosen logs have bounded modulus. Dominated compact convergence proves that the recorded integral is entire. At integer z the two branches give the same ordinary powers, proving full-index matching. The construction is structural, not arbitrary interpolation or a nonholomorphic real-part operator. No uniqueness or novelty audit.

## seventeenth
Long division of1/17 has remainders10^k mod17. The multiplicative order of10 mod17 is16, checked exactly by 10^16=1 mod17 and proper divisor exponents1,2,4,8 not1. The16 digits are recorded in the formula and repeat from the first fractional digit0, which is the actual a0. The finite Fourier projector equals its residue indicator at every integer by the geometric sum. Hence the16-periodic Fourier formula is entire and matches every actual term; no isolated origin correction.

## reciprocal-cosine
The x^n coefficient of exp(-x)cos x is Re((-1+i)^n)/n! =2^(n/2)cos(3pi n/4)/n!. For n=2mod4 it is0 and the sequence prescribes0. Otherwise its reciprocal has normalized8-periodic values c_r=1/cos(3pi r/4), namely[1,-sqrt2,0,sqrt2,-1,sqrt2,0,-sqrt2]. Fourier projectors reproduce these exact values for all integers. Gamma(z+1)2^(-z/2) times this projector sum is holomorphic Re z>-1, including i and every n>=0, with a0=1. All powers use fixed real log2.

## neighbor-recurrence
For A007455 and A007481 the exact recurrence a(n)=3a(n-2)+2a(n-4), n>=4, with their respective initials[1,1,3,5] and[1,2,3,7] gives Q=1-3x²-2x⁴ and respective numerators1+x+2x³,1+2x+x³. These are proper rational functions. Q(0)=1 and gcd(Q,Q')=1, so roots are nonzero and simple. Partial fraction coefficients are -P(r)/(r Q'(r)); fixing principal logs gives entire coefficient-index exponentials, recovering all initial and subsequent terms by exact coefficient extraction/recurrence induction. The source exact recurrence is used, not a fit to data or a new independent graph enumeration.

## finite-egf
For A007465, the shifted triangular input has EGF exp(x)(1+2x+x²/2). Squaring for exponential convolution gives exp(2x)(1+4x+5x²+2x³+x⁴/4). For each fixed k, n![x^n]x^k exp(2x)=2^(n-k) n^(falling k), interpreted as0 for n<k by the polynomial falling product. This proves the recorded degree4 polynomial times2^z at every n>=0, including a0=1. For A007466 the explicitly stated exact source formula uses actual index n>=1; it is already a finite polynomial times2^n, with n1=1. Its offset0 EGF is a reindexing, not an extra required n0. Both recorded formulas are entire with real log2; no uniqueness audit.

## binet-three
The exact source recurrence for A007482/83/84 is a(n)=3a(n-1)+2a(n-2), with initials recorded individually. Roots alpha=(3+sqrt17)/2>0 and beta=(3-sqrt17)/2<0 are distinct and nonzero. Solving the two initial equations gives cplus=(a1-a0 beta)/(alpha-beta), cminus=(a0 alpha-a1)/(alpha-beta). Fixed real log alpha and upper log beta=log(-beta)+i pi give entire exponentials. At every integer they equal ordinary root powers; recurrence induction proves the full sequence, including actual n0. No rounding approximation is used.

## tribonacci
A007486 starts at n1 with1,3,4. The exact recurrence gives proper GF x(1+2x)/(1-x-x²-x³), with optional auxiliary a0=0. Nonzero simple poles are checked by constant term and derivative gcd. Partial fractions yield the recorded entire formula with fixed principal root logarithms, reproducing every actual n>=1 by coefficient extraction. No required origin has been added to the sequence.

## ninth-power
For the recorded A007487 polynomial p, exact symbolic expansion gives p(z)-p(z-1)=z^9 and p(0)=0. Telescoping yields p(n)=sum_(k=1..n)k^9 for every n>=0. The polynomial is entire and includes i and the required origin0. Samples are diagnostics only.

## factorial-sum
For A007489, finite geometric summation gives t(t^n-1)/(t-1)=sum_(k=1..n)t^k for every integer n>=0, with the quotient continuously extended at t1. Integrating against exp(-t) gives sum_(k=1..n)Gamma(k+1)=sum k!, including n0=0. Define complex t^z using real log t for t>0. Near t0 the integrand is O(t^(Re z+1)+t), locally integrable for Re z>-2. Near1 the difference quotient is removable and analytic in z; at infinity exponential decay dominates polynomial and logarithmic factors uniformly on compact z sets. Hence the full combined integral is holomorphic Re z>-2, including i and all actual n>=0. It is never split into two divergent integrals or assigned arbitrary principal values. No uniqueness claim or primary literature audit.

## fibonacci-parity
The fixed-log Binet function B(z) is entire and equals Fibonacci(n) for every integer n by the characteristic recurrence and initials0,1. For A007492 subtracting exp(i pi z) recovers its defining Fibonacci(n)-(-1)^n at every actual n>=1; an incorrect secondary printed recurrence is not used. For A007494 sorted residue enumeration gives a(2k)=3k,a(2k+1)=3k+2, exactly (6z+1-exp(i pi z))/4 at integers, including a0=0. For A007502 its exact defining formula B(z)+(z-1)B(z-1) matches all actual n>=1. All are entire with fixed upper logs for negative characteristic roots; auxiliary offset0 GF comments do not change actual index1.
