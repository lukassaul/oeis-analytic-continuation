from pathlib import Path
from fractions import Fraction as Q
from functools import lru_cache
from math import comb,factorial
import json,time
import sympy as s
R=Path(__file__).parent;t=time.perf_counter();out=[]
def terms(n):return [int(v) for l in (R/'sources'/f'A{n:06}.seq').read_text().splitlines() if l[1] in 'STU' for v in l[11:].split(',') if v.strip()]
def check(n,start,values,scope,expect=True):
 data=terms(n)[:len(values)];ok=all(a==b for a,b in zip(values,data));assert ok==expect,(n,data,values)
 out.append(dict(oeis=f'A{n:06}',indices=list(range(start,start+len(values))),actual=list(map(str,values)),expected=data,match=ok,scope=scope))
@lru_cache(None)
def b(u,o):return 1 if u+o==0 else sum(b(o-1+j,u-j) for j in range(1,u+1))
check(6326,3,[Q(n-2,2)*b(n-1,1) for n in range(3,11)],'Pinned recurrence; not proof of total-preorder interpretation')
@lru_cache(None)
def T(k,m):
 if m<=k:return 1
 q=m//k
 return sum(comb(m-1,k*i-1)*i*T(k,k*i-1)*T(k,m-k*i) for i in range(1,q+1))+(0 if q*k==m else (q+1)*T(k,m-1))
check(6700,0,[T(3,3*n+1) for n in range(8)],'Candidate shifted auxiliary recurrence')
check(6750,2,[Q(22*n*(2*n-2)*(4*n+1),(2*n+1)*(2*n+3)*(2*n+5)*(2*n+7))*Q(comb(4*n,2*n),2**(4*n)).numerator for n in range(2,10)],'Pinned numerator-reduction formula')
x=s.Symbol('x');P=sum(v*x**k for k,v in enumerate(terms(6461)[:12]));g=x-x**3-x**4+x**5
check(6462,0,[s.expand(P.subs(x,g)).coeff(x,k) for k in range(12)],'GF composition indexing')
for n,vs in [(6461,[1,0,-1,-2,-4,-8,-17,-38,-88,-210,-511,-1264]),(6735,[1,-1,-4,-12,-45,-188,-835,-3849,-18242,-88265,-434295,-2165198])]:check(n,0,vs,'Jensen-Guttmann primary Tables III/VII, not independent enumeration')
check(7007,1,[comb(n,(n-1)//2) for n in range(1,9)],'Source binomial tail misses first term',False)
check(7008,1,[(2**n)//4-comb(n-1,(n-1)//2)//2 for n in range(1,9)],'Pinned PARI integer-quotient formula')
word='121';prev=2
while len(word)<12:
 word+=str(3-prev)
 for k in range(len(word)-1,0,-1):
  j=word.rfind(word[-k:],0,len(word)-1)
  if j>=0:prev=int(word[j+k]);break
check(7061,1,list(map(int,word[:12])),'Source E-M rule, not a finite-memory proof')
result=dict(tests=out,exact_comparisons=sum(len(z['actual']) for z in out),seconds=time.perf_counter()-t,scope='Small exact indexing/normalization diagnostics, not all-index analytic proofs or independent enumeration.')
(R/'diagnostics.json').write_text(json.dumps(result,indent=2)+'\n');print(result['exact_comparisons'])
