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
