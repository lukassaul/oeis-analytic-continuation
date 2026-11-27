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
