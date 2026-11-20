# Shared first-pass arguments, November20

Protocol breadth-first-v1, methodology2/scoring2. Structural transformations below use the exact unconditional integer identities or definitions in the full pinned source exports. They do not independently reprove every alternate enumeration. Conjectural/fitted expressions do not qualify. All literature/selection audits are deferred, all investigations provisional except obsolete records; no novelty or intrinsic uniqueness claimed.

## polynomial
Fixed-lower binomials are finite falling factorial products divided by factorials. Substitution of z into A005732's DEFINING sum gives an entire polynomial, whose values equal the definition for every actualinteger n>=3, includinga3=1. Numerical diagnostics are indexing checks only.

## rational
For any recorded proper rational H with denominator nonzero at0, perform the unique exact partial-fraction decomposition H(x)=sum_{lambda,j} c(lambda,j)/(1-lambda*x)^j. Define R_H(w)=sum c(lambda,j)*Product_{r=1..j-1}(w+r)/(j-1)!*exp(w*Log(lambda)), empty product1. Roots lambda are nonzero reciprocal poles, with logs fixedArg(-pi,pi], upper negative log. Repeated poles are allowed. Binomial theorem gives R_H(m)=[x^m]H for EVERY m>=0. Entire in w. Remove the actual onset factor x^s FIRST, then prove H proper; a polynomial part cannot be silently discarded. Source rational identities are unconditional, including correctedA005746. Domain/branch prescription selects a construction, not a uniqueness theorem.

## rational-gamma
A005769 pairs (1-2sqrtx)^2(1+2sqrtx)^2=(1-4x)^2 and(1+sqrtx-x)^2(1-sqrtx-x)^2=(1-3x+x²)^2, so the statedGF is x^4 H(x)-2x^4(1-4x)^(-3/2), with proper H specified in ledger. All required n>=6 have m=n-4>=2. Generalized binomial theorem gives[x^m](1-4x)^(-3/2)=4^m Gamma(m+3/2)/(Gamma(3/2)Gamma(m+1)). The recorded Gamma expression therefore recovers ALL actual indices, not just a tail excluding required terms. Numerator poles are z=5/2-m,m>=0, all half integers; exclude this discrete set. Its complement is a connected holomorphic domain containing i and all n>=6. log4 real; Gamma single-valued. A005768, whose shifted rational part is improper and requires lower indices2,3, remains a candidate rather than receiving this argument by analogy.

## fourier
Bessel's Fourier identity I_j(2t)=(1/pi)Integral_0^pi exp(2t cos theta)cos(j theta)dtheta follows by Laurent expansion exp(t(x+x^-1)) and coefficient extraction. Hence exp(t)(I1(2t)+I2(2t)) has nth exponential coefficient (1/pi)Integral(cos theta+cos2theta)(1+2cos theta)^n dtheta. This is precisely the unconditional A005774 EGF, including n0 coefficient0 and n1 coefficient1. Complex powers use positive real log and upper log on negative bases. At theta2pi/3 the base has a simple zero. Thus the integral and all z derivatives converge locally uniformly on Re z>-1; it is holomorphic there, containing i and every n>=0. This is coefficient INDEX continuation derived from the EGF, not merely analytic EGF-variable substitution. The shifted EGF ofA005775 is not promoted by this argument.

## gamma

Fixed-dimensional Catalans are exactly Product_{j=0..k-1}j!*(kn)!/Product(n+j)! for k3,4,5. Gamma(m+1)=m! proves all n>=0 includinga0=1. Numerator poles lie at Re z<=-1/k, so the recorded half-plane contains i. A005807's adjacent Catalan sum reduces algebraically to(5n+4)(2n)!/[n!(n+2)!]. A005809/10 are DEFININGbinom(kn,n), so Gamma(kn+1)/(Gamma(n+1)Gamma((k-1)n+1)) recovers all integers and same domains. Standard Gamma is single-valued; no intrinsic uniqueness asserted. A005790's EGF minus1 is not used, because its constant would disagree with the actuala0.

## secant

The probability density dmu(t)=dt/[2cosh(pi*t/2)] has MGFsec(s) for |Re s|<pi/2: u=exp(pi*t) converts it to(1/pi)Integral_0^infinity u^(s/pi-1/2)/(1+u)du=1/cos s by Euler beta reflection. Thus its even2j moment is the positive secant Euler numberA000364(j). Expanding((1+t²)/2)^n gives exactly A005799's finite binomial sum. Base>=1/2 and exponential density tails dominate all compact z-sets, including log derivatives, so this moment function is entire. Similarly expanding[t²(1+t²)^2/36]^n gives exactly A005800's sum of Euler moments of orders2(n+j), j0..2n. Its sole zero is quadratic at0, so local integrability of complexpowers/logderivatives holds Re z>-1/2; tails exponential dominate any polynomial power. This connected half-plane includes i and every n>=0, witha0=1. Real positive logarithms; no negative-base branch. These are routine binomial moment constructions, no new theorem/novelty or selection audit claimed.

## exponential

For A005803 the defining formula is2^n-2n for every n>=0. Replacing2^z byexp(z log2), real log, is entire and includesa0=1,a1=a2=0. No exceptional correction.

## catalan-parity

A005817's floors give C_m*C_(m+1) at evenn2m and C_(m+1)^2 at oddn2m+1. With C(w)=Gamma(2w+1)/(Gamma(w+1)Gamma(w+2)), both sector formulas stored in ledger are holomorphic Re z>-1 and regularat0. Projectors(1±cos pi*z)/2 select exactly these values for every nonnegative integer. E(0)=C0*C1=1. All Gamma arguments are handled as meromorphic functions; no varying floor at complex arguments or arbitrary interpolation.

## recurrence

For A005822/24 the exact proper rational generating functions are recorded. For A005825/26/27, use the DEFINING order4 recurrence and source's distinct firstfour terms. Let Q(x)=1-5x+10x³-4x⁴. Multiplication by sum a(n)x^n leaves numerator P(x)=(Q(x)*sum_{j=0..3}a(j)x^j) mod x⁴. Every coefficient n>=4 vanishes by recurrence, so P/Q is an all-index identity, not a fit. Deg P<4, Q0=1; rational transform applies. A005818's rational function has an improper part after shift and the linear tail failsfirst3; it remains candidate.

## chebyshev

For A005828 let c=log(4+sqrt15)>0. cosh c=4. The identitycosh(2w)=2cosh(w)^2-1 proves by induction that a(n)=cosh(c*2^n) for every n>=0, includinga1=31. Defining2^z=exp(z log2) yields an entire function of z. No arbitrary complex iteration selection or uniqueness theorem claimed.

## ordered-moment

A005840's EGF is (1-t)e^t/(2-e^t)=(1-t)sum_{k>=1}2^-k e^(kt) near0, so a(n)=sum_{k>=1}2^-k(k^n-n*k^(n-1)) for n>=1; at0 the same formula with zero secondfactor gives sum2^-k=1. Thus its stored complex-power sum recovers EVERY required n>=0, includinga1=sum(k-1)/2^k=1. Positive k means no undefined zero powers or missing zeroatom. For compact z-sets, geometric weights dominate k^M and logarithmic derivatives, proving entire dependence on z. This is routine, no novelty or intrinsicselection claimed. A005843 is defininglinearpolynomial2n, not its optional sine-product identity at0.

## figurate polynomial qualification

All new figurate positives use the unconditional polynomial definitions/identities written explicitly in their records, including actualorigin values. Polynomial evaluation is entire and algebraically agrees for everyrequiredinteger. A005906 uses the correctedOctober15,2026 expression. In contrast A005893/5897/5899/5901/5903/5905 have requireda0=1 but their positive-index polynomial tails give2. Their rational GFs are improper by a constant polynomialpart-1; applying onlyproper partialfractions would discard thatorigin exception. They remain candidates, F(i)null, with no arbitrary entire finite-support repair and no claim ofgeneralnonexistence. These are routine normalization items, not newtheorem leads.

## further actual-offset qualifications

A005910's polynomial identity applies requiredn>=1; its value-6 at0 is outside the accession range. A005917 similarly hasactualoffset1 and the definingdifference n^4-(n-1)^4; no unrequiredorigin imposed. A005912/5915/5920 use unconditional polynomialidentities includingactuala0=1. The MolienGF A005916 hasdegree14/20, constant1, so the properrational theorem applies without deleting a finite-support polynomialpart. In contrast the positive-indexfactorialFibonacci candidates A005921/5922 fail REQUIREDinitialindices0/1 respectively; they remainunverified. A005911/5914/5918/5919 have the same explicit coordination-origin mismatch as the preceding candidates. No arbitrary initial-term repair, newobstructiontheorem or selectionclaim ismade.

## power-sums

Let alpha=(1+sqrt5)/2,beta=(1-sqrt5)/2. The Fibonacci/Lucas characteristic recurrence andseeds give B(k)=(alpha^k-beta^k)/sqrt5 and L(k)=alpha^k+beta^k for EVERY integerk>=0. For fixedpowerr, thebinomial theorem gives B(k)^r=5^(-r/2)sum_{j=0..r}(-1)^j binom(r,j)(alpha^(r-j)beta^j)^k; for L omit5factorandalternatingsign. Everybase lambda isnonzero real. Summingk1..n gives G_lambda(n)=lambda*(lambda^n-1)/(lambda-1), withG_1(n)=n. Use fixedreal logforpositivebases andupperlogfornegativeones todefine entireG_lambda(z); root1handledexactly, so no0/0. Finitebinomialsum proves EVERYrequiredpartial-suminteger, includingA005968a0=0 and otherrowsactualoffset1first1. This avoids sourceGFs whoseprintedconstant maybelabeledatfirstactualtermratherthann0. The generalidentityproves thesefinitefamilies, notindependentenumeration. Numericaldiagnosticsmerelycheckonset. A005945usesunconditionalsourcepolynomial; A005946GF=x*H with properHdegree3/5, soR_H(z-1)recoversalln>=1.
