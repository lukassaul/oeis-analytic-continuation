# Structural review, 2026-11-13

Methodology 2, scoring 2. These are routine catalogue constructions, not new-theorem claims. Exact identities below prove agreement at every integer in the actual OEIS offset, independently of the finite computational checks. Numerical values at i are illustrative only. All powers of a positive real constant use its real logarithm.

## Arithmetic gamma products

For a positive integer a and real b with a+b>0 define

Q(a,b;z) = (2*pi)^((1-a)*z/2) * a^(a*z*(z+1)/2+(b-1/2)*z)
            * product(r=0..a-1, G(z+1+(b+r)/a)/G(1+(b+r)/a)).

Gauss multiplication and G(w+1)=Gamma(w)G(w) give Q(a,b;0)=1 and
Q(a,b;z)/Q(a,b;z-1)=Gamma(a*z+b). Thus Q(a,b;n)=product(k=1..n,Gamma(a*k+b)) for every n>=0. Q is entire; quotients below are meromorphic. This fixes a standard Barnes construction, not a uniqueness theorem for interpolants. References: DLMF 5.5.6 and 5.17.1.

## A005156: VSASMs

F(z)=2^(-z)*Q(6,-1;z)*Q(2,0;z)/(Q(4,0;z)*Q(4,-1;z)).

This gives precisely the known factorial product, including the empty product a(0)=1. Kuperberg, Ann. Math. 156 (2002), 835-866, Theorem 2, proves the VSASM enumeration; the pinned entry supplies the equivalent factorial product. F is holomorphic on Re(z)>-3/4, and meromorphic on C. No branch cut is needed. F(i) is the displayed expression at i. No intrinsic uniqueness established.

## A005157: totally symmetric plane partitions

Stembridge, Adv. Math.111 (1995),227-243, proves
a(n)=product(1<=i<=j<=k<=n,(i+j+k-1)/(i+j+k-2)).
The empty product gives a(0)=1. Andrews-Paule-Schneider, Plane Partitions VI, introduction Eq.(1), gives the same formula and a further proof. Divide consecutive products and telescope over j:

R(n)=a(n)/a(n-1)=product(i=1..n,(i+2*n-1)/(2*i+n-2))
     =Gamma(3*n)*Gamma(n/2)/(2^n*Gamma(2*n)*Gamma(3*n/2)), n>=1.

Define

E(m)=2^(-2*m*m-m)*Q(6,-3;m)*Q(1,-1/2;m)*Q(6,0;m)*Q(1,0;m)
     /(Q(4,-2;m)*Q(3,-3/2;m)*Q(4,0;m)*Q(3,0;m)),
O(m)=E(m)*R(2*m+1),
F(z)=(1+cos(pi*z))*E(z/2)/2+(1-cos(pi*z))*O((z-1)/2)/2.

Pair R(2j-1)R(2j); its power of 2 is 2^(-4j+1). The Q identity therefore proves E(m)=a(2m) and O(m)=a(2m+1) at all nonnegative integer m. The cosine projectors select the appropriate parity. This is a standard finite-Fourier combination of known product continuations, not arbitrary interpolation.

At z=0 the unused O(-1/2) must be regular, rather than a zero times a pole. At m=-1/2, Q(6,-3;m) and Q(1,-1/2;m) each have one simple Barnes G zero; so do Q(4,-2;m) and Q(3,-3/2;m). Their ratio has a removable nonzero limit. All remaining factors are regular and nonzero there. R(0) has removable limit 2, by Gamma(w)~1/w. Hence O(-1/2) is removable and F(0)=1. At all positive integer z both terms are finite. At z=i all gamma and Barnes arguments with nonzero imaginary part avoid their zero/pole sets.

Domain: the meromorphic expression on C, with all removable singularities filled, excluding remaining poles of E(z/2) or O((z-1)/2). It is holomorphic on Re(z)>0 and in neighborhoods of every actual integer and of i (including z=0 by the argument above). These sets lie in the connected complement of the discrete pole set. No variable-power branch. No intrinsic uniqueness, including no claim that the finite-Fourier choice is canonical.

## A005158: half-turn ASMs

B(m)=Gamma(3*m+1)*Gamma(m+1)/Gamma(2*m+1)^2,
P(m)=Q(3,1;m)*Q(1,1;m)/Q(2,1;m)^2,
E(m)=(4/3)^m*P(m)^2/B(m), O(m)=(4/3)^m*P(m)^2,
F(z)=(1+cos(pi*z))*E(z/2)/2+(1-cos(pi*z))*O((z-1)/2)/2.

Actual offset is 1, not 0. Kuperberg proves the even enumeration; Razumov-Stroganov arXiv:math-ph/0504022, Sec.5.2, pp.25-26, derive the odd enumeration and its ratio B(m) to the even one. Together these prove the integer recurrence in the pinned OEIS entry, whose conjecture labels are outdated. Pairing its ratios gives a(2m)=(4/3)^m P(m)^2/B(m), a(2m+1)=(4/3)^m P(m)^2. The formulas also recover a(1)=1. Their finite-Fourier combination matches every n>=1; no invented a(0) is required.

Domain: meromorphic on C off the explicit gamma/Barnes quotient poles, removable points filled. All n>=1 and i are regular; positive-integer gamma/Barnes arguments in the active and inactive terms are positive, and arguments at i are nonreal. Fixed real log(4/3); no variable power branch. No intrinsic uniqueness.

## A005159: scaled Catalan numbers

F(z)=12^z*Gamma(z+1/2)/(sqrt(pi)*Gamma(z+2)), Re(z)>-1/2.
The beta integral gives
F(z)=integral(0..12,t^z*sqrt((12-t)/t)/(6*pi),dt).

Use t^z=exp(z*log(t)) with real log t. Substituting t=12u and applying B(z+1/2,3/2) proves the equality and F(n)=3^n*binomial(2n,n)/(n+1), including F(0)=1. This is a meromorphic gamma quotient beyond the initial half-plane. F(i) is the displayed gamma quotient.

Selection theorem in a stated class: among Mellin transforms of finite positive measures on [0,12], holomorphic on Re(z)>-1/2, the integer values n>=0 determine the measure. Indeed equal moments imply equal integrals of polynomials, then of continuous functions by uniform polynomial approximation, then equal measures. The density above has finite integrable mass and no atom at zero. This proves uniqueness only in that positive compact-support Mellin class, not among all holomorphic functions. Entire interpolation additions are excluded. DLMF 5.12.1 supplies the beta identity. Routine known family, no novelty.

## A005165: alternating factorials

H(z)=integral(0..infinity,exp(-t)*t^(z+1)/(1+t),dt)
    =e*Gamma(z+2)*Gamma(-z-1,1), Re(z)>-2,
c=H(0)=1-e*E1(1), F(z)=H(z)-c*exp(i*pi*z).

Use real log t and the explicit upper choice log(-1)=i*pi. Petojevic, The Function vM_m(s;a,z) and Some Well-Known Sequences, JIS5 (2002), Sec.4 Definition3, already defines the corresponding integral continuation (the PDF and OEIS disagree on the article label 02.1.6 versus 02.1.7; preserve the exact title/URL). Its numerator is t^(z+1)-(-1)^z*t. H(z)+H(z-1)=Gamma(z+1), so F(z)+F(z-1)=Gamma(z+1), and F(0)=0. Induction proves all actual n>=0, with no missed initial term. Holomorphy of the integral follows by locally uniform domination near zero and infinity. The upper incomplete gamma is entire in its first parameter at fixed lower limit1; the gamma quotient gives meromorphic extension. F(i)=H(i)-c*exp(-pi). Other odd log(-1) branches or cosine give different valid continuations; no uniqueness asserted. This is directly documented, not a new lead.

## Restricted obstructions, not general impossibility

A005152: subtract the known eventual polynomial 2z-6 from any hypothesized finite exponential polynomial sum_j P_j(z)exp(alpha_j*z). Its samples obey a constant-coefficient recurrence with nonzero final coefficient (all exp(alpha_j) are nonzero). A zero tail forces the entire sampled sequence backwards to zero, contradicting a(1)-(2-6)=4. Thus only this class is excluded. The finite prefix cannot be silently discarded.

A005171: samples of a finite exponential polynomial obey a fixed constant-coefficient recurrence. If they lie in {0,1}, finite recurrence windows and deterministic forward evolution force eventual periodicity. A nonprime indicator is not eventually periodic: for any putative period L and sufficiently large prime p, all p+kL would be prime, whereas p+pL=p(1+L) is composite. Infinitely many primes provide p. This excludes only finite exponential polynomials, not analytic continuations generally.

## Deferred routine audits and other unresolved entries

A005160: primary literature proves quarter-turn enumeration products, but this run does not finish the four-residue Barnes construction and inactive-sector pole checks. A005161: the pinned source gives explicit products and Okada Theorem1.2 proves the enumeration; full complex-index product/branch audit deferred. These are routine positive-audit opportunities, not mathematical impossibility or new research leads. A005162: the odd-size product does not specify the even subsequence. A005163: Behrend-Fischer-Koutschan's 2026 publication has a known fixed-size Pfaffian formula; its matrix size is not itself a complex-index continuation. A005164: the stated relation to totally symmetric ASMs remains conjectural in the primary abstract.

A005154: r_n=a(n)/a(n-1)^2 obeys r_n=3-2/r_(n-1)^2, n>=2, r_1=2. The positive fixed point is 1+sqrt(3). A possible future test is a Koenigs linearization of this rational map followed by a normalized solution of log a(z)-2log a(z-1)=log r(z). No domain through i, global inverse branch or uniqueness theorem has been proved; no continuation, F(i), research score or novelty claimed. Shor's linked analysis could not be fetched (403); Karlin-Oveis Gharan-Weber abstract concerns an upper bound for a different extremal count.

A005166/167: exact recurrence prefixes are rationally evaluated; eventual nonintegrality indices89/97 are OEIS-reported, not independently proved here. These are not sequences of integers for every index. A005170 is explicitly erroneous/dead and is not silently replaced by A226999.
