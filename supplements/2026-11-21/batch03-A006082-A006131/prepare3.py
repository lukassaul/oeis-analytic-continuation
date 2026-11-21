from pathlib import Path
import json
R=Path(__file__).parent;p=R/'notes.json';d=json.loads(p.read_text())
a={
6082:'Corrected projective plane-tree relations and compact PARI-formula reference inspected. Name says labeled but asymptotic and orbit interpretation suggest shape count; do not infer labeled factorial factor. Next inspect exact divisor/Burnside formula and analytic rank convention.',
6083:'Continued-fraction e/2 residue-class linear tail plus eight initial terms. GF is improper, so a finite Fourier polynomial tail alone need not recover all initials. Next divide GF and resolve natural transient normalization; candidate only.',
6084:'Continued-fraction e/3 residue formulas start after nine initial terms. Improper rational GF includes a finite transient; no arbitrary correction interpolation. Next compare Fourier tail with a0=0 and a2=9.',
6085:'Continued-fraction e/4 quasipolynomial starts after eight initial terms. Improper GF and explicit exceptions retained; next determine structurally selected full continuation, not just periodic tail.',
6086:'Unitary harmonic numbers, first1, arithmetic admissibility and fixed-omega upper bound. Next derive exact counting inverse; upper bound is not index identity.',
6087:'Unitary harmonic means indexed by ordered admissible numbers A006086, first1. Composition of integer maps does not prove analytic rank formula. Next audit base rank mechanism and mean formula.',
6088:'Product over k1..n of(2+2^k), a0=1. Factor out 2^(n(n+1)/2) and continue remaining finite q-product by infinite-product quotient q=1/2; exact telescoping and zero-free horizontal strip proved.',
6089:'Elliptic cn coefficient name alone omits modulus/column convention, actual offset2 first16. Asymptotic25^(n+1)/256 not identity. Next identify polynomial-coefficient extraction in primary table, then index kernel; no parameter-variable conflation.',
6090:'Proper rational GF 1/((1+x)^6-x^6), degree5 denominator, squarefree/no zero root checked. Exact partial-fraction formula gives entire fixed-log spectral sum including a0=1.',
6091:'Defining n^n-n+1, actual offset1 first1; exp(z*Log z)-z+1 on principal slit plane, no n0 extension required.',
6092:'English spelling filter begins2; displayed characteristic GF is lacunary scale sum, not ordered-list index continuation. Next derive exact block rank inversion including language convention.',
6093:'Prime(n)-1, offset1 first1. Wilson/Carmichael identities operate at prime values, not analytic nth-prime index. Next selected prime-count inverse; no continuation found in bounded scope.',
6094:'Consecutive-prime products, actual first6; conflicting suggested prefix4 explicitly rejected. Next needs compatible nth-prime continuation and shifted domain, no mere multiplication claim.',
6123:'Explicit erroneous version of A000085. Failed obsolete source, not nonexistence.',
6124:'Defining quadratic 3+n/2+7n^2/2, actual a0=3, polynomial all-index identity.',
6125:'Defining 2^(n(n-1)/2), including a0=a1=1; entire exp(log2*z(z-1)/2). Conflicting smallest-product comment uses different offset and not adopted.',
6126:'Antichain cover/Dedekind inverse-binomial transform, a0=2. Transform of an unknown base index continuation is not a formula; next derive selected Boolean-lattice partition function and normalization.',
6127:'Defining2^n+n, a0=1, entire positive-log exponential plus polynomial.',
6128:'Total partition parts equals divisor-partition convolution; source flags incorrect abstract asymptotic. Lambert/q-digamma GF variable differs from n. Next test normalized coefficient kernel and endpoint0=0, not asymptotic interpolation.',
6129:'Inverse binomial transform of2^binomial(n,2) equals E[(X-1)^n] for lognormal logX mean-log2/2 variance log2. Fixed upper logarithm for negative X-1 gives holomorphic Mellin integral Re(z)>-1, includes a0=1,a1=0. Intrinsic selection deferred.',
6130:'Defining recurrence a_n=a_(n-1)+3a_(n-2), initials1,1, gives generalized Binet with roots(1+-sqrt13)/2. Negative root upper log; no dubious product indexing used.',
6131:'Defining recurrence a_n=a_(n-1)+4a_(n-2), initials1,1, gives generalized Binet roots(1+-sqrt17)/2; upper negative log and exact all-index induction.'}
fixed={6095:(2,2),6096:(2,3),6097:(2,4),6100:(3,2),6101:(3,3),6102:(3,4),6105:(4,2),6106:(4,3),6107:(4,4),6110:(2,5),6111:(5,2),6112:(5,3),6113:(5,4)}
for k,(q,m) in fixed.items():a[k]=f'Defining Gaussian binomial [n,{m}] at Q={q}: finite product j0..{m-1} (Q^(n-j)-1)/(Q^({m}-j)-1), continued with real logQ. Actual offset and first1/initial zeros checked, no shifted alternate formula adopted; entire.'
for k,q in [(6098,2),(6103,3),(6108,4),(6114,5)]:a[k]=f'Central Gaussian [2n,n] Q={q}. Invert to q=1/Q then q-factorial quotient, giving infinite products with holomorphic Re(z)>-1/2 and a0=1. Exact product cancellation at every integer, not asymptotic.'
for k,q in [(6099,2),(6104,3),(6109,4),(6115,5)]:a[k]=f'Near-central Gaussian [n,floor(n/2)] Q={q}. Explicit even/odd q-factorial quotients glued by(1+-cos(pi*z))/2; both sectors regular at z0 and full formula holomorphic Re(z)>-1, a0=1,a1=1. No arbitrary rounding of complex z.'
for k,q in [(6116,2),(6117,3),(6118,4),(6119,5),(6120,6),(6121,7),(6122,8)]:a[k]=f'Galois number sum_k [n,k]_Q with Q={q}, initials1,2 and q-dependent recurrence inspected. Moving finite summation and theta asymptotic do not prove noninteger-index identity. Next use Rogers-Szego/q-Hermite spectral measure or convergent basic-hypergeometric prescription, check both initial values and domain; proof/selection deferred.'
d.update({str(k):v for k,v in a.items()});p.write_text(json.dumps(d,indent=2)+'\n')
