from pathlib import Path
import json,hashlib,re,sys,time,shutil
import sympy as s
R=Path(__file__).parent;lo,hi=map(int,sys.argv[1:3]);D=R/f'batch{1 if lo==5982 else 2:02}-A{lo:06}-A{hi:06}';D.mkdir(exist_ok=True)
sha=lambda b:hashlib.sha256(b).hexdigest()
def save(p,v):p.write_text(json.dumps(v,indent=2,ensure_ascii=False)+'\n')
inp=json.loads((R/'inputs.json').read_text());notes=json.loads((R/'notes.json').read_text());PIN='22f61a38082e35fa4d80f1b8c92d0874238bd522'
S={}
for n in range(lo,hi+1):
 a=f'A{n:06}';t=(R/'sources'/f'{a}.seq').read_text();fields={k:[] for k in ['N','O','S','T','U','F','C','H','D']}
 for line in t.splitlines():
  if len(line)>2 and line[1] in fields:fields[line[1]].append(line[len(a)+4:])
 offset=fields['O'][0];terms=[int(x) for x in ','.join(fields['S']+fields['T']+fields['U']).split(',') if x.strip()]
 S[n]=dict(a=a,name=' '.join(fields['N']),offset=offset,start=int(offset.split(',')[0]),terms=terms,F='\n'.join(fields['F']))
P={};checks={};candidates=set();failed={5992,6031}&set(S)
n,x=s.symbols('n x',integer=True);z=s.symbols('z');t0=time.time()
def add(k,f,cl='polynomial/parity exponential',dom='Entire; exp(i*pi*z) fixes Log(-1)=i*pi, log of positive bases real.',proof='rational-parity'):
 if k in S:P[k]=dict(formula=str(f),domain=dom,proof_template=proof,mathematical_class=cl)
expr={5985:(2*n*2**n-(1-(-1)**n)*(2**n-2))/4,
5993:(n+2)*(3*(-1)**n+2*n*n+8*n+9)/24,
5994:(n+1)*(n+3)*((n+2)*(n+4)+3)/48+(2*n+5)*(1+(-1)**n)/32,
5995:(n+1)*(n+2)*(n+3)*(n+4)*(n+5)/240+(n+2)*(n+4)*(1+(-1)**n)/32,
5996:n*(n+1)*(n+2)/4+(n+1)*(1-(-1)**n)/8,
5997:(n+1)*(2*n*n-(-1)**n+1)/8,
5998:n*(n*n-n+2)/4+(n+1)*(1-(-1)**n)/8,
5999:(2*n**3-6*n*n+17*n-7-(n+1)*(-1)**n)/8,
6000:(n+1)*(n*n+n+2)/2,6001:1+5*n/s.Integer(2)+n**3/s.Integer(2),6002:n*(n+1)**2/2,6003:n*(n*n+1)/2,6004:(n**3-2*n*n+5*n-2)/2,6007:n*(n+1)*(n*n+n+4)/12,6008:(n**4+11*n*n)/12,
6009:(1+(-1)**n)*n*(n+2)**3/16+(1-(-1)**n)*(n+1)**3*(n+3)/16,
6010:(n**4+2*n**3+2*n*n)/8+(1-(-1)**n)*(2*n+1)/16,
6011:n*n*(n*n-1)/4}
# Exact small integer diagnostics, separate from all-index proof.
for k,e in expr.items():
 if k not in S:continue
 for j,v in enumerate(S[k]['terms'][:5]):assert s.simplify(e.subs(n,S[k]['start']+j)-v)==0,(k,j)
 checks[k]=min(5,len(S[k]['terms']))
 f=str(e).replace('(-1)**n','exp(I*pi*z)').replace('2**n','exp(z*log(2))').replace('n','z')
 add(k,f,proof='cube-trail' if k==5985 else 'defining-polynomial' if k in [6000,6001,6002,6003,6004,6007,6008,6011] else 'rational-parity')
# Exact rational GF coefficient verification for parity cases, including actual shifts.
gfs={5993:((1+x*x)/((1-x)**2*(1-x*x)**2),0),5994:((1+x*x)/((1-x)**3*(1-x*x)**2),0),5995:((1+3*x*x)/((1-x)**3*(1-x*x)**3),0),5996:(2*(1-x**3)/((1-x)**5*(1+x)**2),1),5997:((x**3+3*x*x+x+1)*x/((1-x)**2*(1-x*x)**2),0),5998:(x*(x**4+2*x**3+2*x*x+1)/((1-x)**2*(1-x*x)**2),0),5999:((x**5+2*x**4+x**3+x*x+1)/((1-x)**2*(1-x*x)**2),1),6009:(4*x*(1-x**3)/((1-x)**4*(1-x*x)**2),0),6010:(x*(x**4+2*x**3+6*x*x+2*x+1)/((1-x)**5*(1+x)**2),0)}
def polygf(poly,y):
 out=0
 for (j,),c in s.Poly(s.expand(poly),n).terms():
  h=1/(1-y)
  for _ in range(j):h=y*s.diff(h,y)
  out+=c*h
 return out
for k,(gf,shift) in gfs.items():
 if k not in S:continue
 e=s.expand(expr[k]);a=s.expand(e.subs((-1)**n,0));b=s.expand(e-a).subs((-1)**n,1)
 # split parity factor explicitly, replace remaining occurrences through coefficient extraction
 q=s.symbols('q');ee=s.expand(e.xreplace({(-1)**n:q}));a=ee.coeff(q,0);b=ee.coeff(q,1)
 y=s.symbols('y');full=polygf(a,y)+polygf(b,y).subs(y,-y)
 for j in range(S[k]['start']):full-=expr[k].subs(n,j)*y**j
 assert s.cancel(full/y**shift-gf.subs(x,y))==0,k
add(5990,'(z-1)*Gamma(z+2)/6','Gamma factorial','Holomorphic Re(z)>-2; meromorphic globally, no branches.','gamma')
add(6012,'(exp(z*log(2+sqrt(2)))+exp(z*log(2-sqrt(2))))/2','Binet','Entire; both bases positive, real logs.','binet')
add(6013,'Gamma(3*z+2)/(Gamma(z+2)*Gamma(2*z+2))','Gamma binomial','Holomorphic Re(z)>-2/3; meromorphic globally, no branches.','gamma')
for k,mu,var in [(6024,'-log(2)/2','log(2)'),(6025,'-log(2)','2*log(2)')]:
 add(k,f'Integral(t=-infinity..infinity, exp(-(t-({mu}))^2/(2*({var})))/sqrt(2*pi*({var}))*Gamma(exp(t)+1)/Gamma(exp(t)-z+1) dt)','Gaussian falling-factorial moment','Entire in z; exp(t)>0 for real t, ordinary Gamma with entire reciprocal Gamma; no moving branch.','gaussian-factorial')
verification_seconds=time.time()-t0
