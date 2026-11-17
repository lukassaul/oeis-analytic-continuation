# Reusable first-pass structural arguments

Protocol breadth-first-v1; methodology2/scoring2. These arguments prove the indicated constructions, not novelty, intrinsic uniqueness or complete literature audits. Exact F(i) means substitution in the formula with the stated branches; numerical evaluation is deferred. Every record retains actual offsets and starting terms. Sources are full pinned official OEIS exports, including reference trails; cited publication contents have not been independently read in this cohort.

## rational

For each proper rational GF N(x)/Q(x) in the records, cancel common factors and define nonzero algebraic bases lambda and multiplicities m by Q(x)=Q(0) product(1-lambda*x)^m. The unique partial fractions give coefficients c(lambda,j) through the exact identity N/Q=sum c(lambda,j)/(1-lambda*x)^j. This defines the coefficients exactly, without numerical root selection. Set

F(z)=sum c(lambda,j) product_{k=1..j-1}(z+k)/(j-1)! * exp(z*Log(lambda)).

Logs have arguments in (-pi,pi], with +pi on the negative real axis. This finite expression is entire. The binomial expansion of each pole proves equality to every GF coefficient n>=0, including repeated poles. No Gamma quotient with spurious poles is used. Required actual indices are nonnegative for these entries. Diagnostics compare eight exact coefficients; those checks do not prove the GF itself.

A005232 is defined by its GF. A005247 is defined by a(n)=3a(n-2)-a(n-4) with initial2,1,3,2; multiplication gives numerator2+x-3x^2-x^3 and denominator1-3x^2+x^4. A005251's defining recurrence gives (x-x^3)/(1-x-x^2-x^4), which cancels to x(1-x)/(1-2x+x^2-x^3); its actual a0=0 is included. A005314's defining recurrence and initial0,1,2 give x/(1-2x+x^2-x^3).

For A005252, sum binom(n-2k,2k) first over n>=4k: the k-th contribution is x^(4k)/(1-x)^(2k+1). Summing the geometric series gives (1-x)/((1-x)^2-x^4). For A005253 a binary word is either all zeros, or has r>=1 runs of ones of length>=4, arbitrary boundary zeros and at least one zero between runs. Thus the GF is 1/(1-x)+sum_{r>=1} x^(4r)/(1-x)^r * x^(r-1)/(1-x)^(r+1)=(1-x+x^4)/((1-x)^2-x^5). This proves the integer identities without relying on fitted GFs.

## binet

The two positive bases for A005248 are (3+sqrt5)/2 and its reciprocal. Their power sum has initial2,3 and recurrence u(n)=3u(n-1)-u(n-2), which is Lucas bisection. A005319's bases3+/-2sqrt2 have sum6/product1; their difference divided by sqrt2 has initial0,4. A005320's bases2+/-sqrt3 have sum4/product1; multiply their difference by sqrt3/2 to obtain initial0,3. Recurrence uniqueness proves all required integers. Real logs of positive bases yield entire functions; this is not unrestricted analytic uniqueness.

## barnes

Cauchy's determinant formula applied to H(i,j)=1/(i+j-1), 1<=i,j<=n, gives reciprocal determinant product_{j=0..n-1}(n+j)!/(j!)^3=G(2n+1)/G(n+1)^4. The equality follows by separating factorial products at n, using G(w+1)=Gamma(w)G(w), G(1)=1. Thus A005249 has the recorded Barnes continuation. At n0 both factors are G(1)=1, matching the empty determinant. Standard Barnes G is entire with zeros only at nonpositive integers, so the ratio is meromorphic and certainly regular on Re z>-1/2. No intrinsic Barnes selection theorem is claimed.

## hypergeometric

The series pF(p-1) has term product (a_j)_k / (product (b_j)_k*k!) times w^k. At z=n>=0, (-n)_k terminates after n; (-n)_k=(-1)^k n!/(n-k)!. Consequently the formulas reproduce exactly the defining binomial sums of A005258/259/260/261, including n0. For the fifth powers the five signs from (-n)_k are canceled by w^k=(-1)^k. Lower parameters are fixed1, so there are no moving denominator singularities. The standard Gamma-ratio term estimate is O(k^(-1-Re(excess))) on compact parameter sets (terminating parameter values extend by analyticity). Positive real excess gives locally uniform absolute convergence and holomorphy. Excesses are1+z,1,3+4z,4+5z respectively; these prove the stated domains, all containing i and required integers. No GF-variable formula is used. A005259 has constant excess1 for all z, hence the indicated entire parameter dependence. These are routine continuations; exact publication and uniqueness remain unresolved.

## floor-parity

For A005262 the numerator7*2^(n+1)-9n-10 is congruent to1 modulo3 for even n and0 for odd n. Subtracting ((-1)^n+1)/6 from its quotient by3 therefore gives its floor. Simplifying gives (28*2^n-18n-(-1)^n-21)/6. Substituting exp(i*pi*z) for this parity term and real-log powers of2 gives an entire function with all actual integer values, including a0=1.

## polynomial

A005286 is defined by its cubic. Polynomial substitution is entire and proves all integers directly, including0.

## fixed-inversions

For n>=4 the inversion GF for permutations is product_{j=1..n}(1-x^j)/(1-x)^n. Terms j>=5 do not affect coefficient x^4. Expanding the four remaining factors gives coefficient binom(n+3,4)-binom(n+2,3)-binom(n+1,2)=n(n+1)(n^2+n-14)/24. This proves A005287 at every required integer n>=4. No smaller-size convention is imposed. A005288 is not handled this way: its polynomial tail misses actual a6 and remains a candidate only.

## gamma

A005317 is defined by half the sum of2^n and binom(2n,n). Gamma factorial identities give the recorded formula for all n>=0. The ratio is holomorphic on Re z>-1/2, a sufficient domain including i, and a0=1. Real log2 and standard single-valued Gamma fix the prescription.

## motzkin

For endpoint height h>=0, reflection of the first step crossing below0 gives the nonnegative Motzkin walk count as [x^h](1+x+x^-1)^n-[x^(h+2)](1+x+x^-1)^n. Equivalently sine orthogonality gives 2/pi integral sin(theta)sin((h+1)theta)(1+2cos(theta))^n dtheta. First-return decomposition also gives GF x^h*M^(h+1), M=1+xM+x^2M^2, identifying exactly the exported columns h2,3,4,5 of A005322–325. No shift of n is made: required n start at h.

Replace n by z in that integral. Fix real log on positive kernel values and log|t|+i*pi on negative values. The sole interior zero is simple at2pi/3; bounded sine weights and the usual local |theta-theta0|^Re z domination prove holomorphy for Re z>-1, including i. It agrees at every integer n>=h by reflection. Five small exact walk diagnostics check indexing only. Other branch prescriptions can also agree at integers; uniqueness and exact publications remain deferred.

## q-product

For A005329, q=1/2 and 2^i-1=2^i(1-q^i). Therefore product_{i=1..n}(2^i-1)=2^(n(n+1)/2)*(q;q)_n. Splitting the convergent infinite product at n gives the recorded ratio (q;q)_infinity/(q^(z+1);q)_infinity. The denominator product converges locally uniformly in z and is nonzero for Re z>-1 because every factor then has |q^(z+1+k)|<1. The reciprocal is meromorphic globally. Fix q^w=exp(-w log2); n0 is1. No q-convexity/uniqueness theorem or new result is claimed.
