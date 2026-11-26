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
