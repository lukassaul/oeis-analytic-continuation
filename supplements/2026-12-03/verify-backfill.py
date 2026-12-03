from pathlib import Path
from functools import lru_cache
from fractions import Fraction as Q
from math import comb,factorial
import json,time
R=Path(__file__).parent;t=time.perf_counter()
def terms(n):
 raw=(R/'sources'/f'A{n:06}.seq').read_text().splitlines()
 return [int(x) for l in raw if l[1] in 'STU' for x in l[11:].split(',') if x.strip()]
@lru_cache(None)
def A(m,p):
 if min(m,p)<0:return 0
 if (m,p) in [(0,0),(1,0),(0,1)]:return {(0,0):0,(1,0):-1,(0,1):1}[m,p]
 return A(m-1,p)+A(m,p-1)
@lru_cache(None)
def B(m,p):
 if min(m,p)<0:return 0
 return max(0,A(m,p)+B(m-1,p)+B(m,p-1))
def fib(n):
 a,b=0,1
 for _ in range(n):a,b=b,a+b
 return a
def S(n):
 q=Q(1)
 for k in range(n//2+1,n+1):q*=fib(k)
 for k in range(1,(n+1)//2+1):q/=fib(k)
 return q
def C(n):return Q(comb(2*n,n),n+1)
def T(n):
 v=(Q(1,4)-Q(3,4*n))*C(n-2)
 if n%2==0:
  v+=Q(3,8)*C(n//2-1)+(1-Q(3,n))*C(n//2-2)
  if n%4==0:v+=C(n//4-1)/4
 else:v+=C((n-3)//2)/2
 return v
def degree_tree(v):
 if v==1:return 1
 return sum(Q(factorial(v-2)*factorial(v),2**d3*factorial(d3)*factorial(v-2*d3-2)*factorial(d3+2)) for d3 in range((v-2)//2+1))
tests=[]
for n,func,start,label in [(3125,lambda k:B(k-1,k+1),1,'shifted recurrence; printed formula fails first actual index'),(3126,lambda k:B(k-1,k),1,'shifted recurrence; printed formula fails first actual index'),(3127,lambda k:B(k-1,k-1),1,'shifted recurrence; printed formula fails first actual index'),(3268,lambda k:S(k+2),0,'shifted product S(k+2), not unshifted printed formula'),(3449,T,4,'corrected source Maple T30'),(3692,lambda k:degree_tree(k+1),0,'vertex-count shift k+1')]:
 data=terms(n);out=[func(k) for k in range(start,start+min(8,len(data)))]
 tests.append(dict(oeis=f'A{n:06}',scope=label,indices=list(range(start,start+len(out))),expected=data[:len(out)],actual=[str(v) for v in out],exact_match=all(a==b for a,b in zip(out,data))))
assert all(x['exact_match'] for x in tests),tests
(R/'backfill-diagnostics.json').write_text(json.dumps(dict(tests=tests,total_exact_comparisons=sum(len(x['indices']) for x in tests),seconds=time.perf_counter()-t,qualification='Source-formula indexing diagnostics only, not independent enumeration or all-index proof.'),indent=2)+'\n')
counts=json.load(open(R/'diagnostic-counts.json'));counts.update({str(int(x['oeis'][1:])):len(x['indices']) for x in tests});(R/'diagnostic-counts.json').write_text(json.dumps(counts,indent=2)+'\n')
print([(x['oeis'],x['exact_match']) for x in tests])
