# Routine Birkhoff/Ehrhart handler, A008552

Define fixed integers C(k), k=0,...,36, by the coefficient of product_(r=1..7) X_r^k Y_r^k in product_(r,s=1..7)(1-X_r Y_s)^(-1). Each geometric factor chooses exactly one matrix entry, so this coefficient counts precisely the labeled nonnegative matrices with every margin k. Define d_j=sum_(k=0..j)(-1)^(j-k)binomial(j,k)C(k), and

F(z)=sum_(j=0..36) d_j * product_(h=0..j-1)(z-h)/j!.

The empty product is1. This is an explicit finite polynomial, with constants specified by finite coefficient extractions; no unspecified interpolation or fitted degree is involved. Evaluating the37 constants is deferred.

For every integer n>=0 the matrix set is n*B7 intersect the integer lattice. B7 is integral: if a support graph has a cycle, alternating epsilon on the cycle prevents extremality. An acyclic support with margins1 has a leaf edge of weight1; removing its endpoints inductively forces a permutation matrix. The row/column equations have rank13, leaving dimension49-13=36; the all-positive constant matrix gives relative interior. Ehrhart polynomiality therefore applies. Beck-Robins, Computing the Continuous Discretely, second-edition author draft June19,2020, section6.2/Theorem6.2, printed pp116-117 (PDF132-133), directly establishes degree(n-1)^2 for semimagic counts. Newton finite differences reproduce every polynomial of degree<=36, hence F(n)=a(n) for ALL n>=0, not just a prefix.

Domain C, entire, no branches. Actual offset0: only zero matrix at0, C(0)=1; at1 the matrices are the7! permutation matrices, C(1)=5040. These are indexing checks, not the all-index proof. Exact F(i) is the same finite sum with z=i. No high-precision evaluation or independent matrix enumeration performed. Uniqueness holds within polynomials degree<=36 from37 integer values; no unrestricted uniqueness. Full selection/literature audit remains deferred. Routine construction, score1 provisional, no novelty/manuscript claim.

Primary theorem URL: https://matthbeck.github.io/papers/ccd.pdf . Author source page https://matthbeck.github.io/ccd.html . Read only section6.2 and referenced integral-polytope theorem; no full literature comparison or exact complex-index publication audit. Full copyrighted PDF is not redistributed.
