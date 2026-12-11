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

Primary sources: Conway-Sloane, Low-dimensional lattices VII (1997), Theorem3.2 pp2379-2380, author PDF https://neilsloane.com/doc/Me220.pdf (SHA256 in retrieval.json); Beck-Robins, Computing the Continuous Discretely, author draft June19,2020, Theorem3.23 p80, Theorem4.1 and its proof pp89-94, https://matthbeck.github.io/papers/ccd.pdf (web-readable selected sections; raw checksum deferred until retrieved).
