# Shared all-index arguments, breadth-first-v1

Proof scope: exact continuation of source integer identities; independent enumeration, literature and intrinsic uniqueness deferred. Small checks diagnose offsets only.

## rational-parity
For a polynomial p(n), sum p(n)y^n is obtained by applying p(y d/dy) to 1/(1-y). Replace y by -y for (-1)^n q(n). Subtract any terms below actual offset, divide by y^shift when the displayed GF has shifted exponents. header.py verifies these rational identities exactly, not by samples. Thus equality of Taylor coefficients proves every integer identity. Replace parity by exp(i*pi*z); resulting finite exponential polynomial is entire. This includes repeated poles without simple-pole assumptions.

## defining-polynomial
Use the exact defining polynomial, finite-binomial algebra, or source finite sum. Products of finitely many linear factors define polynomial binomials. For A006008 the twelve rotations of a tetrahedron have cycle index (x1^4+8*x1*x3+3*x2^2)/12, giving (n^4+11n^2)/12 by Burnside. A006007/A006011 displayed GFs are shifted; the defining polynomials retain initial zeros.

## cube-trail
Q_n has n*2^(n-1) edges. Even n gives even degrees and a connected Euler circuit. For odd n all 2^n vertices are odd; leaving a trail with at most two odd endpoints requires deletion of at least 2^(n-1)-1 edges. Delete all but one edge in a coordinate perfect matching: two even-degree Q_(n-1) copies joined by a bridge remain, connected with exactly two odd vertices. Euler's criterion attains the bound, including n1. Q_0 singleton separately gives length0, also the displayed formula value. This proves the full parity expression in header.py.

## gamma
Gamma(m+1)=m! proves the displayed factorial and binomial ratios at every actual nonnegative integer. A005990 actual offset1 and first0; A006013 offset0 and first1. Domains stated avoid numerator Gamma poles and contain all actual indices and i; no logarithm branch introduced.

## binet
The two roots 2+-sqrt2 are positive and solve r^2-4r+2=0. Their averaged nth powers satisfy recurrence and both initial values; induction gives all n>=0. Real logarithms give entire z-dependence. No unrestricted uniqueness claim.

## gaussian-factorial
For T normal with mean mu and variance v>0, X=exp(T), E[X^k]=exp(k*mu+k^2*v/2). Expanding (X)_n=sum_k signedStirling1(n,k) X^k proves the OEIS finite sum at every n>=0. Gamma(X+1)/Gamma(X-z+1) is entire in z for each X>0. On every compact z-set, the uniform Gamma-ratio bound for large positive X is at most C(1+X)^M, integrable for a lognormal X; bounded X is controlled by reciprocal-Gamma continuity. Dominated holomorphic integration therefore proves the Gaussian integral entire in z. At n0 integrand1 and expectation1. v=log2,mu=-v/2 gives A006024; v=2log2,mu=-v/2 gives A006025. Moment-indeterminacy/intrinsic selection is not resolved by this construction.

## gamma-tail
For actual n>=0, the defining sum is (n!)^2 sum_{j=0..n}1/(j!)^2. Subtract the tail sum_{k>=0}1/Gamma(n+2+k)^2 from I0(2)=sum_{j>=0}1/(j!)^2. Reciprocal-Gamma tail is entire in z by locally uniform factorial decay; multiplication by Gamma(z+1)^2 is holomorphic Re(z)>-1. In particular n0 gives1, not a shifted value. No rounded Bessel approximation is used as proof.

## elementary-exp
Coefficients of 2/(1-3x)^3 are (n+1)(n+2)3^n. For A006044 the defining expression is already a polynomial times4^(n-4); actual offset4 first6. Fix positive-base real logs; both are entire.

## recurrence
For a_n=A*a_(n-1)-a_(n-2)+B, c=B/(2-A) makes b_n=a_n-c homogeneous. Nonzero distinct roots r+/-=(A+-sqrt(A^2-4))/2 are positive for the listed A>2. With u=a1-c,v=a2-c, C=(v-r-*u)/(r+-r-),D=(r+*u-v)/(r+-r-), formula c+C*r+^(n-1)+D*r-^(n-1) agrees with initials and induction proves all n>=1. This is source recurrence plus exact algebra, not fitted spectrum.

## cubic-spectral
For monic P(r)=r^3-A*r^2-B*r+1 with distinct nonzero roots, partial fractions give x^2/(1-A*x-B*x^2+x^3)=sum_r (1/Pprime(r))/(1-r*x). Thus coefficients are sum r^n/Pprime(r), including initial0,0,1. header.py checks no repeated/zero roots. Fixed logarithms yield entire functions; negative roots choose upper log. Source recurrence proves all actual indices without requiring trigonometric/radical expressions.

## hypergeometric
A006077: (-z/3)_k*((1-z)/3)_k*((2-z)/3)_k = (-z)_(3k)/27^k. At n>=0 one of three upper parameters is a nonpositive integer, so the series terminates at floor(n/3); (-n)_(3k)=(-1)^k*n!/(n-3k)!. After multiplying by3^n, the terms equal exactly the source (-1)^k*3^(n-3k)*C(n,3k)*C(2k,k)*C(3k,k). Parametric excess sum(bottom)-sum(top)=1+z; defining 3F2 at1 converges locally uniformly on Re(z)>-1 and is holomorphic there, including i and every n>=0. No claim of intrinsic uniqueness or new special function.

## q-products
Write (a;q)_infinity=Product_{j>=0}(1-a*q^j), 0<q<1; convergence is locally uniform in a. For integer m>=0, (q;q)_m=(q;q)_infinity/(q^(m+1);q)_infinity. The Gaussian inversion identity [N,K]_Q=Q^(K*(N-K))*[N,K]_(1/Q) follows by factoring powers in every finite factor. This gives the displayed central and near-central q-product quotients exactly, including n0. Their denominators have arguments of modulus<1 on the stated half-planes, hence no zeros. For parity formulas both sectors are regular at0 so the inactive sector has no hidden pole. Cos(pi*z) selects correct integer sector without applying floor to z. For A006088, product(2+2^k,k1..n)=2^(n(n+1)/2)*(-1;1/2)_n; the quotient has possible denominator zeros only Im(z)=(odd)*pi/log2, excluded by stated strip. All positive-base powers use real logs. Products/selection are routine; no uniqueness or novelty claim.

## gaussian-binomial
The exact definition [n,K]_Q=Product_{j=0..K-1}(Q^(n-j)-1)/(Q^(K-j)-1) is a polynomial in Q^n for fixed integer K and Q>1; each denominator constant nonzero. Replace Q^n by exp(z logQ) to obtain entire continuation. For actual offset0 in A006095 the two initial zeros are also recovered. For other rows actual startK yields1. This proof does not depend on tabulated sample comparisons.

## proper-rational
For rational 1/Q(x) proper, squarefree, Q(0)nonzero, partial fractions at simple roots rho give coefficient -rho^(-n)/(rho Qprime(rho)). header verifies squarefreeness/nonzero root for A006090; all-index equality follows by Taylor expansion at0. Fixing each logarithm gives a finite entire exponential sum. No simple-root assumption made for other unexamined denominators.

## self-power
A006091 uses its exact defining integer n^n-n+1 and the principal logarithm on the slit plane; all actual n>=1 and i lie there. A006125 and A006127 use their exact defining exponentials with positive real log2, giving entire functions.

## signed-lognormal
With T normal(mean=-log2/2,variance=log2), E[X^k]=2^(k*(k-1)/2) for X=exp(T). Binomial expansion proves E[(X-1)^n] equals the defining inverse-binomial sum for A006129 at every n>=0. For noninteger z split at X1 and fix upper log on negative X-1. Near X1 the smooth density makes |X-1|^Re(z) integrable iff Re(z)>-1; lognormal tails control positive powers at infinity and near X0 the base tends-1. Uniform compact domination proves holomorphy on this half-plane, containing i and all actual n. At n0 integral1, n1 E[X]-1=0. No claim of unique interpolation or moment determination.

## generalized-binet
For recurrence a_n=a_(n-1)+c*a_(n-2), initials1,1, roots r+/-=(1+-sqrt(1+4c))/2 give (r+^(n+1)-r-^(n+1))/(r+-r-). Initial checks and induction prove all actual n>=0. Fix real positive log and upper negative log to obtain entire functions. Any conflicting product comment is unnecessary.

## compact-moments
For A006134, central binomials are pi^-1 integral_0^pi (4cos(theta)^2)^k dtheta. Sum k0..n and use finite geometric sum (t^(n+1)-1)/(t-1); t1 value n+1 removable. For Re(z)>-1 the integral is holomorphic by domination near t0; every integer including0 follows exactly. For A006139, average (2+2sqrt2*cos(theta))^n yields source EGF exp(2x)I0(2sqrt2*x) (or central coefficient); binomial expansion proves all n. The base has simple zeros, so upper-log powers give locally dominated holomorphic integrals Re(z)>-1. Neither formula uses an arbitrary interpolation or an index-dependent contour.

## generalized-initials
For A006138 recurrence roots r+/-=(1+-sqrt13)/2 with initials1,2, coefficients (2-r-)/(r+-r-) and (r+-2)/(r+-r-) give the exact solution by induction, including n0. Fixed upper log gives entire dependence.

## repeated-rational
A006148 GF numerator degree20, denominator degree36, so proper. Its poles at reciprocal roots of unity have multiplicities16,6,4,4,3,3 as recorded (sum36). Expand H_lambda=(1-lambda*x)^m R at x=1/lambda. The coefficient of (1-lambda*x)^(-j) is (-1/lambda)^(m-j)*H_lambda^(m-j)(1/lambda)/(m-j)!. Taylor coefficients of (1-lambda*x)^(-j) equal binomial(n+j-1,j-1)lambda^n for every n>=0. This proves recorded derivative formula and includes origin1. Finite sums of polynomial times fixed exponential are entire; no simple-pole assumption.

## dyck-gamma
Source exact factorial products for m3,4,5 nested Dyck paths become constant*Product_j0..m-1 Gamma(2z+2j+1)/Product_j0..2m-1 Gamma(z+j+1). Gamma factorial identity proves every integer and n0 constants give1 exactly. Re(z)>-1/2 avoids numerator poles and contains i; denominator reciprocal Gamma is entire. No noninteger-size determinant asserted.

## laplace-mixture
For x real sufficiently near0, 1/(2-x-exp x)=Integral_0^infinity exp(-2t)*exp(t*x)*exp(t*exp x)dt. Expand final exponential as sum t^k exp(kx)/k!, positive at x0. Therefore mu is the positive measure with contributions exp(-2t)t^k/k! at y=t+k; total mass sum1/2^(k+1)=1. It has finite exponential moment at sufficiently small positive x, so every positive power integrable. Near y0 only k0 occurs, density exp(-2y), giving negative moments down to Re(z)>-1. Dominated differentiation/holomorphic integration proves Mellin transform analytic there and integer moments exactly EGF derivatives. In particular a0=1, no missing atom at0.

## nested-binet
Standard Fibonacci Binet F_m=(phi^m-psi^m)/sqrt5 and Lucas L_m=phi^m+psi^m, psi=-1/phi, substituted in defining identity for A006172 prove all actual n>=0. Each power uses fixed upper log psi, including exponent2z+1, and parity exp(i*pi*z); finite exponential sum is entire and a0=4. This does not resolve any broader uniqueness question.

## six-fourier
For integer n, (1/6)sum_j0..5 exp(2*pi*i*j*(n-r)/6) equals1 iff n=r mod6 and0 otherwise by a finite geometric sum. This recovers the exact source residue-polynomial identities A006185 for every actual n>=3 and first1. Entire dependence follows from finite polynomial/exponential sums.

## proper-rational-numerator
For proper N/Q with squarefree Q and Q(0)nonzero, partial fraction residues are N(rho)/Qprime(rho). The coefficient identity is -sum_rho N(rho)*rho^(-n)/(rho Qprime(rho)). The common Q for A006189/191/192 has no repeated/zero roots (exact gcd checked); every actual coefficient follows from source GF. Fix logarithms once for entire interpolation. Small coefficient diagnostics do not replace this all-index partial fraction identity.

## bronze-binet
Roots(3+-sqrt13)/2 solve r^2-3r-1=0. Difference of nth powers over sqrt13 has initial0,1 and the defining recurrence of A006190. Induction proves all n>=0; fixed upper negative log makes the chosen continuation entire.

## euler-shifts
Let E_n be coefficients n![x^n](sec x+tan x). Classical partial fraction expansions sec x=(4/pi)sum_{k>=0}(-1)^k*(2k+1)/((2k+1)^2-(2x/pi)^2) and tan x=(8x/pi^2)sum_{k>=0}1/((2k+1)^2-(2x/pi)^2), uniformly on compact sets away from poles (sec sum paired/alternating), give E_(2m)=2^(2m+2)*(2m)!*beta(2m+1)/pi^(2m+1) and E_(2m+1)=2^(2m+3)*(2m+1)!*(1-2^(-2m-2))*zeta(2m+2)/pi^(2m+2). beta is the entire Dirichlet L-function for character mod4. The recorded cosine parity synthesis reproduces both integer formulas. For Re(w)>-1/2, Gamma(w+1) has no pole; zeta(w+1)'s sole pole w0 is cancelled by1-cos(pi*w), giving removable value E0=1 (beta1=pi/4). Thus E(z+2)-E(z) and3E(z+2)-E(z) are holomorphic on this half-plane and match source identities exactly, including0. No uniqueness claim.

## stirling-fixed
S(m,3)=(3^m-3*2^m+3)/6 for integers m>=1, from inclusion-exclusion of surjections onto3 labeled boxes. Actual n>=4 gives m=n-2>=2; substitution into12S(n-2,3)+1 proves the displayed entire exponential polynomial and first1. No values below actual offset required.

## source-exp
Use the exact defining/source integer expression (A006235 prism formula including n1 and n2 multigraph convention; A006236 power product; A006253 rational-GF spectral coefficient formula). Positive bases receive real logs, parity receives upper log, and z/z+2 receive principal logs on the stated slit plane. These formula identities prove every actual integer term; no unused small-index value is imposed.

## newton-log
For A006237 take logs of the exact positive spanning-tree product. S(z)=sum_{k>=1}binomial(z,k)log k agrees with finite sum at every integer n>=0 since polynomial binomial(n,k) vanishes k>n. For z in any compact subset of Re(z)>-1, reflection/asymptotics give binomial(z,k)=(-1)^k*k^(-z-1)/Gamma(-z)*(1+O(1/k)) uniformly, with reciprocal Gamma entire (including integer zeros). The remainder times log k is absolutely summable; summation by parts gives locally uniform convergence of the leading alternating series because k^(-z-1)log k tends0 and its first difference is O(k^(-Re(z)-2)log k). Hence S is holomorphic on this half-plane. Exponentiation gives the recorded nonzero function. At0 finite sum0 and2^0-1-0=0, so a0=1; at every n this is exactly original product. This is a specific convergent Newton transform of the structural logarithmic product, no unrestricted uniqueness claim.

## exponential-factorial
For T~Exp(1), E[T^k]=k!. Expanding falling factorial(T)_n=sum signedStirling1(n,k)*T^k gives the exact source sum for A006252. Gamma(T+1)/Gamma(T-z+1) is entire in z; on compact z-sets it is uniformly O((1+T)^M) as T tends infinity, integrable against exp(-T). Bounded T uses reciprocal-Gamma continuity. Holomorphic dominated integration proves entire continuation, including n0=1. This reuses the Gaussian falling-factorial proof with a different measure.

## cubic-iteration
If a=t+t^-1, then a^3-3a=t^3+t^-3. The positive bases5+2sqrt6 and99+70sqrt2 have reciprocals5-2sqrt6 and99-70sqrt2; their sums are10 and198. Induction proves a(n)=t^(3^(n-1))+t^(-3^(n-1)) for all actual n>=1. Nested real-log exponentials are entire in z, so no abstract fractional-iteration choice is needed.

## gauss-binomial
At integer n>=0,2F1(1,-n;2n+2;-2) terminates. Multiply each term by binomial(3n+1,n); factorial cancellation gives2^k*binomial(3n+1,n-k), k0..n, the exact source finite sum. Thus the Gamma ratio times Gauss function proves every integer identity including0. For Re(z)>-1/2 the lower parameter2z+2 has real part>1 and avoids nonpositive integers; the numerator Gamma has no poles. The fixed argument-2 lies off Gauss's principal cut[1,infinity), so analytic continuation in argument and parameter holomorphy give the stated domain containing i and all actual n.
