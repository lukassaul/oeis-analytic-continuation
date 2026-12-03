from pathlib import Path
import json,re,time
import sympy as s
R=Path(__file__).parent;x=s.symbols('x');notes={};pending=[];cand=[];positive={};diag={};rational={};t=time.time()
for n in range(9857,10001):
 ls=(R/'sources'/f'A{n:06}.seq').read_text().splitlines();f=lambda k:[l[11:] for l in ls if l[:2]=='%'+k];name=' '.join(f('N'));off=f('O')[0];a=[int(v) for v in ','.join(sum([f(k) for k in 'STU'],[])).split(',') if v.strip()];note=f'{name} Actual offset{off}, first terms{a[:6]}; all printed formulas/reference trails and program conventions inspected. '
 if n in range(9964,9993):
  b=n-9944;assert a[:8]==[b**j for j in range(8)];positive[n]=[f'exp(z*log({b}))','Entire; real logarithm of positive base.','power'];diag[n]=8;note+=f'Definition is {b}^n with actuala0=1. Shared power identity gives all-index entire continuation with fixed real log, not sample interpolation. Alternate combinatorial interpretations not independently audited.'
 elif n==9940:positive[n]=['Gamma(z+1)*1F1(-z;1;1)','Holomorphic Re z>-1; 1F1 defining series, no branch.','laguerre'];note+='Terminating 1F1(-n;1;1) is Laguerre L_n(1), exact all-index identity includinga0=1,a1=0. Nonterminating 1F1 entire in parameter; Gamma halfplane coversi/actualn. U formula is separate source evidence.'
 elif n==9947:positive[n]=['delta_0(z)*(2*z/3)+delta_1(z)*(z-1)/3+delta_2(z)*(2*z-1)/3','Entire; delta_r(z)=sum_(k=0..2) exp(2*pi*i*k*(z-r)/3)/3.','residue'];note+='Each block [2q,q,2q+1] occurs at3q,3q+1,3q+2 by insertion rule; finite Fourier selectors give exact entire formula, includinga0=a1=0.'
 elif 'Coordination sequence' in name:
  gfs=[v[6:] for v in f('F') if v.startswith('G.f.: ')]
  if n==9943:gfs=['(1+4*x+12*x^2+10*x^3-5*x^4+2*x^5)/(1-x^2)/(1-x)^2']
  if not gfs:pending.append(n);note+='Precise site graph/adjacency or exact GF absent. Shared Irvine PDF inaccessible via web and direct403. PENDING definition, not screened/NO. Next obtain pinned graph and site-orbit representative or exact GF; do not infer from finite values.'
  else:
   text=gfs[-1].split('. -')[0].replace('(End)','').rstrip('. ')
   g=s.cancel(s.sympify(text.replace('^','**'),locals={'x':x}));N,Q=map(lambda v:s.Poly(v,x),s.fraction(g));quo,rem=s.div(N,Q);v=[]
   for j in range(8):v.append(s.cancel((N.nth(j)-sum(Q.nth(k)*v[j-k] for k in range(1,min(j,Q.degree())+1)))/Q.nth(0)))
   assert v==a[:8],(n,v,a[:8]);diag[n]=8;rational[n]={'GF':text,'N':str(N.as_expr()),'Q':str(Q.as_expr()),'quotient':str(quo.as_expr()),'proper_numerator':str(rem.as_expr()),'first8':list(map(str,v))}
   if quo.is_zero:
    positive[n]=[f'R(z; N={N.as_expr()}, Q={Q.as_expr()})','Entire; R is shared repeated-pole coefficient formula, fixed principal logs of reciprocal nonzero poles.','rational'];note+='GF strictly proper; partial-fraction coefficient identity proves entire index formula for alln>=0 includingorigin. Repeated poles retained, source GF identity used; graph enumeration not independently proved.'
   else:cand.append(n);note+=f'Exact GF division gives polynomial quotient {quo.as_expr()}; proper-tail coefficients at exceptional initial indices differ by this finite polynomial. Candidate tail only, not full index continuation. Next structural normalization recovering every actual initial term; no arbitrary finite patch or Fi.'
 elif n in [9963,9998,9999]:note+='Two-parameter factorial/Barnes/power formula continues fixed rows or columns, not flattened triangular index. Next selected analytic decoding preserving all row-boundary jumps; no flattened coefficient-index continuation established in bounded pass.'
 elif n in [9993,9995]:note+='Finite list (512 increasing-digit terms or1023 decreasing-digit terms); no arbitrary finite entire interpolation admitted. Next investigate a structurally defined extension beyond digit-set boundary before analytic index; no continuation found in bounded scope.'
 elif n in [9994,9996]:note+='Digit-order language gives exact combinatorial ranking by length and multisets. Binomial asymptotic/counting or fixed-length continuation is not ordered list index. Next selected analytic inverse counting prescription with threshold exceptions; bounded unresolved.'
 elif n in [9929,9949]:note+='Greedy factorial digit algorithm involves floor and successive residuals of a fixed constant. Exact integer rule not holomorphic index. Next a selected Mellin/digital residual representation controlling all floor thresholds; no continuation found in bounded scope, no impossibility claim.'
 elif n==9944:note+='Program specifies decimal reversal and divisor-concatenation membership, with nonzero final digit; ordered qualifying integers differ from product variables. Next exact digit-language counting and selected inverse; no standard finite-spectrum/Gamma route in bounded scope.'
 elif n==9997:note+='Hyperplane regions divided by2^n*n! encode admissible probability orderings, a growing-dimensional arrangement. Next size-independent operator/recurrence with exact all-size count before complexn. No continuation established; source bounds and small equality not proof.'
 elif n==10000:cand.append(n);note+='Defining n^2+2 applies onlyn>0, actuala0=1. Polynomial continuation gives2 at0. GF division has constant quotient-1. Candidate polynomial tail missesorigin; no arbitrary delta patch or full Fi. Next structurally selected origin normalization.'
 else:note+='Bounded structural triage leaves index continuation unresolved; next verify source identity and selected transform, not an arbitrary interpolation.'
 notes[str(n)]=note
for f,v in [('notes.json',notes),('pending.json',pending),('candidates.json',cand),('positives.json',positive),('diagnostic-counts.json',diag),('rational-gfs.json',rational)]:(R/f).write_text(json.dumps(v,indent=2))
(R/'extra.py').write_text("for n,v in json.load(open(R/'positives.json')).items():add(int(n),*v)\n")
(R/'shared-proofs.md').write_text('''# Shared proofs, breadth-first-v1, December3

## power
For each positive real base b in record, exp(z log b) is entire and equals b^n for every integer n, initial1 included. logb real fixed. No intrinsic uniqueness claim.

## rational
For strictly proper N(x)/Q(x), Q(0)!=0, write exact partial fractions sum_(lambda,j) c_(lambda,j)/(1-lambda*x)^j. Lambda are reciprocals of nonzero roots ofQ, j up to each multiplicity, c uniquely determined by rational identity. Define R(z;N,Q)=sum c_(lambda,j)*[product_(h=1..j-1)(z+h)/(j-1)!]*exp(z Loglambda), fixed principal logarithms (negative real lambda usesupper log). This is a finite entire expression. Binomial series gives equality to all ordinary coefficients n>=0, repeated poles and origin included. Polynomial quotient is never discarded: nonzero quotient means candidate normalization pending, not positive. Exact N,Q,division and diagnostic coefficients in rational-gfs.json. Source rational GF is the structural integer identity; no independent graph enumeration or publication novelty audit claimed.

## laguerre
1F1(-n;1;1)=sum_(k=0..n) (-1)^k*binomial(n,k)/k!=L_n(1) by the Laguerre polynomial identity. Thus Gamma(z+1)1F1(-z;1;1) matches defining a(n) at every actualn>=0, including0=1,1=0. The 1F1 series converges normally on compact z (ratio grows factorially in denominator), so it is entire in z; Gamma holomorphic Re z>-1. No branch.

## residue
At integer n=3q+r the insertion definition gives a(3q)=2q,a(3q+1)=q,a(3q+2)=2q+1. Finite Fourier delta_r(z) equals1 or0 on appropriate integer residues. The record formula is entire, uses only integer polynomial powers, and covers actualinitial0,0,1. No complex floors.
''')
print('prepared',len(notes),'positives',len(positive),'candidates',len(cand),'pending',len(pending),'seconds',time.time()-t)
