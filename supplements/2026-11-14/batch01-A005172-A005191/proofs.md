# Structural audit, November14

All constructions here are routine; no novelty or manuscript claim. Finite verification supplements these all-index arguments. Actual offsets are retained in the ledger. Approximate F(i) values use65 working digits and30 displayed digits, without interval-certified error. Definitions below give exact F(i) by substituting z=i.

## A005172: discrete positive moments

Put q=exp(-1/2)/2 and w_k=k^(k-1)q^k/k!. The tree-function identity -W_0(-u)=sum(k>=1,k^(k-1)u^k/k!) yields the known EGF A(x)=-1/2-W_0(-q exp(x)). Thus a(n)=sum w_k k^n for every actual n>=1, by termwise differentiation. This extends the coefficient index, not merely x. Define F(z)=sum w_k exp(z log k), using real log k. Stirling gives w_k=O((sqrt(e)/2)^k k^(-3/2)); sqrt(e)/2<1. Uniform convergence on compact z sets proves F entire. F(0)=1/2, not an OEIS initial term: offset is1. F(1)=1 by differentiating W. The convolution recurrence follows from e^(A+x)=1+2A and uniquely specifies its coefficients.

Class selection: positive measures on[1,infinity) with some finite exponential moment, whose Mellin transforms use real log t. Equal moments n>=1 imply equal all moments of t*dmu. Their exponential generating transforms agree near0 and hence their Laplace transforms agree; uniqueness of the Laplace transform of finite measures implies t*dmu=t*dnu. Divide by t>=1 to conclude mu=nu. This proves selection only in that class, not all analytic interpolants. Our discrete measure has an exponential moment for0<r<log2-1/2. Numerical series truncation1000 is illustrative, not the structural definition. DLMF4.13 supplies W identities; exact complex-index publication not verified.

## A005173–175: fixed-node tree species

This independent structural derivation avoids treating fitted formulas as proof. For a rooted unlabelled shape T on m nodes, every leaf or unary node must receive a nonempty label set; branching nodes may be empty. Put r(T)=number of leaves/unary nodes, b(T)=m-r(T). An automorphism fixing each label fixes every leaf and then each subtree, because every subtree contains at least one label and disjoint subtree-label sets cannot be exchanged. Thus label assignments have free Aut(T) action. The EGF contribution is (e^x-1)^r exp(b*x)/|Aut(T)|. Sum over the finitely many rooted shapes on m nodes. The script enumerates these shapes by multisets of smaller rooted shapes, and computes automorphism orders recursively as product of child orders times factorials of multiplicities. This exhausts shapes by root decomposition and proves all n, not just checked samples.

Writing y=e^x, the resulting polynomials, up to a constant term irrelevant for n>=1, are:

- m3: (3/2)y^3-4y^2+(7/2)y;
- m4: (8/3)y^4-9y^3+11y^2-(17/3)y;
- m5: (125/24)y^5-(64/3)y^4+(135/4)y^3-(76/3)y^2+(209/24)y.

Replace j^n by exp(z log j). These are entire. Actual offset1 means constants in y at degree0 contribute no actual terms and are not extended as 0^z. Each construction matches every n>=1. The displayed A005174 source EGF is the derivative of its correct EGF: its j^n coefficient is a(n+1), not a(n). The correct rational GF and the above species derivation agree. This is a catalogue indexing qualification, not a new mathematical theorem.

Distinct positive bases j give an invertible Vandermonde on consecutive integer samples (offset1 multiplies columns by nonzero j), proving uniqueness in their fixed finite-dimensional spans only. McMorris–Zaslavsky1981 is known preceding enumeration work; its scanned author PDF had no readable text and was not fully theorem-audited. No missing exact-continuation hit is evidence of novelty.

## A005178: domino transfer

Indecomposable4-row tilings have GF g=x+4x^2+x^3(2+3x)/(1-x^2). Concatenation gives (1-g)^(-1)=(1-x^2)/(1-x-5x^2-x^3+x^4). Actual sequence multiplies this by x and includes conventional a0=0,a1=1. Therefore its homogeneous quartic recurrence holds n>=4 with initial0,1,1,5. Let alpha=(1+sqrt29)/4,beta=(1-sqrt29)/4. T(z,t)=cosh(z acosh(t)), where acosh(t)=Log(t+sqrt(t-1)sqrt(t+1)) with principal square roots/logs, gives F(z)=(T(z,alpha)-T(z,beta))/(alpha-beta). Both constants avoid singular choices; F is entire. For integer n, Chebyshev's recurrence gives characteristic roots of r^4-r^3-5r^2-r+1 and initial0,1,1,5. Algebraically alpha+beta=1/2, alpha*beta=-7/4; multiplying (r^2-2alpha*r+1)(r^2-2beta*r+1) gives the quartic. Its four roots are distinct and nonzero; samples0..3 prove uniqueness in their four chosen-log exponentials. No uniqueness over other log branches.

## A005183

F(z)=1+z exp((z-1)log2) is entire, matches a0=1 and all other defining samples. The space span{1,2^z,z2^z} has a nonsingular confluent Vandermonde on0,1,2. This is finite-dimensional selection only and routine.

## A005190–191: central coefficient integrals

Set t^z=exp(z log t) for t>0, and exp(z(log|t|+i*pi)) for t<0. Zero values form a finite measure-zero set; no zero atoms or ad hoc initial corrections. For K(theta)=4cos(theta)cos(theta/2), define J_r(z)=(1/pi)integral_0^pi cos(theta/2)^r K(theta)^z dtheta, r=0,1. For integer n, (1+x+x^2+x^3)^n on x=e^(i theta) equals exp(3in theta/2)K(theta)^n. Fourier coefficient floor(3n/2) is J0(n) when n even and J1(n) when n odd; the imaginary phase integrates to zero by symmetry. Hence

F190(z)=(1+cos(pi*z))J0(z)/2+(1-cos(pi*z))J1(z)/2

recovers all n>=0, including0. K has simple zeros at pi/2 and the integration endpoint pi. Locally |K|^Re(z) behaves as distance^Re(z); logarithmic derivatives are integrable locally uniformly on Re(z)>-1. This proves holomorphy there, containing i and all actual indices. Standard parity projection is a prescription, not an intrinsic uniqueness theorem.

D(theta)=1+2cos(theta)+2cos(2theta)=4cos(theta)^2+2cos(theta)-1. Constant-term extraction of (1+x+...+x^4)^n gives F191(z)=(1/pi)integral_0^pi D(theta)^z dtheta for n>=0. Its two interior zeros correspond to cos(theta)=(-1+/-sqrt5)/4 and are simple. The same domination proves holomorphy Re(z)>-1 and F191(0)=1. D ranges over[-5/4,5]. Pushforward of dtheta/pi is a positive compactly supported measure. Its integer moments determine it uniquely: equal polynomials imply equal continuous-function integrals by uniform polynomial approximation, hence equal measures. With fixed upper log for negative t and local integrability on Re(z)>-1, the measure therefore determines F uniquely in this explicit measure-transform class. Other negative-log branches give other prescriptions and are not included. This is a routine signed-base moment construction. Rudolph-Lilith–Muller2015 already studies the integer Fourier kernel family; exact publication of these complex-index choices was not established.

## Unresolved screen qualifications

No-continuation-found never means nonexistence. A005176/177 unlabelled counts were not replaced by labelled graph asymptotics. A005180 includes exceptional order1 although the trivial group is not simple. A005179 multiplicative-partition optimization does not analytically order its minima. A005181/182 rounding cannot be dropped; their checks are numerical, not certified. A005184 witnesses prove membership only, not that no earlier terms are omitted. A005185 finite computations do not establish global definition; diluted variants do not prove the original. A005186 reverse BFS proves exact first-hitting layers, not a proposed six-state heuristic exponential ratio. A005187 digit expansion gives2n-s2(n), not erroneous n-s2(n) in one comment; complex Gamma does not analytically extend p-adic valuation by itself. A005188 is a finite list, with actual initial0; arbitrary finite-list polynomial interpolation is excluded. All m-digit candidates satisfy10^(m-1)<=m9^m, which eventually fails (for m>=61 the lower/upper ratio increases and exceeds1), proving finiteness but not full enumeration89. A005189's recurrence and EGF structure do not yet supply a checked complex-index special-function construction with all exceptional initial values.
