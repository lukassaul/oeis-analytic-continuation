from pathlib import Path
import json,hashlib,time,sys
from fractions import Fraction as Q
from math import comb,factorial,prod,gcd
R=Path(__file__).parent;lo,hi=map(int,sys.argv[1:3]);D=R/f'batch{1+(lo-5507)//50:02}-A{lo:06}-A{hi:06}';D.mkdir(exist_ok=True);PIN='22f61a38082e35fa4d80f1b8c92d0874238bd522';notes=json.loads((R/'notes.json').read_text());inp=json.loads((R/'inputs.json').read_text())
def save(p,o):p.write_text(json.dumps(o,indent=2,ensure_ascii=False)+'\n')
def sha(b):return hashlib.sha256(b).hexdigest()
def parse(n):
 a=f'A{n:06}';ls=(R/'sources'/f'{a}.seq').read_text().splitlines();f=lambda k:'\n'.join(l[11:] for l in ls if l.startswith('%'+k+' '));return dict(a=a,name=f('N'),offset=f('O'),start=int(f('O').split(',')[0]),F=f('F'),refs=f('D')+'\n'+f('H'),comments=f('C'),terms=[int(v) for l in ls if l[:2] in ['%S','%T','%U'] for v in l[11:].split(',') if v])
verification_started=time.time();S={n:parse(n) for n in range(lo,hi+1)};P={};checks={};candidates={5517,5554,5559,5560,5561,5562,5567}
def positive(n,formula,domain,proof,kind):
 if n in S:P[n]=dict(formula=formula,domain=domain,proof_template=proof,mathematical_class=kind)
for n,k in [(5513,6),(5514,8),(5515,10),(5516,12)]:positive(n,f'R_H(z-{k}), H(x)=1/2*((1/{k})*Sum_{{d|{k}}} phi(d)/(1-x^d)^({k}/d)+(1+x)/(1-x^2)^{(k+2)//2}); R_H is explicit partial-fraction transform in shared-proofs.md#rational','Entire C; all reciprocal-root logarithms fixed Arg in(-pi,pi], including upper log for negative bases. Repeated-pole binomials are finite polynomials.','bracelet','Dihedral weak compositions / proper rational')
positive(5522,'1+L(z)+B(2*z-1), B(w)=(exp(w*log(phi))-exp(w*(-log(phi)+i*pi)))/sqrt(5), L(w)=exp(w*log(phi))+exp(w*(-log(phi)+i*pi)), phi=(1+sqrt(5))/2','Entire C; logphi real; negative Binet base fixed upper log -logphi+i*pi.','binet','Fibonacci/Lucas exponential polynomial')
positive(5530,'1+Sum_{k>=1} (log(2))^k/k! * (exp(k*z*log(2))-exp(z*log(2^k-1)))','Entire C; positive-base real logarithms and locally uniform factorial-weighted convergence. Actual required integers n>=1.','boolean','Boolean inclusion-exclusion / entire discrete moment difference')
polys={5557:'(z+1)*(z+7)*(z+8)*(z+9)*(z+10)/120',5563:'z*(z+2)',5564:'(z-2)*z*(z+1)/2',5565:'(z^4+14*z^3+69*z^2+136*z+80)/4',5570:'8*z^2+9*z',5571:'4*(z+1)*(z+3)*(8*z+19)/3',5581:'(z-1)*z*(z+4)/6',5582:'z*(z+1)*(z+2)*(z+7)/24',5583:'z*(z+1)*(z+2)*(z+3)*(z+9)/120',5584:'z*(z+1)*(z+2)*(z+3)*(z+4)*(z+11)/720',5585:'z*(z+1)*(z+2)*(z+3)*(2*z+3)/120',5586:'z*(z+4)*(z+5)/6',5587:'z*(z+5)*(z+6)*(z+7)/24'}
for n,f in polys.items():positive(n,f,'Entire C; polynomial. Actual source offset retained.','polynomial','Finite polynomial')
positive(5558,'(1+cos(pi*z))/2*E(z)+(1-cos(pi*z))/2*O(z), E(z)=(z+1)*Gamma(z+1)^2/(Gamma(z/2+1)^2*Gamma(z/2+2)^2), O(z)=Gamma(z+1)*Gamma(z+2)/(Gamma((z+1)/2)*Gamma((z+3)/2)^2*Gamma((z+5)/2))','Meromorphic C; holomorphic Re z>-1; standard single-valued Gamma and cosine. Simplified inactive odd sector is regular at0.','catalan-parity','Catalan products / parity Gamma')
positive(5566,'(1+cos(pi*z))/2*E(z)+(1-cos(pi*z))/2*O(z), E(z)=Gamma(z+1)*Gamma(z+2)/(Gamma(z/2+1)^3*Gamma(z/2+2)), O(z)=Gamma(z+1)*Gamma(z+2)/(Gamma((z+1)/2)*Gamma((z+3)/2)^3)','Meromorphic C; holomorphic Re z>-1; standard Gamma and cosine, both sectors regular at0.','binomial-parity','Ballot binomial products / parity Gamma')
positive(5568,'C(z)*C(z+1), C(w)=Gamma(2*w+1)/(Gamma(w+1)*Gamma(w+2))','Meromorphic C; holomorphic Re z>-1/2; standard Gamma, no branch choices.','gamma','Consecutive Catalan Gamma product')
positive(5569,'4*exp((z-1)*log(16))*T(z)/T(1), T(z)=Gamma(z+1)*Gamma(z+1/2)*Gamma(z+3/2)*Gamma(z+12/5)/(Gamma(z)*Gamma(z+3)*Gamma(z+4)*Gamma(z+7/5))','Meromorphic C; holomorphic Re z>-1/2; reciprocal Gamma factors evaluated entire, standard Gamma and real log16.','ratio-gamma','First-order rational recurrence / Gamma quotient')
positive(5572,'Integral_2^6 x^z*sqrt(4-(x-4)^2)/(2*pi) dx','Entire C; logx real positive on[2,6]; nonnegative square-root density.','semicircle','Shifted semicircle / colored Motzkin moments')
positive(5573,'Integral_0^4 (6-x)^z*sqrt((4-x)/x)/(2*pi) dx','Entire C; real logarithm of6-x in[2,6], positive square-root density, integrable endpoints.','catalan-moment','Catalan beta moments / binomial transform')
positive(5578,'(exp((z+1)*log(2))+3+exp(i*pi*z))/6','Entire C; log2 real, negative base fixed upper log i*pi.','exponential','Parity exponential polynomial')
positive(5592,'exp(2*z*log(phi))+exp(-2*z*log(phi))-1, phi=(1+sqrt(5))/2','Entire C; real logphi; squared Binet bases both positive.','binet','Even Lucas exponential polynomial')
positive(5593,'(B(2*z+1)+B(2*z-1)+B(z+3)-2)/2, B(w)=(exp(w*log(phi))-exp(w*(-log(phi)+i*pi)))/sqrt(5), phi=(1+sqrt(5))/2','Entire C; real logphi; negative base fixed upper log -logphi+i*pi.','binet','Fibonacci exponential polynomial')
def ck(n,vals):
 vals=list(vals);assert vals==S[n]['terms'][:len(vals)],(n,vals,S[n]['terms'][:len(vals)]);checks[n]=len(vals)
def fib(n):
 if n==-1:return 1
 a,b=0,1
 for k in range(n):a,b=b,a+b
 return a
def luc(n):return 2 if n==0 else fib(n-1)+fib(n+1)
def cat(n):return comb(2*n,n)//(n+1)
def phi(d):return sum(gcd(j,d)==1 for j in range(1,d+1))
for n,d in S.items():
 st=d['start'];ks=range(st,st+5)
 if n in polys:
  f=polys[n].replace('^','**');ck(n,[Q(eval(f,{'z':Q(k)})) for k in ks])
 if 5513<=n<=5516:
  k=6+2*(n-5513);ck(n,[Q(sum(phi(t)*comb(m//t+k//t-1,k//t-1) for t in range(1,k+1) if k%t==0 and m%t==0),2*k)+Q(comb(m//2+k//2,k//2),2) for m in range(5)])
 if n==5522:ck(n,[1+luc(k)+fib(2*k-1) for k in ks])
 if n==5530:ck(n,[sum((-1)**(j+1)*comb(k,j)*2**(2**(k-j)) for j in range(1,k+1)) for k in ks])
 if n==5558:ck(n,[(2*(k//2)+1)*cat((k+1)//2)*cat(k//2) for k in ks])
 if n==5566:ck(n,[comb(k,k//2)*comb(k+1,(k+1)//2) for k in ks])
 if n==5568:ck(n,[cat(k)*cat(k+1) for k in ks])
 if n==5569:
  vals=[Q(4)]
  for k in range(2,6):vals.append(vals[-1]*Q(4*k*(2*k-1)*(2*k+1)*(5*k+7),(k-1)*(k+2)*(k+3)*(5*k+2)))
  ck(n,vals)
 if n==5572:ck(n,[sum(comb(k,2*j)*4**(k-2*j)*cat(j) for j in range(k//2+1)) for k in ks])
 if n==5573:ck(n,[sum((-1)**j*comb(k,j)*cat(j)*6**(k-j) for j in range(k+1)) for k in ks])
 if n==5578:ck(n,[(2**(k+1)+3+(-1)**k)//6 for k in ks])
 if n==5592:ck(n,[luc(2*k)-1 for k in ks])
 if n==5593:ck(n,[(fib(2*k+1)+fib(2*k-1)+fib(k+3)-2)//2 for k in ks])
verification_seconds=time.time()-verification_started

# Shared finite spectral, exponential, moment and parity handlers; not enumeration.
candidates.update({5649,5656})
positive(5608,'ones^T * Sum_{lambda in{1,39-3*sqrt(129),39+3*sqrt(129)}} exp((z-1)*log(lambda))*P_lambda*v, M=[[1,0,0],[2,6,12],[0,6,72]], v=[3,186,540]^T, P_lambda=Product_{mu!=lambda}(M-mu*I)/(lambda-mu)','Entire C; eigenvalues distinct positive, all logarithms real. Actual required indices n>=1.','finite-matrix','Finite-state cascade spectral exponential polynomial')
positive(5609,'4*(4+5*exp(z*log(28)))/9','Entire C; positive-base real logarithm; actualoffset1.','affine-exponential','Affine exponential polynomial')
positive(5610,'2*(exp(z*log(6))-1)/5','Entire C; positive-base real logarithm; actualoffset1.','affine-exponential','Affine exponential polynomial')
positive(5612,'exp(z*log(2))*Sum_{k>=1}(exp(z*log(k))-z*exp((z-1)*log(k)))/2^k','Entire C; all logs positive-base real; geometric weights give locally uniform absolute convergence. Actual indices n>=1.','ordered-bell','Ordered-Bell moment difference / exceptional onset')
positive(5618,'(12*exp(z*log(6))+8)/5','Entire C; real log6, includesa0=4.','affine-exponential','Affine exponential polynomial')
positive(5619,'C1*exp((z+1)*log(alpha1))+C2*exp((z+1)*log(alpha2))+48/49, s=sqrt(11), alpha1=16+4*s, alpha2=16-4*s, C1=(-1202+363*s)/(1960*s), C2=(1202+363*s)/(1960*s)','Entire C; s positive, both alpha bases positive, real logs. Required n>=2.','algebraic-exponential','Two-root algebraic exponential polynomial')
positive(5647,'exp(-z*log(2))/4 * Integral_R ((t+1)^(2*z)+(t-1)^(2*z))/cosh(pi*t/2) dt','Holomorphic Re z>-1/2; on negative bases use log|base|+i*pi, positive bases real log; improper zero points integrable. Real log2.','salie','Signed shifted hyperbolic-secant moments')
positive(5654,'Gamma(2*z+1)/(4*Gamma(z+1)^2)+(1+cos(pi*z))*Gamma(z+1)/(8*Gamma(z/2+1)^2)+(1-cos(pi*z))*Gamma(z)/(4*Gamma((z+1)/2)^2), with removable value at0 filled','Meromorphic C; holomorphic Re z>-1/2 after removable value at0. Standard Gamma and cosine. Actualrequiredn>=1.','reversal-binomial','Reversal Burnside / parity Gamma')
for n,d in S.items():
 ks=range(d['start'],d['start']+5)
 if n==5608:
  v=[3,186,540];vals=[]
  for j in range(5):vals.append(sum(v));v=[v[0],2*v[0]+6*v[1]+12*v[2],6*v[1]+72*v[2]]
  ck(n,vals)
 if n==5609:ck(n,[Q(4*(4+5*28**k),9) for k in ks])
 if n==5610:ck(n,[Q(2*(6**k-1),5) for k in ks])
 if n==5618:ck(n,[Q(12*6**k+8,5) for k in ks])
 if n==5612:
  def stirl(n,k):
   row=[1]+[0]*n
   for m in range(1,n+1):row=[0]+[row[j-1]+j*row[j] for j in range(1,n+1)]
   return row[k]
  def Pn(n):return sum(factorial(j)*stirl(n,j) for j in range(n+1))
  ck(n,[2]+[2**(k+1)*(Pn(k)-k*Pn(k-1)) for k in range(2,6)])
 if n==5619:
  import sympy as sp
  s=sp.sqrt(11);c1=(-1202+363*s)/(1960*s);c2=(1202+363*s)/(1960*s)
  ck(n,[int(sp.simplify(c1*(16+4*s)**(k+1)+c2*(16-4*s)**(k+1)+sp.Rational(48,49))) for k in ks])
 if n==5647:
  import sympy as sp
  ck(n,[Q(sum(int((-1)**j*sp.euler(2*j))*comb(2*k,2*j) for j in range(k+1)),2**k) for k in ks])
 if n==5654:ck(n,[Q(comb(2*k-1,k)+comb(k-1,k//2),2) for k in ks])

verification_seconds=time.time()-verification_started

candidates.add(5685)
for n,p,div in [(5665,1,2),(5666,2,4)]:positive(n,f'(exp((z+{p})*log(1+sqrt(3)))-exp((z+{p})*(log(sqrt(3)-1)+i*pi)))/({div}*sqrt(3))-1','Entire C; positive root real log, negative root upper log log(sqrt3-1)+i*pi.','hanoi','Cyclic Hanoi affine Binet')
for n,sign,den in [(5667,'+', '2'),(5668,'-', '2*sqrt(10)')]:positive(n,f'(exp(z*log(3+sqrt(10))){sign}exp(z*(log(sqrt(10)-3)+i*pi)))/({den})','Entire C; negative base3-sqrt10 upper log log(sqrt10-3)+i*pi; positive base real log.','quadratic-binet','Quadratic convergent Binet with conventional seed')
G='G(w)=(1+cos(pi*w))/2*exp(w/2*log(2))+(1-cos(pi*w))/2*exp((w-1)/2*log(2))'
B='B(w)=(exp(w*log(phi))-exp(w*(-log(phi)+i*pi)))/sqrt(5), phi=(1+sqrt(5))/2'
for n,f in [(5672,'B(z+1)-G(z)'),(5673,'B(z+2)-G(z+1)-G(z)+1'),(5674,'exp((z-1)*log(2))+G(z)+G(z-1)-B(z+3)')]:positive(n,f+', '+G+', '+B,'Entire C; real log2/logphi, fixed upper negative Binet log. Cosine parity continuation, no floor at complex arguments.','fib-parity','Fibonacci / parity exponential polynomial')
Hs={5676:'(1-x)^3/((1-x)^4-x^5)',5682:'1/((x^3+x^2-1)*(x^3-x^2+2*x-1))',5683:'(1-x^2-x^3-x^4-x^5)/(1-2*x+x^4+x^6)',5684:'1/((x^2+x-1)*(x^2-x+1)*(x^4+x^2-1))',5686:'(x+x^2)/(1-x^2-x^5)',5687:'1/((1-x^2-x^5)*(1-2*x+x^2-x^5))',5688:'(1-x^2+x^3-2*x^5-x^6-x^7-x^8-x^9)/((1-x^2-x^5)*(1-2*x+x^2-x^5))',5689:'(1+x^2+x^3+x^4+x^5)/(1-2*x+x^2-x^6)',5690:'1/((x^3-x+1)*(x^3+x-1)*(x^6+x^2-1))',5691:'(1-x^2+x^3-2*x^6-x^7-x^8-x^9-x^10-x^11)/((x^3-x+1)*(x^3+x-1)*(x^6+x^2-1))'}
for n,H in Hs.items():
 if n in S:positive(n,f'R_H(z-{S[n]["start"]}), H(x)={H}; partial-fraction transform R_H explicitly defined in shared-proofs.md#rational','Entire C; fixed root logs Arg(-pi,pi], repeated poles retain polynomial binomials. Proper H after removing actual shift.','twopins-rational','Proper rational / shifted coefficient index')
positive(5698,'(1-cos(pi*z))/2*A((z+1)/2)+(1+cos(pi*z))/2*D(z/2), A(w)=(exp((3*w+3)*log(2))+exp(i*pi*w))/9, D(w)=(exp((3*w+5)*log(2))-5*exp(i*pi*w))/9','Entire C; real log2, upper log of-1 fixedi*pi. Requiredn>=1.','interleaving','Interleaved exponential families / parity')
positive(5700,'6*Gamma(2*z+1)*Gamma(2*z+3)/(Gamma(z+1)*Gamma(z+2)*Gamma(z+3)*Gamma(z+4))','Meromorphic C; holomorphic Re z>-1/2; standard Gamma. Includesa0=1.','catalan-determinant','Catalan determinant / Gamma quotient')
positive(5701,'(z+1)*(z+2)*(z+3)*(z+6)/12','Entire C; polynomial, includesa0=3.','polynomial','Quartic polynomial')
for n,d in S.items():
 ks=range(d['start'],d['start']+5)
 if n in(5665,5666):
  vals=[0,1 if n==5665 else 2]
  for j in range(3):vals.append(2*vals[-1]+2*vals[-2]+3)
  ck(n,vals)
 if n in(5667,5668):
  vals=[1,3] if n==5667 else [0,1]
  for j in range(3):vals.append(6*vals[-1]+vals[-2])
  ck(n,vals)
 if n==5672:ck(n,[fib(k+1)-2**(k//2) for k in ks])
 if n==5673:ck(n,[fib(k+2)-2**((k+1)//2)-2**(k//2)+1 for k in ks])
 if n==5674:ck(n,[Q(2)**(k-1)+Q(2)**(k//2)+Q(2)**((k-1)//2)-fib(k+3) for k in ks])
 if n in Hs:
  import sympy as sp
  x=sp.Symbol('x');h=sp.cancel(sp.sympify(Hs[n].replace('^','**')));num,den=sp.fraction(h);assert sp.degree(num,x)<sp.degree(den,x);assert den.subs(x,0)!=0
  ck(n,[int(sp.expand(sp.series(h,x,0,5).removeO()).coeff(x,k)) for k in range(5)])
 if n==5698:ck(n,[((2**(3*((k+1)//2)+3)+(-1)**((k+1)//2))//9) if k%2 else ((2**(3*(k//2)+5)-5*(-1)**(k//2))//9) for k in ks])
 if n==5700:ck(n,[cat(k)*cat(k+2)-cat(k+1)**2 for k in ks])
 if n==5701:ck(n,[Q((k+1)*(k+2)*(k+3)*(k+6),12) for k in ks])

verification_seconds=time.time()-verification_started

candidates.add(5725)
for n,m in [(5708,6),(5709,7),(5710,8),(5711,9)]:
 H=f'1/(1-x-x^{m})' if n!=5711 else '(1+x^8)/(1-x-x^9)'
 positive(n,f'R_H(z), H(x)={H}; R_H is the exact partial-fraction transform in shared-proofs.md#rational','Entire C; fixed root logsArg(-pi,pi], repeated-pole polynomials retained.','lag-rational','Finite lag recurrence / proper rational')
for n,m in [(5712,4),(5714,6),(5715,7),(5716,8)]:positive(n,f'Sum_{{j=0..{m//2}}} falling(z,{m}-j)/(j!*({m}-2*j)!), falling(z,r)=Product_{{h=0..r-1}}(z-h)','Entire C; explicit finite polynomial, no Gamma quotient singularities.','fixed-trinomial','Fixed-column trinomial polynomial')
positive(5717,'Integral_0^pi cos(theta)*exp(z*Log(1+2*cos(theta))) dtheta/pi','Holomorphic Re z>-1; real log on positive bases, upper log|base|+i*pi on negative; simple zero theta=2pi/3 integrable.','fourier-moment','Next-central trinomial Fourier moment')
positive(5718,'binom(z+2,2)+binom(z+3,3)+binom(z+4,4), fixed-lower binomials evaluated as falling-factorial polynomials','Entire C; polynomial with actuala0=3.','polynomial','Shifted quadrinomial finite polynomial')
positive(5719,'2*binom(z,2)+6*binom(z,3)+4*binom(z,4)+binom(z,5), fixed-lower binomials are polynomials','Entire C; polynomial, actualrequiredn>=2.','polynomial','Quadrinomial finite polynomial')
positive(5720,'binom(z,2)+7*binom(z,3)+10*binom(z,4)+5*binom(z,5)+binom(z,6), fixed-lower binomials are polynomials','Entire C; polynomial, actualrequiredn>=2.','polynomial','Quadrinomial finite polynomial')
for n,weight in [(5721,'1'),(5724,'cos(theta)')]:positive(n,f'Integral_0^(2*pi) {weight}*exp(z*log(16*cos(theta)^2*cos(theta/2)^2)) dtheta/(2*pi)','Holomorphic Re z>-1/2; real log of nonnegative kernel away its quadratic zeros, improper values integrable.','quadrinomial-moment','Even-row quadrinomial compact positive-base moment')
for n,d in S.items():
 ks=range(d['start'],d['start']+5)
 if 5708<=n<=5711:
  m=n-5702;v=[1]*(m-1)+[2 if n==5711 else 1]
  for k in range(m,m+5):v.append(v[k-1]+v[k-m])
  ck(n,v[:5])
 if n in(5712,5714,5715,5716):
  m={5712:4,5714:6,5715:7,5716:8}[n];ck(n,[sum(Q(prod(k-h for h in range(m-j)),factorial(j)*factorial(m-2*j)) for j in range(m//2+1)) for k in ks])
 if n==5717:ck(n,[sum(comb(k,2*j+1)*cat(j)*(2*j+1) for j in range((k-1)//2+1)) for k in ks])
 if n==5718:ck(n,[comb(k+2,2)+comb(k+3,3)+comb(k+4,4) for k in ks])
 if n==5719:ck(n,[sum(c*comb(k,j) for j,c in [(2,2),(3,6),(4,4),(5,1)] if j<=k) for k in ks])
 if n==5720:ck(n,[sum(c*comb(k,j) for j,c in [(2,1),(3,7),(4,10),(5,5),(6,1)] if j<=k) for k in ks])
 if n in(5721,5724):
  vals=[]
  for k in ks:
   a=[1]
   for j in range(2*k):
    b=[0]*(len(a)+3)
    for h,v in enumerate(a):
     for t in range(4):b[h+t]+=v
    a=b
   vals.append(a[3*k-(n==5724)])
  ck(n,vals)

verification_seconds=time.time()-verification_started

entries=[]
for n,d in S.items():
 note=notes.get(str(n))
 if False:
  note='String-state representation/mass-level coefficients; ordinary partition/product GF route inspected, not coefficient-index continuation. Actual offset and initial coefficients retained. Next: retrieve exact sector GF and examine a branch-normalized coefficient kernel; literature and contour selection deferred.'
  if n==5304:note+=' Source explicitly queries product exponent continuation; do not infer it from displayed prefix.'
  if n in (5309,5310):note+=' Source rejects or doubts the old rational GF; it is not used.'
 assert note,n
 p=P.get(n);status='verified_positive' if p else 'candidate_formula_proof_deferred' if n in candidates else 'screened_unresolved'
 rr=dict(oeis_identifier=d['a'],sequence_identity=d['name'],mathematical_class=p['mathematical_class'] if p else d['name'],actual_offset=d['offset'],exceptional_term_handling=dict(first_terms=d['terms'][:8],first_actual_index=d['start'],scope=note),explicit_continuation_formula=p['formula'] if p else None,candidate_formula_or_mechanism=(d['F']+'; '+note) if n in candidates else None,analytic_domain_and_branches=p['domain'] if p else None,derivation_proof_status='structural_all_index_verified' if p else 'candidate_proof_deferred' if n in candidates else 'source_obsolete' if n==5693 else 'no_continuation_found_in_bounded_scope',derivation=note,proof_references=['shared-proofs.md#'+p['proof_template']] if p else [],integer_identity_source=f'sources/{d["a"]}.seq:%N,%F',integer_verification=dict(exact_diagnostic_terms=checks.get(n,0),not_all_index_proof=True,independent_enumeration=False),uniqueness_status='deferred',admissible_function_class=None,literature_status='unresolved',exact_publication_evidence=None,search_scope='Pinned OEIS entry definitions, offsets, initial terms, formulas and reference trail only; no external publication contents checked in this breadth-first cohort.',provisional_research_interest_score=1 if p else None,score_rationale='Routine catalogue construction; deeper promise separate.' if p else 'Unscored; first-pass failure is not low interest.',investigation_status='failed' if n==5693 else 'provisional',continuation_outcome='continuation_found' if p else 'candidate_formula' if n in candidates else 'source_obsolete' if n==5693 else 'no_continuation_found',rigorous_continuation=bool(p),distinguished_continuation=False,F_i=dict(exact_expression='Substitute z=i in: '+p['formula'],numerical_evaluation='deferred') if p else None,attempted_methods=note,next_test='Literature/selection audit deferred; any paper contribution must exceed routine substitution.' if p else note,novelty='PROVISIONAL; none claimed',journal_viability='not a manuscript candidate',screening_protocol='breadth-first-v1',audit_scope='First pass with shared structural proofs for positives; extensive literature, uniqueness, independent enumeration, numerical Fi deferred.',method_version=2,scoring_policy_version=2,retrieval_provenance=dict(commit=PIN,url=f'https://raw.githubusercontent.com/oeis/oeisdata/{PIN}/seq/{d["a"][:4]}/{d["a"]}.seq',sha256=sha((R/'sources'/f'{d["a"]}.seq').read_bytes())))
 entries.append(dict(oeis=d['a'],review_status='SCREENED',continuation='YES' if p else 'CANDIDATE' if n in candidates else 'NO',literature='UNRESOLVED',F_i=rr['F_i'],screening_protocol='breadth-first-v1',research_record=rr))
counts=dict(first_pass_screens=len(entries),verified_positives=len(P),found=len(P),rigorous=len(P),candidate_formulas_awaiting_proof=sum(n in candidates for n in S),unresolved_screens=sum(n not in P and n not in candidates and n!=5693 for n in S),failed_obsolete_records=int(5693 in S),fully_audited_analyses=0,distinguished=0,pending_source_failures=0,unaudited_literature_and_selection=len(entries),exact_diagnostic_checks=sum(checks.values()),new_manuscript_candidates=0)
ledger=dict(schema_version=2,methodology_version=2,scoring_policy_version=2,screening_protocol='breadth-first-v1',run_date='2026-11-19',entries=entries,new_batch_counts=counts,next_untouched_accession=f'A{hi+1:06}',master_cumulative_totals=None,cohort_note='Do not pool with prior deeper audit yield; historical master/recovery unreconciled; earlier106 gaps including A002560 retained.')
save(D/'ledger.json',ledger);save(D/'deferred-work.json',[dict(oeis=e['oeis'],status=e['research_record']['derivation_proof_status'],next_test=e['research_record']['next_test']) for e in entries]);save(D/'statistics.json',dict(counts=counts,screening_protocol='breadth-first-v1',ratios=dict(found_screened=f'{len(P)}/{len(entries)}',rigorous_screened=f'{len(P)}/{len(entries)}',rigorous_found=f'{len(P)}/{len(P)}',distinguished_screened=f'0/{len(entries)}',distinguished_found=f'0/{len(P)}',fully_audited_screened=f'0/{len(entries)}'),global_coverage='Unknown pending master reconciliation; only this batch counted.'))
(D/'sources').mkdir(exist_ok=True)
for n in S:(D/'sources'/f'A{n:06}.seq').write_bytes((R/'sources'/f'A{n:06}.seq').read_bytes())
save(D/'source-checksums.json',{p.name:sha(p.read_bytes()) for p in sorted((D/'sources').glob('*.seq'))});save(D/'research-candidates.json',dict(new_ranked_leads=[],manuscript_candidates=[],inherited_queue='Preserved; no reranking.'))
pre='supplements/2026-11-19/'+D.name;resume=dict(latest_run_id=D.name,latest_ledger=pre+'/ledger.json',latest_resume_metadata=pre+'/resume.json',next_untouched_supplemental_cursor=f'A{hi+1:06}',ledger_sha256=sha((D/'ledger.json').read_bytes()),unreconciled_master=True,earliest_inherited_pending='A002560',screening_protocol='breadth-first-v1',counts_this_batch=counts)
save(D/'resume.json',resume)
retr=json.loads((R/('retrieval-times-fifth.json' if lo>=5707 else 'retrieval-times-fourth.json' if lo>=5657 else 'retrieval-times-extra.json' if lo>=5607 else 'retrieval-times.json')).read_text());tim=dict(retrieval_wall_seconds_for_source_group=retr['wall_seconds'],retrieved_group_size=len(retr['files']),analysis_and_setup_elapsed_seconds=time.time()-inp['started_epoch']-verification_seconds,phase_overlap_note='Source retrieval overlapped analysis/setup; do not add wall durations. Analysis/setup is elapsed residual excluding measured small verification compute; includes connector setup.',verification_compute_seconds=verification_seconds,measured_until_epoch=time.time(),verification_compute_scope='Exact small indexing diagnostics only; timed together with record building; persistence timing recorded separately after verified commit.');save(D/'timing.json',tim)
rows='\n'.join(f'|{e["oeis"]}|{e["continuation"]}|{e["research_record"]["sequence_identity"].replace("|","/") }|' for e in entries)
(D/'STATUS.md').write_text(f'# Breadth-first screens, 2026-11-19\n\nA{lo:06}–A{hi:06}: {counts}.\n\nAll records provisional for full investigation. Literature and selection not assessed; scores separate from success. No new research lead or manuscript candidate. See [ledger](ledger.json), [statistics](statistics.json), [deferred work](deferred-work.json), [shared proofs](shared-proofs.md), [timing](timing.json).\n\nNext cursor after verified commit: A{hi+1:06}. Earlier106 gaps/earliest A002560 and November7/8/9 reconciliation remain. Current master totals unknown. Library master live read/version guards unavailable; identities unchanged. No public release or schedule change.\n\n|OEIS|Outcome|Identity|\n|---|---|---|\n'+rows+'\n')
print(json.dumps(dict(directory=str(D),counts=counts)))
