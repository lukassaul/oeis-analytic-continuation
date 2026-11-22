from pathlib import Path
import json
R=Path(__file__).parent;p=R/'notes.json';d=json.loads(p.read_text());a={
6382:'Exact BurnsideGF for nx4 binary matrix orbits has repeated root-of-unity poles. Derivative partial fractions prove all actual n>=0 incl first1; no simple-pole assumption.',
6383:'Square binary-matrix orbit count, both dimensions vary; cannot reuse fixed-width rational handler from6382. Next exact two-permutation cycle-index sum and selected size kernel, a0=1 retained.',
6384:'Sensed unrooted planar maps: exact Burnside divisor sum and parity terms, a0=1 outside displayed n>0 expression. Next compatible divisor-index transform and origin normalization; rooted Gamma term alone insufficient.',
6385:'Unsensed planar maps equal average sensed plus reflection-fixed counts, a0=1. Next exact reflection spectrum and matched base kernels; averaging unknown continuations is not a proof.',
6390:'Sensed loopless maps with exact phi-weighted divisor sum and parity binomials, a0=1 outside n>0 formula. Next divisor-contour prescription with zero normalization; Gamma root term not full count.',
6403:'Unsensed2-connected map relation to sensed and reflection counts, actual offset1 first0 while sensed6402 starts2. Next reconcile initial convention and full Burnside kernel before averaging.',
6406:'Sensed2-connected simple maps, offset3 first1; finite bivariate-array diagonal sum. Next exact orbitGF/coefficient kernel, not sum over complex array bounds.',
6407:'Unsensed2-connected simple maps, offset3 first1; distinct reflection quotient and array diagonal. Next reflection-aware orbit kernel with n3 normalization.',
6408:'Exact genus1 nonseparable fixed-excess polynomial, actual offset2 first4; fixed binomial formula all-index, not fitted prefix.',
6409:'Exact Walsh binomial sum for fixed excess4 gives degree9 polynomial, actual n2=10; no arbitrary interpolation.',
6410:'Exact fixed-excess5 binomial/polynomial identity, actual n2=20; whole finite falling-product polynomial extends.',
6411:'Exact tree-rooted planar three-vertex polynomial n(n+1)(n+2)^2(n+3)/24 at actual n>=1, first3.',
6412:'Exact fixed four-vertex binomial sum/polynomial identity, a1=4; degree9 polynomial, sourceGF agrees all coefficients.',
6413:'Exact five-vertex polynomial with finite binomial factor, a1=5; no noninteger-dimensional tree model asserted.',
6414:'Exact toroidal tree-rooted quintic(n+1)(n+2)^3(n+3)/24, a0=1; polynomial continuation includes origin.',
6415:'Source polynomial binomial expression explicitly conjectural. Candidate, not verified; next derive exact Walsh coefficient formula and prove all n, rather than promote finite agreement.',
6416:'Exact cubic binomial(n+3,3)-3(n+1), actual n2=1. Values below2 not required; Gamma/binomial finite polynomial, not shifted hypergeometric fit.',
6417:'Source degree6 polynomial agrees actual startn2=1; GF polynomial part degree1 affects only unused0/1. Exact integer identity extended as polynomial.',
6418:'ImproperGF numerator degree11/den10 has quotient degree1; actual offset2 lies above polynomial-part support. Proper part repeated pole1 gives polynomial coefficients for all actual n>=2, no finite exception repair.',
6419:'Defining2^(2n+1)-C(2n+3,n+1)+C(2n+1,n), a0=0. Gamma ratio expression holomorphic Re z>-1; all-index factorial identity, signed-moment interpretation not separately audited.',
6420:'Fixed3-vertex bridge-free planar map GF in Catalan root g, actual n2=1. Next expand into shifted algebraic basis/jump kernel and verify exact indexing; GF variable not coefficient index.',
6421:'Fixed4-vertex bridge-free map rational expression in Catalan root, actual n2=1. Next algebraic partial fractions and normalized coefficient-index kernel; deferred routine mechanism.',
6422:'Exact toroidal two-face polynomial, actual n1=4; finite products give entire continuation.',
6423:'Exact toroidal three-face degree9 polynomial, actual n1=10; entire finite products, source attribution retained.',
6424:'Exact toroidal four-face degree12 polynomial, actual n1=20; no sample-fit proof.',
6425:'Toroidal maps fixed2vertices no bridges, actual n1=4; no exactGF given. Next recover Walsh bivariate enumeration and normalized coefficient kernel.',
6426:'Toroidal maps fixed3vertices no bridges, actual n1=10; cannot infer by duality from face-restricted class with extra separating-cycle condition. Next exactGF and all-index kernel.',
6427:'Toroidal maps fixed4vertices no bridges, actual n1=20. Next sourceGF and branch-normalized coefficient formula; no rational fit.',
6428:'Proved tail polynomial applies only n>1; at n1 gives-2 while actual0. Candidate full normalization unresolved; no arbitrary finite interpolation.',
6429:'Tail polynomial n>1 gives5 at n1 whereas required0. Candidate, keep initial exception and defer structurally selected normalization.',
6430:'Degree13 tail polynomial explicitly n>1, actual a1=0; full initial match/domain not established. Candidate only; next check n1 and exact all-index normalizing principle.',
6431:'Four-square unique-partition list has finite exceptional prefix and eventual a(n)=4a(n-3) only n>=16. ImproperGF includes transient; no tail spectrum promoted. Next natural full-index prescription, no arbitrary finite interpolation.'}
for k in list(range(6386,6390))+list(range(6391,6403))+[6404,6405]:
 ls=(R/'sources'/f'A{k:06}.seq').read_text().splitlines();name=next(l[11:] for l in ls if l.startswith('%N'));off=next(l[11:] for l in ls if l.startswith('%O'))
 a[k]=name+' Actual offset '+off+'. Rooting/orientation and forbidden face/vertex/loop/bridge conditions inspected separately. No exact formula in export; standard rooted Gamma/fixed-width rational handlers do not cover this variable-size unrooted orbit count. Next recover exact restriction-specific Burnside/cycle-index formula, then selected divisor/coefficient-index kernel with initial terms; no continuation found within bounded source-only pass.'
d.update({str(k):v for k,v in a.items()});p.write_text(json.dumps(d,indent=2)+'\n')
