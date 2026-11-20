from pathlib import Path
import json,hashlib,time,sys,re
from math import comb,factorial,prod
from fractions import Fraction as Q
import sympy as sp
R=Path(__file__).parent;lo,hi=map(int,sys.argv[1:3]);D=R/f'batch{({5732:1,5782:2,5832:3,5857:4,5907:5,5932:6}[lo]):02}-A{lo:06}-A{hi:06}';D.mkdir(exist_ok=True);PIN='22f61a38082e35fa4d80f1b8c92d0874238bd522';notes=json.loads((R/'notes.json').read_text());inp=json.loads((R/'inputs.json').read_text())
def save(p,o):p.write_text(json.dumps(o,indent=2,ensure_ascii=False)+'\n')
def sha(b):return hashlib.sha256(b).hexdigest()
def parse(n):
 a=f'A{n:06}';ls=(R/'sources'/f'{a}.seq').read_text().splitlines();f=lambda k:'\n'.join(l[11:] for l in ls if l.startswith('%'+k+' '));return dict(a=a,name=f('N'),offset=f('O'),start=int(f('O').split(',')[0]),F=f('F'),refs=f('D')+'\n'+f('H'),comments=f('C'),terms=[int(v) for l in ls if l[:2] in ['%S','%T','%U'] for v in l[11:].split(',') if v])
verification_started=time.time();S={n:parse(n) for n in range(lo,hi+1)};P={};checks={};candidates={5768,5773,5775,5777};failed={5734,5780,5781};x=sp.Symbol('x')
def positive(n,formula,domain,proof,kind):
 if n in S:P[n]=dict(formula=formula,domain=domain,proof_template=proof,mathematical_class=kind)
def ck(n,v):
 v=list(v);assert v==S[n]['terms'][:len(v)],(n,v,S[n]['terms'][:len(v)]);checks[n]=len(v)
positive(5732,'binom(z+3,6)+binom(z+1,5)+binom(z,5), fixed-lower binomials evaluated as falling-factorial polynomials','Entire C; finite polynomial; requiredn>=3.','polynomial','Fixed binomial polynomial')
Hs={5744:'x*(1+x-x^2)/((1-x)^4*(1+x))',5745:'-(x^8-x^7-x^6-2*x^5+2*x^4+x^3-3*x^2-2*x-1)/((x^3-1)^2*(x^2-1)^2*(x-1)^4)',5770:'(1-3*x+2*x^2+x^3)/((1-3*x+x^2)^2*(1-6*x+8*x^2))'}
if 5746 in S:
 f=S[5746]['F'].split('G.f.: ')[1].split(' - Corrected')[0].strip().rstrip('.');Hs[5746]=str(sp.cancel(sp.sympify(f.replace('^','**'))/x))
for n,H in Hs.items():
 if n in S:
  shift=0 if n==5744 else S[n]['start'];h=sp.cancel(sp.sympify(H.replace('^','**')));a,b=sp.fraction(h);assert sp.degree(a,x)<sp.degree(b,x) and b.subs(x,0)!=0
  positive(n,f'R_H(z-{shift}), H(x)={H}; R_H defined by exact partial fractions in shared-proofs.md#rational','Entire C; fixed reciprocal-root logs Arg(-pi,pi], repeated-pole polynomials retained.','rational','Proper rational coefficient transform')
  ck(n,[int(sp.series(h,x,0,5).removeO().expand().coeff(x,k)) for k in range(5)])
H69='(2-20*x+75*x^2-127*x^3+95*x^4-27*x^5+4*x^6)/((1-4*x)^2*(1-2*x)*(1-3*x+x^2)^2)'
positive(5769,'R_H(z-4)-2*exp((z-4)*log(4))*Gamma(z-5/2)/(Gamma(3/2)*Gamma(z-3)), H(x)='+H69,'Meromorphic C, holomorphic off{5/2-m:m>=0 integer}; domain includesi and every actualn>=6. log4 real; reciprocalGamma entire; R_H uses fixed Arg(-pi,pi].','rational-gamma','Algebraic GF / rational plus Gamma coefficients')
positive(5774,'Integral_0^pi (cos(theta)+cos(2*theta))*exp(z*Log(1+2*cos(theta))) dtheta/pi','Holomorphic Re z>-1; positive real log and upper negative log, integrable simple zero at2pi/3.','fourier','Signed compact Fourier moment')
for n in S:
 if n==5732:ck(n,[sum(comb(k+a,b) if k+a>=b else 0 for a,b in[(3,6),(1,5),(0,5)]) for k in range(3,8)])
 if n==5769:
  h=sp.sympify(H69.replace('^','**'));ck(n,[int((sp.series(h,x,0,7).removeO().expand()).coeff(x,k-4))-2*4**(k-4)*sp.rf(sp.Rational(3,2),k-4)/factorial(k-4) for k in range(6,11)])
 if n==5774:
  # Fourier coefficient at frequencies1 and2 of(1+x+x^-1)^n.
  ck(n,[sum(comb(k,j)*comb(k-j,(k-j-1)//2) for j in range(k+1) if k-j>=1 and (k-j-1)%2==0)+sum(comb(k,j)*comb(k-j,(k-j-2)//2) for j in range(k+1) if k-j>=2 and (k-j-2)%2==0) for k in range(5)])
verification_seconds=time.time()-verification_started
