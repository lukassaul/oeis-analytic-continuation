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
