from pathlib import Path
import json
p=Path(__file__).parent/'notes.json';d=json.loads(p.read_text());a={
6357:'Fixed fence-times-chain antichain GF proper with squarefree degree4 denominator; all actual indices0.. retained. Exact spectral partial fractions, no asymptotic used.',
6358:'Fixed chain4 fence antichain proper rationalGF degree5, initials1,5. Exact root residues and fixed logarithms give entire continuation.',
6359:'Use full PaulHanna GF with six-degree denominator, matching actual a0=1,a1=6; older Goebel numerator gives different initials and is not used. Exact rational handler includes all actual indices.',
6360:'Order ideals of fixed P=[2]x[2]x[3] times[n] equal weak order-preserving maps P->[n+1]. P-partition linear-extension formula gives explicit finite polynomial in n without relying on empiricalGF. Actual a0=1.',
6361:'Fixed P=[2]x[2]x[4], size16. Order-polynomial linear-extension formula proves all n>=0 including a0=1; empirical numerator not needed or promoted.',
6362:'Fixed P=[2]x[2]x[5], size20. Explicit sum over linear extensions gives exact degree20 order polynomial, no large enumeration performed; a0=1.',
6363:'Boolean lattice B4 size16; source order-preserving map identity into[n+1] yields same finite linear-extension polynomial mechanism, a0=1. No uniqueness audit.',
6364:'Ranked list with even bit parity ignoring last bit, actual offset1 first0. Recurrences are offset0 and closed formula conjectural. Next digital transfer/counting inverse with correct shift; no analytic floor substitution.',
6365:'Binary-tree partition nonlinear square-root limit/AGM-like GF, a0=1. Next fixed branch and convergent coefficient kernel; AGM parameter continuation is not index continuation.',
6366:'Known exact cyclic-plane-partition product incl empty product a0=1, Barnes/Gamma route routine. Candidate product continuation audit deferred: derive finite-product quotient, domain/zeros and full origin normalization before YES.',
6367:'Proper rationalGF with squared Fibonacci denominator, repeated poles handled by derivative partial fractions, including initial1,0,2. No simple-pole shortcut.',
6368:'Defining amusical permutation gives period4 affine polynomials. Entire formula3z(3+cos pi z)/8+sin(pi z/2)/4 matches every residue including0. Not a theorem about iteration behavior.',
6369:'Defining period3 affine permutation, actual a0=0; finite Fourier selectors give full entire formula, no round used at complex arguments.',
6370:'Single-step Collatz map equals(7z+2-(5z+2)cos pi z)/4 on integers including0; entire parity formula. Says nothing about Collatz orbit conjecture or preferred dynamics between integers.',
6371:'Reduced positive-definite binary forms indexed by admissible negative discriminants; offset1 first1. Next exact rank-to-discriminant convention and class-number trace/Mellin kernel, no continuation of auxiliary zeta variable.',
6372:'Lovelock invariant count equivalently unlabeled2-in/2-out directed multigraphs, a0=1. Exact partition/cycle-index coefficient extraction inspected. Next fixed structural graph kernel, not summation over complex partitions.',
6373:'Euler-Lagrange curvature-tensor term counts, a0=1. Next derive exact diagram/orbit species and coefficient kernel with convention for tensor symmetries; no fit of small enumeration.',
6374:'Reduced binary forms of discriminant-4n include imprimitive forms, first1; not primitive class number alone. Next weighted Hurwitz-class-number decomposition and correct unweighted/initial normalization.',
6375:'Indefinite binary-form cycle classes use coarser equivalence identifying sign/swap forms and special square determinants. Next exact reduction convention/counting kernel; naive class-number L-function variable is different.',
6376:'Indecomposable positive definite integral ternary forms determinant n, offdiagonal entries doubled in quadratic polynomial. Initialthree0, a4=1 retained. Next mass/class-number distinction and selected index mechanism.',
6377:'Ordered determinants of indecomposable indefinite ternary forms, first8. Value discriminant parameter differs from ranked admissible-list index. Next classify allowed determinants and rank inverse.',
6378:'Prime self-numbers use decimal digit-sum generator exclusion, first3. Next exact counting inverse with prime and digit filters; no naive nth-prime formula.',
6379:'Noncyclic finite simple groups by number of conjugacy classes, firstfour0. Classification bounds/finiteness for each class count not analytic formula. Next family decomposition with exact overlap/exception conventions.',
6380:'Binary4xn matrix orbits proper rationalGF with repeated roots of unity; derivative partial fractions yield exact polynomial-exponential continuation incl a0=1.',
6381:'Binary nx3 matrix/complement orbits, exact Burnside rationalGF and cube-labeling interpretation. Repeated-pole coefficient formula handles all actual n>=0 incl1,1; entire with fixed logs.'}
d.update({str(k):v for k,v in a.items()});p.write_text(json.dumps(d,indent=2)+'\n')
