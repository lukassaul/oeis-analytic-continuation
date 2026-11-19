# Reusable structural proofs — November19, breadth-first-v1

Methodology2/scoring2. These are all-index transformations of the explicitly identified OEIS integer identities or definitions, not independent enumeration of every model. Source assertions labeled fitted, empirical or conjectural do not cross the proof gate. Exact samples below only diagnose indexing. The original full pinned exports retain all reference trails; no external publication contents, exact-publication search, intrinsic selection or novelty audit was performed. Thus every investigation remains provisional, all literature statuses unresolved, all distinguished counts0. Unconstrained interpolation is nonunique.

## rational

For a proper rational H with poles away0, perform its unique partial fraction decomposition H(x)=sum_{lambda,j} c(lambda,j)/(1-lambda*x)^j. This finite algebraic prescription is an exact formula for c, not a numerical fit; repeated poles are retained. Define R_H(w)=sum c(lambda,j) [(w+1)...(w+j-1)/(j-1)!] exp(w Log(lambda)); empty product1. Use Arg(lambda) in(-pi,pi], with upper log at negative real bases. The binomial theorem proves R_H(m)=[x^m]H(x) at every m>=0. It is entire. Properness excludes a polynomial part producing exceptional finite-support coefficients; such cases require separate checking. Root branches specify a construction, not intrinsic uniqueness. F(i) is exactly R_H(i-shift).

## bracelet

A005513/14/15/16 have k=6/8/10/12 red beads and n-k black beads, n>=k. Read black gaps between successive red beads as a weak composition of m=n-k into k parts modulo D_k; this is bijective even with adjacent red beads. A rotation with cycles of length d fixes gap assignments with GF (1-x^d)^(-k/d); there are phi(d) such rotations. For even k, half the reflections have two fixed gaps and (k-2)/2 paired gaps, the other half k/2 paired gaps. Burnside yields

H_k=1/(2k) sum_{d|k}phi(d)/(1-x^d)^(k/d) + 1/4[(1-x)^(-2)(1-x²)^(-(k-2)/2)+(1-x²)^(-k/2)]
=1/2[(1/k)sum_{d|k}phi(d)/(1-x^d)^(k/d)+(1+x)/(1-x²)^((k+2)/2)].

Each summand is proper; H_k(0)=1. Therefore F(z)=R_Hk(z-k) is entire and recovers EVERY required index including first1 at n=k. Exact diagnostics use coefficient extraction, not independent bracelet enumeration.

## binet

Let phi=(1+sqrt5)/2, B(w)=(exp(w logphi)-exp(w(-logphi+i*pi)))/sqrt5 and L(w) the corresponding sum. The characteristic equation t²=t+1 and seeds B(0)=0,B(1)=1,L(0)=2,L(1)=1 prove integer Fibonacci/Lucas identities by induction and backward recurrence, including B(-1)=1. Thus A005522=1+L(z)+B(2z-1) includes a0=4. A005593 is its source defining Fibonacci linear combination with these same fixed logs. For A005592, both squared characteristic roots are positive, so exp(2z logphi)+exp(-2z logphi)-1 recovers L(2n)-1 includinga0=1 without a negative-root log. All entire; no uniqueness theorem asserted.

## boolean

For n>=1, a Boolean function ignoring a specified j-set of variables has 2^(2^(n-j)) possibilities. Inclusion-exclusion over the n ignored-variable events gives A005530's finite sum. Expand exp(log2*2^m)=sum_{k>=0}(log2)^k*2^(km)/k!. The finite j-sum becomes (2^k)^n-(2^k-1)^n. Its k0 term is1 for every n>=1. Therefore
F(z)=1+sum_{k>=1}(log2)^k/k! [exp(k*z*log2)-exp(z*log(2^k-1))].
For any compact z-set with Re z<=M, absolute values are bounded by C_M*2^(k*max(M,0)); factorial weights give locally uniform absolute convergence of the function and derivatives. Hence entire, with positive real base logs. F(0)=1 is not a zero-variable degeneracy claim because actual offset1. F(i) is the same convergent exact series at i, numerical work deferred.

## polynomial

For entries recorded as polynomial, use the unconditional defining/source polynomial identities explicitly stored in each record. Binomial expressions with fixed lower index are finite falling-factorial polynomials. Expansion/cancellation proves the identities algebraically for every required integer (not from prefix fitting). Entire polynomial evaluation includes actual initial zeros and shifts. Examples A005587 printed GF is shifted: defining polynomial givesa0=0 and is the identity used. The fitted exponential expression in A005567 is NOT included among positives. Independent enumeration of alternate interpretations is deferred.

## gamma

C(w)=Gamma(2w+1)/(Gamma(w+1)Gamma(w+2)) recovers Catalan numbers by Gamma(n+1)=n!, valid for all n>=0. A005568=C(z)C(z+1) is meromorphic, holomorphic Re z>-1/2 containing i. No hidden square-root branch. The source integer product is the structural input; the elliptic GF does not serve as index continuation.

## catalan-parity

A005558's stated product is (2floor(n/2)+1) C_floor((n+1)/2) C_floor(n/2). At n=2m this is(2m+1)C_m² and at n=2m+1 it is(2m+1)C_m*C_(m+1). Factorials and Gamma recurrence give exactly the E/O formulas in ledger. In O, z*Gamma(z)=Gamma(z+1) is simplified before defining the function, removing the apparent singularity at0. Both E and O are holomorphic Re z>-1; projectors(1±cos pi*z)/2 select the integer parity and recovera0=1. The source's conjectural alternate walk interpretation is not needed for this stated integer identity. Parity choice is not a uniqueness theorem.

## binomial-parity

For A005566, substitute even/odd n into binom(n,floor(n/2))*binom(n+1,floor((n+1)/2)). Gamma factorial conversion yields exactly the E/O formulas recorded. They are holomorphic Re z>-1, regular at0 with E(0)=1. Cosine projectors recover every integer, including0. Its Bessel EGF is not the argument.

## ratio-gamma

A005569's stated first-order recurrence for n>=2 gives
 a(n)/a(n-1)=16*n*(n-1/2)*(n+1/2)*(n+7/5)/[(n-1)*(n+2)*(n+3)*(n+2/5)].
Gamma recurrence shows T(n)/T(n-1) equals this quotient divided by16 for T specified in ledger. F(z)=4*16^(z-1)*T(z)/T(1) has F(1)=4, so induction proves all n>=1. No denominator vanishes at any induction index. Reciprocal Gamma factors are entire; numerator poles lie Re z<=-1/2, so holomorphic Re z>-1/2, including i. log16 real. Displayed hypergeometric GF's constant1 does not match4 and was not used. Independent walk proof of source recurrence deferred; structural continuation is conditional on the explicitly unconditional OEIS integer recurrence, not on finite fit.

## semicircle

A005572: normalized semicircle density sqrt(4-(x-4)^2)/(2pi), x in[2,6], has centered even moments Catalan_j and odd moments0. Thus its nth moment is sum_j binom(n,2j)4^(n-2j) C_j. Equivalently first-return Motzkin decomposition gives A=1+4xA+x²A² with A(0)=1, the source GF/recurrence. This proves all integer moments. Density mass1 yieldsa0=1. x^z uses real log on compact[2,6], uniformly bounded with all z derivatives on compacts, hence entire.

## catalan-moment

Catalan beta density sqrt((4-x)/x)/(2pi), x in(0,4), has moments C_k via Euler beta integral (substitute x=4t and apply Gamma recurrence); mass1. Expand(6-x)^n finitely to recover A005573's unconditional sum sum_k(-1)^k binom(n,k) C_k 6^(n-k) for every n>=0, includinga0=1. Since6-x in[2,6], integration gives an entire function of z by dominated differentiation on compact z-sets. Positive real logs; integrable endpoint singularity. The separately labeled hypergeometric conjecture is not used.

## exponential

For A005578, (2^(n+1)+3+(-1)^n)/6 has seeds1,1 and satisfies the stated even/odd recurrence by direct substitution. Replace powers by exp((z+1)log2), exp(i*pi*z); this is entire with fixed upper negative-base log. Ceiling is used only as an integer equivalent, never analytically smoothed.
