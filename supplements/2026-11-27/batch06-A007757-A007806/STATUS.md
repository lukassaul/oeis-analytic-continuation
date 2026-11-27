# Breadth-first screens — November27,2026

{'first_pass_screens': 42, 'found': 7, 'rigorous': 7, 'candidate_formulas_awaiting_proof': 7, 'unresolved_screens': 28, 'failed_obsolete_records': 0, 'fully_audited_analyses': 0, 'distinguished': 0, 'pending_source_failures': 8, 'unaudited_literature_and_selection': 42, 'new_ranked_leads': 0, 'new_manuscript_candidates': 0, 'exact_diagnostic_checks': 44}

Next untouched cursor after verified save: A007807. Earlier gaps/earliestA002560, Nov7/8/9 reconciliation and older audits remain. Master totals unknown. All screened rows need full literature/selection audit. Pending is not NO; no nonexistence or novelty claim.

|OEIS|Outcome|Identity|
|---|---|---|
|A007758|YES|a(n) = 2^n*n^2.|
|A007759|CANDIDATE|Knopfmacher expansion of sqrt(2): a(2n) = 2*(a(2n-1) + 1)^2 - 1, a(2n+1) = 2*(a(2n)^2 - 1).|
|A007760|NO|Number of solid partitions of height n in a cube of side n.|
|A007761|NO|(n+1) * a(n+1) - 2 (68*n^2+68*n+27) * a(n) + 6 * n * (772*n^2+35) * a(n-1) - 2 * (2*n-1)^2 * (68*n^2-68*n+27) * a(n-2) + (2*n-1)^2 * (n-1) * (2*n-3)^2 * a(n-3) = 0.|
|A007764|NO|Number of nonintersecting (or self-avoiding) rook paths joining opposite corners of an n X n grid.|
|A007765|NO|Primes p == 1 (mod 8), p = a^2 +64*b^2 such that y^2 = x^3 + p*x has rank 0.|
|A007766|NO|Primes p == 1 (mod 8), p = a^2 + 64*b^2 such that y^2 = x^3 + p*x has rank 2.|
|A007767|NO|Number of pairs of permutations of degree n that avoid (12,21).|
|A007768|NO|From Engel product expansion of 4/7.|
|A007769|NO|Number of chord diagrams with n chords; number of pairings on a necklace.|
|A007770|NO|Happy numbers: numbers whose trajectory under iteration of sum of squares of digits map (see A003132) includes 1.|
|A007771|CANDIDATE|Values of Ehrhart polynomial of dilation by 2 of Relaxed Boolean Quadric Polytope of order 4.|
|A007772|CANDIDATE|Values of Ehrhart polynomial of dilation by 2 of Relaxed Boolean Quadric Polytope of order 3.|
|A007773|CANDIDATE|For any circular arrangement of 0..n-1, let S = sum of squares of every sum of two contiguous numbers; then a(n) = # of distinct values of S.|
|A007774|NO|Numbers that are divisible by exactly 2 different primes; numbers n with omega(n) = A001221(n) = 2.|
|A007775|YES|Numbers not divisible by 2, 3 or 5.|
|A007776|NO|Number of connected posets with n elements of height 1.|
|A007777|NO|Number of overlap-free binary words of length n.|
|A007778|CANDIDATE|a(n) = n^(n+1).|
|A007779|NO|Coefficients of asymptotic expansion of Ramanujan false theta series.|
|A007781|CANDIDATE|a(n) = (n+1)^(n+1) - n^n for n>0, a(0) = 1.|
|A007782|NO|Number of factors in the infinite word formed by the Kolakoski sequence A000002.|
|A007783|NO|Mixed Van der Waerden numbers w(n, 3; 2).|
|A007784|NO|Van der Waerden numbers W(4,n).|
|A007785|NO|Number of sets of positive integers <= n^2 whose sum is (n^3 + n)/2.|
|A007786|YES|Number of nonintersecting rook paths joining opposite corners of 4 X n board.|
|A007787|YES|Number of nonintersecting rook paths joining opposite corners of 5 X n board.|
|A007788|CANDIDATE|Number of augmented André 3-signed permutations: E.g.f. (1-sin(3*x))^(-1/3).|
|A007789|NO|a(n) = (1/n) * Sum_{x in (Z/nZ)^3} e^(2*Pi*i*det(circ(x))/n), the normalized Gauss sum of the 3 X 3 circulant determinant.|
|A007790|NO|a(n) = (1/n)*Sum_{x in (Z/nZ)^4} e^(2*Pi*i*det(circ(x))/n), the normalized Gauss sum of the 4 X 4 circulant determinant.|
|A007792|NO|a(n) = (1/n)*Sum_{x in (Z/nZ)^6} e^(2*Pi*i*det(circ(x))/n), the normalized Gauss sum of the 6 X 6 circulant determinant.|
|A007793|NO|Number of conjugacy classes of compact Cartan subgroups in Sp_{2n}(F), where p>n and the p-adic field F contains all r-th roots of unity for all r <= 2n.|
|A007794|NO|Juxtapose pairs of primes (starting at 1).|
|A007795|NO|Juxtapose pairs of primes.|
|A007796|NO|List of pairs of primes in reverse order, starting at 1.|
|A007797|NO|List of pairs of primes in reverse order.|
|A007798|YES|Expected number of random moves in Tower of Hanoi problem with n disks starting with a randomly chosen position and ending at a position with all disks on the same peg.|
|A007799|NO|Irregular triangle read by rows: Whitney numbers of the second kind a(n,k), n >= 1, k >= 0, for the star poset.|
|A007800|YES|From a problem in AI planning: a(n) = 4+a(n-1)+a(n-2)+a(n-3)+a(n-4)-a(n-5)-a(n-6)-a(n-7), n>7.|
|A007801|NO|Expansion of f(f(x)), where f = x + x^2 + x^4 + x^8 + x^16 + ...|
|A007805|YES|a(n) = Fibonacci(6*n + 3)/2.|
|A007806|NO|Integer part of Sum_{i=1..n} binomial(n,i) * (n/i)^i.|

Pending: A007757,A007762,A007763,A007780,A007791,A007802,A007803,A007804
