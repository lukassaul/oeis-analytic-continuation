from pathlib import Path
import json
R=Path(__file__).parent;p=R/'notes.json';d=json.loads(p.read_text())
a={
6132:'Common-position condition A003231(n)=A003234(n); PARI floor-Beatty composition test inspected, actual first1. Ordered positions not simply Beatty values. Next derive exact symbolic admissible word/counting inverse before complex index.',
6133:'Common values A003231(x)=A003234(x) at x in A006132, first3; PARI floor-Beatty mechanism inspected. Needs position-index continuation of A006132 before composition; no formula established.',
6134:'Defining central-binomial partial sum equals compact arcsine integral of (t^(z+1)-1)/(t-1), t=4cos(theta)^2. Removable t1 value z+1, actual a0=1; all-index finite geometric-sum proof, holomorphic Re(z)>-1.',
6135:'Fixed characteristic-polynomial column T(n+2,2) of dimension-dependent negative Pascal matrix, first1. Fixed-column does not itself give finite spectrum in matrix size. Next derive minor/trace sum independent of dimension.',
6136:'Third characteristic-polynomial column T(n+3,3), first1. Next use exterior-power traces/minor identities to derive finite structural expression, not fit list or fractional matrix dimension.',
6137:'Defining quadratic1+n/2+9n^2/2, a0=1, polynomial continuation.',
6138:'Fixed recurrence a_n=a_(n-1)+3a_(n-2) with actual a0=1,a1=2, Binet coefficients from two initials. Entire fixed upper-log negative root.',
6139:'Central coefficient/EGF gives signed compact moments of2+2sqrt2*cos(theta), whose simple zeros permit holomorphic Re(z)>-1 using upper negative log. Includes a0=1; GF variable separated from index.',
6140:'Explicit erroneous version of A003406, failed obsolete source.',
6141:'Smallest-part=number-of-parts partition GF and Rogers-Ramanujan offset conflict inspected. Adopt actual offset1 first1; refuted rational GF not used. Next normalized theta coefficient kernel, not modular variable continuation.',
6145:'Ruth-Aaron distinct-prime-divisor sums equal for adjacent values, first5. Next derive admissible-pair counting inverse; arithmetic filter not index continuation.',
6146:'Common distinct-prime-divisor sum along A006145, first5. Integer composition identity exact but neither base ordered-rank map has verified analytic prescription. Next audit base and compatible domains.',
6147:'Formal reversion of Ramanujan tau GF, actual a1=1. Series inversion variable is not coefficient index. Next Lagrange coefficient form and modular/contour kernel with selection.',
6148:'Proper rational GF of binary4xn matrix orbits, with repeated roots of unity. Shared derivative partial-fraction formula treats multiplicities16,6,4,4,3,3 exactly; no simple-pole approximation. Actual a0=1.',
6149:'Source exact factorial ratio for three noncrossing Dyck paths gives Gamma product and a0=1. Domain Re(z)>-1/2 avoids numerator poles; no determinant of noninteger size invoked.',
6150:'Source exact four-path factorial ratio with constant3628800 gives Gamma product, n0=1. No EGF-variable continuation or size interpolation.',
6151:'Exact five-path factorial ratio with constant1316818944000 gives Gamma product, all actual n>=0 including1 at0.',
6152:'Shifted set-of-lists identity n*A000262(n-1). Laguerre tail Gamma(z+1)*1F1(2-z;2;-1) works integer n>=2 but at1 gives1-exp(-1), not required1. Candidate only; next resolve full-sequence analytic normalization.',
6153:'EGF1/(1-x exp x) finite sum inspected. Infinite reciprocal-Gamma version for positive n excludes required n0=1 (all k>=1 terms vanish there). No full continuation; next natural spectral prescription and initial normalization.',
6154:'EGF1/(1-sinh x), odd ordered partitions; asymptotic and mod-period theorem are not all-index formulas. Next bilateral geometric/Lerch expansion with zero-frequency atom and n0=1 normalization, selection deferred.',
6155:'EGF1/(2-x-exp x) is mgf of positive continuous mixture: sum_{k>=0} Integral exp(-2t)t^k/k! exp((t+k)x)dt. Mellin replacement(t+k)^z gives holomorphic Re(z)>-1 including a0=1. Exact Laplace/geometric argument, not asymptotic.',
6156:'Ternary squarefree words with growth bounds, actual a0=1. Finite forbidden-length transfer approximations are not exact infinite-language spectrum. Next convergent cluster/transfer operator with coefficient-index prescription.',
6157:'Defining (2n-1)n!/6, actual offset2 a2=1. Gamma(z+1)(2z-1)/6 valid all actual indices; no unused n0 convention imposed.',
6165:'Binary divide-and-conquer/min-most-significant-bit description and overlapping block claims inspected. One displayed block range appears broader than actualplateau behavior, so no unverified block formula used. Next exact piecewise dyadic identity and selected Mellin kernel.',
6166:'Ternary divide-and-conquer exact plateaux/linear blocks, a0=0. Piecewise real function not automatically holomorphic. Next complex Mellin/Fourier convergence and initial0 normalization.',
6171:'Factorization-pattern Euler product exponent tau(k), a0=1; multiple partition interpretations and asymptotics inspected. Next normalized coefficient kernel from Euler product, not zeta/GF-variable continuation.',
6172:'Defining1+F(2n+1)+(-1)^n L(n), a0=4. Nested Binet with fixed upper negative log proves every n>=0; source GF indexing dispute unnecessary for positive claim.',
6181:'Maximal partial Steiner triple systems, actual offset3 first1; maximal differs from maximum. Next exact orbit/design recursion and size-kernel mechanism; finite counts not interpolated.'}
for k,lag in [(6158,3),(6159,4),(6160,5)]:a[k]=f'Meta-Fibonacci a(n)=a(a(n-{lag}))+a(n-a(n-{lag})), initial {lag} ones at actual offset1. No fixed linear spectrum follows. Next prove total well-foundedness/frequency law then test selected analytic functional equation; asymptotic where present not identity.'
for k,j in [(6161,1),(6162,2),(6163,3),(6164,4)]:a[k]=f'Meta-Fibonacci shifted composition a(a(n-1)-{j})+a(n+{j}-a(n-1)), actual first1,1. Boundary indices require source convention and cannot just replace n byz. Next resolve complete initial rule and structural frequency recursion.'
for k,q in [(6167,2),(6168,3),(6169,4),(6170,5)]:a[k]=f'Factorization-pattern degree counts over F_{q}; Euler exponent divisor constraint involving irreducible counts, actual offset1 first1. Next derive exact constrained partition product then coefficient-index kernel; GF variable and field-size variable separated.'
for k in range(6173,6181):a[k]='Witt/Somos transform coordinate sequence; source divisor ghost identity b(n)=sum_{d|n}A074650(n/d,c(d)) inspected, actual offset1 and factorial scaling retained. Ordered divisor structure not ordinary finite exponential family. Next derive explicit ghost inversion/base family and selected analytic-index mechanism; no continuation found within bounded scope.'
d.update({str(k):v for k,v in a.items()});p.write_text(json.dumps(d,indent=2)+'\n')
