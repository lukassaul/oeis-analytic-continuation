from pathlib import Path
import json,hashlib,time,sys
from fractions import Fraction as Q
from math import comb,factorial
R=Path(__file__).parent;lo,hi=map(int,sys.argv[1:3]);D=R/f'batch{1 if lo==5357 else 2:02}-A{lo:06}-A{hi:06}';D.mkdir(exist_ok=True);PIN='22f61a38082e35fa4d80f1b8c92d0874238bd522';notes=json.loads((R/'notes.json').read_text());inp=json.loads((R/'inputs.json').read_text())
def save(p,o):p.write_text(json.dumps(o,indent=2,ensure_ascii=False)+'\n')
def sha(b):return hashlib.sha256(b).hexdigest()
def parse(n):
 a=f'A{n:06}';ls=(R/'sources'/f'{a}.seq').read_text().splitlines();f=lambda k:'\n'.join(l[11:] for l in ls if l.startswith('%'+k+' '));return dict(a=a,name=f('N'),offset=f('O'),start=int(f('O').split(',')[0]),F=f('F'),refs=f('D')+'\n'+f('H'),comments=f('C'),terms=[int(v) for l in ls if l[:2] in ['%S','%T','%U'] for v in l[11:].split(',') if v])
verification_started=time.time();S={n:parse(n) for n in range(lo,hi+1)};P={};checks={};candidates={5386,5389,5390,5403,5404,5405,5406,5407,5409,5431,5436}
def positive(n,formula,domain,proof,kind):
 if n in S:P[n]=dict(formula=formula,domain=domain,proof_template=proof,mathematical_class=kind)
positive(5359,'Gamma(z+1)*(1+cos(pi*z))/2','Meromorphic C; holomorphic Re z>-1. Standard Gamma and cosine.','parity','Gamma / finite parity projector')
for n in range(5362,5367):
 d=n-5358;positive(n,f'{d}F{d-1}(-z,-z-1,...,-z-{d-1};2,3,...,{d};{(-1)**d})',f'Holomorphic Re z>{Q(1,d)-d}; defining absolutely convergent series, excess {d*d-1}+{d}*z. Fixed lower positive integers; no argument branch.', 'hoggatt',f'Hoggatt hypergeometric d={d}')
positive(5367,'exp((z+1)*log(4))+exp((z+1)*log(2))-2','Entire C; real logs of2,4.','exponential','Exponential polynomial')
positive(5369,'-sin(pi*z)*tan((pi/2)*sqrt(1+4*z))/sqrt(1+4*z), with all removable values filled analytically','Entire C after removable singularities. tan(sqrt(w))/sqrt(w) even in sqrt, so branch-independent meromorphic function of w; pronic poles canceled.', 'pronic','Structured pronic indicator formula')
positive(5370,'B(B(z+1)+1), B(w)=(exp(w*log(phi))-exp(w*(-log(phi)+i*pi)))/sqrt(5), phi=(1+sqrt(5))/2','Entire C; positive phi log real and negative Binet base fixed upper log -log(phi)+i*pi.','composition','Nested Fibonacci composition')
positive(5371,'L(L(z)), L(w)=exp(w*log(phi))+exp(w*(-log(phi)+i*pi)), phi=(1+sqrt(5))/2','Entire C; fixed Binet base logs as in composition proof.','composition','Nested Lucas composition')
positive(5372,'L(L(z+1)+1), L(w)=exp(w*log(phi))+exp(w*(-log(phi)+i*pi)), phi=(1+sqrt(5))/2','Entire C; fixed Binet base logs as in composition proof.','composition','Nested Lucas composition')
positive(5408,'2*z+1','Entire C, polynomial.','polynomial','Linear polynomial')
positive(5418,'exp((z-2)*log(2))+(1+cos(pi*z))/2*exp((z/2-1)*log(2))+(1-cos(pi*z))/2*exp((z-3)/2*log(2))','Entire C; log2 real, cosine parity prescription. Actual required integers n>=1.','reversal','Finite parity / word-reversal Burnside')
positive(5425,'1/sqrt(2*pi) Integral_{-infinity..infinity} exp(-t^2/2)*(t+2)^z dt','Holomorphic Re z>-1; positive base real log, negative base log|t+2|+i*pi; integrable improper point t=-2.','normal','Signed-base shifted Gaussian moments')
for n,pow in [(5429,3),(5430,1)]:positive(n,f'z^{pow}*Gamma(2*z+1)/Gamma(z+1)^2','Meromorphic C; holomorphic Re z>-1/2; single-valued Gamma, integer polynomial power.','gamma','Polynomial times central-binomial Gamma')
for n,shift in [(5442,1),(5443,0)]:positive(n,f'Gamma(z+1)*B(z+{shift}), B(w)=(exp(w*log(phi))-exp(w*(-log(phi)+i*pi)))/sqrt(5), phi=(1+sqrt(5))/2','Meromorphic C; holomorphic Re z>-1; fixed upper negative Binet log and real log(phi), standard Gamma.','gamma-binet','Factorial / Fibonacci product')
positive(5448,'3*z*(z-1)/2+1','Entire C; polynomial; actual required integers n>=1.','polynomial','Centered triangular polynomial')
positive(5449,'z*(3*z+1)/2','Entire C; polynomial, includes a0=0.','polynomial','Second pentagonal polynomial')
def ck(n,vals):
 assert list(vals)==S[n]['terms'][:len(vals)],(n,vals,S[n]['terms'][:len(vals)]);checks[n]=len(vals)
def fib(n):
 a,b=0,1
 for k in range(n):a,b=b,a+b
 return a
def luc(n):return fib(n+1)+(fib(n-1) if n else 1)
for n in S:
 if n==5359:ck(n,[factorial(k) if k%2==0 else 0 for k in range(5)])
 if 5362<=n<=5366:
  d=n-5358;vals=[]
  for m in range(5):
   total=t=Q(1)
   for k in range(1,m+1):t*=Q(comb(m+d-k,d),comb(d+k-1,d));total+=t
   vals.append(int(total))
  ck(n,vals)
 if n==5367:ck(n,[4**(k+1)+2**(k+1)-2 for k in range(5)])
 if n==5369:ck(n,[int(any(k==m*(m+1) for m in range(8))) for k in range(8)])
 if n==5370:ck(n,[fib(fib(k+1)+1) for k in range(5)])
 if n==5371:ck(n,[luc(luc(k)) for k in range(5)])
 if n==5372:ck(n,[luc(luc(k+1)+1) for k in range(5)])
 if n==5408:ck(n,[2*k+1 for k in range(5)])
 if n==5418:ck(n,[int(Q(2)**(k-2)+Q(2)**(k//2-1)) for k in range(1,6)])
 if n==5425:ck(n,[sum(comb(k,2*j)*2**(k-2*j)*factorial(2*j)//(2**j*factorial(j)) for j in range(k//2+1)) for k in range(5)])
 if n in (5429,5430):ck(n,[k**(3 if n==5429 else 1)*comb(2*k,k) for k in range(5)])
 if n in (5442,5443):ck(n,[factorial(k)*fib(k+(1 if n==5442 else 0)) for k in range(5)])
 if n==5448:ck(n,[3*k*(k-1)//2+1 for k in range(1,6)])
 if n==5449:ck(n,[k*(3*k+1)//2 for k in range(5)])
verification_seconds=time.time()-verification_started
