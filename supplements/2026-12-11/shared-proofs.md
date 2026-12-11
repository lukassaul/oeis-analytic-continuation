# Routine D5-D10 chamber continuation

Scope: full-index structural continuation, not a uniqueness/novelty audit. This revises six screens from batch01 and creates no additional screen.

For fixed d=5,...,10 let L={x in Z^d: sum x_i even}, and
P={1>=x1>=...>=xd>=0, sum x_i<=2}.
Conway-Sloane1997 Theorem3.2 identifies the contact distance of a signed-permutation representative with max(x1,sum(x)/2). For d>=5 the full lattice automorphisms are signed coordinate permutations. Thus the shell orbit count is B(n)-B(n-1) for n>=1, where B(n)=#(nP intersect L); B(0)=1. This is an orbit count, not a count of walks or the polynomial total coordination sequence. The exceptional D4 triality case is excluded.

Put M=2*lcm(1,...,d). To check a valid Ehrhart period, write y_i=x_i-x_(i+1), with x_(d+1)=0. The polytope becomes y_i>=0, sum y_i<=1, sum i*y_i<=2. Its vertices are 0; axis vertices y_i=min(1,2/i); and intersections on two-coordinate supports straddling weight2. Only weights1 and j>=3 strictly straddle2, giving y1=(j-2)/(j-1), yj=1/(j-1). These exhaust vertices because two non-coordinate bounding hyperplanes allow support at most2. Multiplying by M clears all denominators, and all resulting x coordinates have even total sum (M is even and any nontrivial cut vertex has total2M). Hence MP has vertices in L. A lattice-basis change reduces to the usual integral-lattice theorem.

By Beck-Robins2020 Theorem3.23, B(n) is a quasipolynomial of degree d and period dividing M for all n>=0, not merely eventually. Define fixed integer constants C_(r,j)=B(r+Mj), 0<=r<M, 0<=j<=d; each constant is explicitly the number of sorted nonnegative integer d-tuples with even sum, largest part<=r+Mj, total<=2(r+Mj). These are fixed finite sums, not values of an unknown continuation.

Define
p_r(w)=sum_(j=0)^d C_(r,j) product_(0<=h<=d,h!=j) (w-h)/(j-h),
E_r(z)=(1/M)sum_(k=0)^(M-1) exp(2*pi*i*k*(z-r)/M),
Q_d(z)=sum_(r=0)^(M-1) E_r(z)*p_r((z-r)/M),
F_d(z)=Q_d(z)-Q_d(z-1).

All expressions are finite polynomials/exponentials: entire on C, no logarithm or branch choice. The exact value at i is Q_d(i)-Q_d(i-1), using precisely the displayed finite constants; expanding constants and numerical evaluation are deferred. For every nonnegative integer n, E_r(n) is the residue indicator and the degree bound proves Q_d(n)=B(n) for all n; finite samples play no role in this argument. The same polynomials specify the Ehrhart extension at negative integers. Beck-Robins Theorem4.1 gives Q_d(-1)=(-1)^d # (interior(P) intersect L)=0: an interior point would require integer coordinates 1>x1>...>xd>0, which is impossible. Therefore F_d(0)=1 as required, and F_d(n) equals the shell orbit count for every actual n>=0.

M for d5..10 is120,120,840,1680,5040,5040. Uniqueness in an admissible class and publication of this exact complex-index expression are not assessed. This uses a standard Ehrhart/Fourier construction and supports no standalone novelty or manuscript claim. It is not arbitrary interpolation of exported terms: the global quasipolynomial theorem, verified polytope period and reciprocity establish every index, including zero.

Primary sources: Conway-Sloane, Low-dimensional lattices VII (1997), Theorem3.2 pp2379-2380, author PDF https://neilsloane.com/doc/Me220.pdf (SHA256 in retrieval.json); Beck-Robins, Computing the Continuous Discretely, author draft June19,2020, Theorem3.23 p80, Theorem4.1 and its proof pp89-94, https://matthbeck.github.io/papers/ccd.pdf (web-readable selected sections; raw SHA256 a4f300a86d80f057214e7d83b8ab759879baae3899a9f567a28ad861238ee4c8, retrieved in retrieval3.json).

## E8 extension: A008337 (one additional first-pass screen)

Use the E8 lattice and chamber exactly as in Conway-Sloane Theorem3.7, equations3.38-3.40: x1>=x2>=...>=x7>=abs(x8), x1+x8>=sum(x2,...,x7). Its contact height is ceil(max(x1,(5x1+x2+...+x8)/6)). Put P8 equal to this chamber intersected with x1<=1 and 5x1+x2+...+x8<=6. P8 is bounded and full dimensional. Every Weyl orbit meets the closed chamber uniquely. Ball counts B8(n)=#(nP8 intersect E8) therefore give the orbit shell counts by consecutive differences for n>=1.

The executable e8.py lists all 11 vertices exactly by solving every nonsingular set of8 active constraints among the11 defining inequalities, then retaining feasible solutions. Any vertex is included by the active-constraint characterization. The denominator lcm is1680; choosing M=4*1680=6720 makes every vertex coordinate a multiple of4, hence lies in the even-sum integer sublattice of E8. Thus Ehrhart period divides6720 relative to E8. Use exactly the displayed Q/F finite residue formula above, with d=8, M=6720, and B_d(t) replaced by the explicitly finite B8(t) count. This is an entire function on C with no branches, and exact F(i)=Q8(i)-Q8(i-1). Constants/expanded coefficients and numerical F(i) are deferred, not estimated.

Origin proof: interior(P8) requires x1<1. An integral E8 point there would have x1=0 and hence all other coordinates0, lying on the chamber walls. A half-odd E8 point would have x1=1/2, all x2,...,x7>=1/2, and abs(x8)<=1/2; the chamber inequality x1+x8>=sum(x2,...,x7) would require a number at most1 to be at least3. Thus the interior contains no E8 point. Reciprocity gives B8(-1)=0, and F8(0)=B8(0)=1. The quasipolynomial theorem establishes every other nonnegative integer index. Six finite diagnostic comparisons check the height/shell indexing only; they do not prove the identity. No specialist literature/uniqueness/selection/novelty audit or new theorem claim is made.
