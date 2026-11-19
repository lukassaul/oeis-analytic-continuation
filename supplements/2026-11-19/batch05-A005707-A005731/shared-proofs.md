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

## finite-matrix

For A005608 put s=3,r=2 in the source's finite S(n,i,s,r) recurrence. Its three-by-three transition coefficient is binom(3,i)/binom(3,j) sum_{k=0..i-1}(-1)^k binom(i,k) binom((i-k)^2,j). Direct finite arithmetic gives M=[[1,0,0],[2,6,12],[0,6,72]], v=S(1)=(3,186,540). Induction gives a(n)=ones^T M^(n-1)v, n>=1. Characteristic polynomial(lambda-1)(lambda²-78lambda+360) has distinct positive roots1,39±3sqrt129; determinant360, so no zero-eigenvalue transient. Lagrange spectral projectors P_lambda=product_{mu!=lambda}(M-mu I)/(lambda-mu) satisfy M^m=sum lambda^m P_lambda for every nonnegative integer m. This proves all-index recovery, with real eigenvalue logs giving an entire finite exponential sum. Initial sum729 exactly; no primary enumeration independently checked.

## affine-exponential

A005609: substituting4(4+5*28^n)/9 verifies a(n)=29a(n-1)-28a(n-2) and seeds64,1744 at1,2. A005610:2(6^n-1)/5 verifies a(n)=6a(n-1)+2 witha1=2. A005618:(12*6^n+8)/5 verifies a(n)=6a(n-1)-8 and a0=4. Induction proves each entire real-log exponential formula at every required integer. No sequence with a different gate interpretation or seed is inferred by analogy.

## ordered-bell

For A005612 the source states2^(n+1)(P_n-nP_(n-1)) only n>1, and separatelya1=2. Ordered Bell EGF1/(2-exp x) expands (1/2)sum_{k>=0}exp(kx)/2^k. Therefore P_m=(1/2)sum_{k>=1}k^m/2^k for every integer m>=1; the k0 atom makes P0=1, not the positive-k germ value1/2. For n>=2, F(z)=2^z sum_{k>=1}(k^z-z*k^(z-1))/2^k recovers the stated formula. At1 it equals2[sum k/2^k-sum1/2^k]=2(2-1)=2, so the required exception is ALSO recovered structurally. Each term uses logk real, and geometric weights dominate k^M and all logarithmic derivative factors on compact z-sets, so F is entire. No claim is made about an unrequireda0. This is not an arbitrary exceptional-term correction.

## algebraic-exponential

A005619 is the source's unconditional exact Butler formula at every n>=2; the explicit C1,C2,alpha1,alpha2 are stored without numerical rounding. Both alpha are positive because16²>16*11, and the stated constants are finite. Replacing their powers with real-log exponentials thus proves an entire complex-index extension of that identity. Algebraic field simplification verifies initial16; finite diagnostics do not establish the original Boolean enumeration, whose source identity remains the structural input. No exact-publication contents or selection audit has been completed.

## salie

For A005647, the density f(t)=1/(2cosh(pi*t/2)) integrates to1 and has MGFsec(s) for |Re s|<pi/2: substituting u=exp(pi*t) gives (1/pi)Integral_0^infinity u^(s/pi-1/2)/(1+u)du=1/cos(s), by the beta integral. Add independent symmetric±1: its MGF iscosh(s)/cos(s). Thus E[(T+R)^(2n)] equals(2n)![s^(2n)]cosh(s)/cos(s), equivalently sum_{j=0..n} binom(2n,2j) E_(2j), matching the source all-index sum divided by2^n. Hence F(z)=2^-z/4 Integral_R[(t+1)^(2z)+(t-1)^(2z)]/cosh(pi*t/2)dt recovers every n>=0 and givesa0=1. Negative powers have fixed log|base|+i*pi; only zeros at±1 require Re(2z)>-1. Exponential density tails dominate at infinity, including z derivatives, uniformly on compacts in this half-plane. So holomorphic Re z>-1/2, containing i. This is a standard moment construction, no novelty/uniqueness claimed.

## reversal-binomial

For A005654 the single pink bead roots the circular word; the only remaining bracelet symmetry is reversal of a binary word with n red and n-1 blue beads. Identity fixes binom(2n-1,n) strings. Reversal-fixed strings are palindromes, counted by binom(n-1,floor(n/2)); Burnside divides their sum by2. At even n=2m, second binomial=binom(2m-1,m)=(1/2)binom(2m,m); at odd n=2m+1 it isbinom(2m,m). Gamma conversion and cosine parity projection give exactly the formula in ledger. The first binomial is Gamma(2z+1)/(2Gamma(z+1)^2), using Gamma recurrence to cancel apparent0 singularity before multiplying by1/2. In the odd sector Gamma(z) has a simple pole at0 but(1-cos(pi*z)) has a double zero, so the product is analytic there. All other numerator poles lie Re z<=-1/2. Hence holomorphic Re z>-1/2 after filling0, including i and every actualn>=1; a1=1. Its extension value1/2 at0 is outside the actual index range. A005656, which DOES require initial indices1,2, is not promoted from the n>=3 tail.

## deferred zero atom

A005649's EGF(2-exp x)^-2=(1/4)sum_{k>=0}(k+1)exp(kx)/2^k contains mass1/4 at k0. The positive-k entire tail (1/4)sum_{k>=1}(k+1)k^z/2^k gives every n>=1 but value3/4 at0, versus actual1. Full-sequence continuation/F(i) remains unestablished. This bounded mismatch is not a general nonexistence theorem.

## hanoi

For A005665/A005666, b(n)=a(n)+1 satisfies b(n)=2b(n-1)+2b(n-2); the two nonzero roots are1±sqrt3. The two recorded root formulas have respective seeds a0=0,a1=1 and a0=0,a1=2. Characteristic equation and induction prove the formulas for every n>=0. Fixed upper log of the negative root gives entire exponentials and the correct integer powers. No minimal-move enumeration is independently redone; exact source recurrence is the structural input.

## quadratic-binet

For A005667/A005668 the recurrence roots3±sqrt10 are distinct and nonzero. The recorded plus/difference Binet formulas have seeds(1,3) and(0,1), respectively, and satisfy the source recurrence6a(n-1)+a(n-2) identically. Thus they recover every n>=0. The conventional index0 numerator1/denominator0 is retained rather than relabeling the ordinary convergents. Negative root useslog(sqrt10-3)+i*pi, positive rootlog(3+sqrt10); entire in z.

## fib-parity

G(w)=((1+cos pi*w)/2)2^(w/2)+((1-cos pi*w)/2)2^((w-1)/2) is entire, all2 powers real-log exponentials. For EVERY integer m, includingm=-1, G(m)=2^floor(m/2). Consequently substitution in the defining identities of A005672/73/74 proves their stored formulas at every actualn>=0. G(-1)=1/2 cancels the other terms in A005674 at0. Binet B is as defined above. Conflicting alternate seeds in A005672 are not used.

## twopins-rational

A005676's defining sum has GF sum_{k>=0} x^k sum_{m>=0}binom(m,4k)x^m=sum_k x^(5k)/(1-x)^(4k+1)=(1-x)^3/((1-x)^4-x^5), formally. This is proper and has constant1. For the nine positive Twopins records, the explicitly unconditional rational GFs are stored in full sources and transformed by removing x^s for the ACTUAL offset s. The resulting H is exactly specified per record. Numerator degree is strictly less than denominator degree, whose constant is nonzero, checked symbolically; hence no finite-support polynomial part or zero-root transient is lost. The rational theorem gives R_H(z-s), entire with fixed logs and repeated-pole terms retained. This uses exact source GF identities, not the neighboring explicitly conjectural A005685 GF. No independent enumeration of game positions was performed; no selection/uniqueness theorem is asserted.

## interleaving

A005698's exact source value set consists of A_m=(8*8^m+(-1)^m)/9 and D_m=(32*8^m-5(-1)^m)/9,m>=1. Since D_m-A_m=(24*8^m-6(-1)^m)/9>0 and A_(m+1)-D_m=(32*8^m+4(-1)^m)/9>0, these interleave increasingly without duplicates. Thus term2m-1=A_m, term2m=D_m. Cosine projectors with m=(z+1)/2 or z/2 give the exact entire formula stored in ledger. InitialA_1=7, D_1=29 verified algebraically; no extrapolation from an affine-looking prefix.

## catalan-determinant

For A005700 use C_n=(2n)!/[n!(n+1)!]. Factoring C_n*C_(n+1) from C_n*C_(n+2)-C_(n+1)^2 and using C_(m+1)/C_m=2(2m+1)/(m+2) gives the stored6(2n)!(2n+2)!/[n!(n+1)!(n+2)!(n+3)!] identically for every n>=0, including1 at0. Gamma factorial replacement is single-valued meromorphic, holomorphic Re z>-1/2 containing i. The hypergeometric GF's argument is not the continuation variable.

## lag-rational

Multiplying A(z)=sum a(n)z^n by1-z-z^m and using the defining lag recurrence proves1/(1-z-z^m) for m6,7,8 with all m initial ones. A005711 has m9 anda8=2, so the residual numerator is1+z^8, exactly as recorded. All are proper, denominator constant1; rational theorem applies to every n>=0, repeated poles allowed. Apparently hypergeometric alternatives are not used.

## fixed-trinomial

To obtain x^m in(1+x+x²)^n choose j of the n factors to contribute x² and m-2j to contribute x. Their count is falling(n,m-j)/(j!*(m-2j)!), zero when more than n factors are needed. Summing j0..floor(m/2) gives the recorded finite polynomial for m4,6,7,8 at EVERY required n, including low onsets. Falling factorials are polynomial products, not Gamma ratios with apparent poles. This is exact enumeration of a fixed coefficient by the multinomial theorem.

## fourier-moment

A005717 is[x^(n-1)](1+x+x²)^n=CT x*(1+x+x^-1)^n. On the unit circle its coefficient is(1/pi)Integral_0^pi cos(theta)*(1+2cos(theta))^n dtheta, by symmetry canceling the imaginary sine part. This equals the stored complex-power integral at every n>=1. The base has one simple interior zero, hence local absolute integrability and compact-uniform logarithmic derivative bounds for Re z>-1; tails are compact. Use upper negative log and positive real log. ExactF(i) is this integral, no numerical evaluation/selection claim.

## quadrinomial-moment

Let P(x)=1+x+x²+x³. For x=exp(i theta), x^(-3/2)P(x)=4cos(theta)cos(theta/2). Thus x^(-3n)P(x)^(2n)=[16cos²(theta)cos²(theta/2)]^n=W(theta)^n, with W nonnegative. Constant coefficient is(1/2pi)Integral W^n; adjacent coefficients3n±1 equal the corresponding cos(theta)-weighted integral because W is even. These are precisely A005721 andA005724. At0 central integral1; at1 central4 and adjacent3. Zeros of W are quadratic, so real-log complex powers yield holomorphic integrals onRe z>-1/2, includingi and all actual integers; compact-uniform log derivative domination justifies analyticity. Coefficient diagnostics are the same structural expansion, not independent combinatorial enumeration. No intrinsic selection audit is performed.
