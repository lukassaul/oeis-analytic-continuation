from pathlib import Path
import json,math,time
from fractions import Fraction as Q
P=Path(__file__).parent; T=time.monotonic(); tests=[]
def terms(n):
 return [int(x) for l in (P/'sources'/f'A{n:06}.seq').read_text().splitlines() if l.startswith(('%S','%T','%U')) for x in l[11:].split(',') if x.strip()]
def check(n,v):
 a=terms(n);v=list(v)[:len(a)];a=a[:len(v)];assert a==v,(n,a,v);tests.append(dict(oeis=f'A{n:06}',actual=a,computed=v,match=True,scope='Exact indexing diagnostic only, not proof or independent enumeration.'))
for j,a in enumerate([[0,3,5,6,7,14,25,45,84,162],[0,2,3,4,8,14,25,47],[0,4,5,6,8,16,27,49,92],[0,8,10,11,12,16,32,54,97,183]]):
 while len(a)<len(terms(6754+j)):
  n=len(a)-1;m=0
  while (2*m+1)**2<=8*(n-j):m+=1
  a.append(2*a[n]-a[n-m])
 check(6754+j,a)
N=36;b=[Q(0),Q(3)]
for n in range(2,N+1):b.append(sum(sum(d*b[d] for d in range(1,j+1) if j%d==0)*b[n-j] for j in range(1,n))/(n-1))
check(6965,[int((b[n]-(sum(b[k]*b[n-k] for k in range(n+1))-(b[n//2] if n%2==0 else 0))/2)/3) for n in range(1,25)])
ps=[0]*(N+3);ps[0]=1
for k in range(1,math.isqrt(N+2)+1):
 for n in range(k*k,N+3):ps[n]+=ps[n-k*k]
a=[1]+[0]*N
for j in range(1,N+1):
 for _ in range(ps[j+1]):
  for n in range(j,N+1):a[n]+=a[n-j]
check(7864,a[1:30])
def div(a,b):
 c=[]
 for n in range(N+1):c.append((a[n]-sum(b[k]*c[n-k] for k in range(1,n+1)))/b[0])
 return c
def eulerpow(r):
 a=[Q(1)]+[Q(0)]*N
 for k in range(1,N+1):
  for _ in range(r):
   for n in range(N,k-1,-1):a[n]-=a[n-k]
 return a
def chi(x):return 0 if x%11==0 else 1 if pow(x%11,5,11)==1 else -1
p5=eulerpow(5);p7=eulerpow(7)
g2=div([-Q(1+chi(n-3))*p5[n]+(121 if n==25 else 0) for n in range(N+1)],p5);g2=[x/10 for x in g2]
g3=div([-Q(1+chi(2-n))*p7[n]+(1331 if n==35 else 0) for n in range(N+1)],p7);g3=[g3[n]/14-g2[n] for n in range(N+1)]
check(3296,[int(x) for x in g2[1:30]]);check(3297,[int(x) for x in g3[2:29]])
(P/'diagnostics.json').write_text(json.dumps(dict(tests=tests,wall_seconds=time.monotonic()-T),indent=2)+'\n')
print({'comparisons':sum(len(x['actual']) for x in tests),'wall_seconds':time.monotonic()-T})
