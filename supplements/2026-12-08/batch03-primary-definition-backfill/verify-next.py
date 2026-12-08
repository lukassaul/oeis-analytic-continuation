from pathlib import Path
import json,time,math
from sympy import divisors,totient,n_order
R=Path(__file__).parent;t=time.perf_counter();tests=[];mismatches=[]
def terms(n):
 s=(R/'sources'/f'A{n:06}.seq').read_text();return [int(x) for l in s.splitlines() if l[:2] in ['%S','%T','%U'] for x in l[11:].split(',') if x.strip()]
def check(n,v,skip=0,kind='primary finite table'):
 a=terms(n)[skip:skip+len(v)];assert a==v,(n,a,v);tests.append(dict(oeis=f'A{n:06}',actual=a,expected=v,skip=skip,kind=kind))
def ff(N):
 m=0;r=N
 while r%2==0:m+=1;r//=2
 v=r*sum(2**(m-1-2*j) for j in range((m-1)//2+1))
 if m%2==0:
  for d in divisors(r):
   if d>1:
    o=int(n_order(2,d));v+=int(totient(d))*(o//2)//o
 return int(v)
for n,p in [(7230,2),(7231,3),(7232,5),(7233,7)]:check(n,[ff(p**k-1) for k in range(1,11)],kind='exact Proposition3.1 arithmetic indexing')
check(7234,[0,1,4,16,72,522,3642,30753]);check(7411,[1,4,19,179,16142]);check(3505,[1,1,1,0,3,15,203,3785])
check(6660,[1,1,2,3,7,14,36,81,221,538,1530,3926,11510,30694,92114,252939]);check(6661,[3,3,7,11,28,57,155,353,1003,2458,7214,18575,55880,149183]);check(6662,[14,14,36,57,155,316,902,2053,6059,14810,44842,115009])
for n,v in {6795:[1,2,9,43,212,1115,6156,34693,199076],6796:[2,3,8,22,77,285,1259,5863,29322,151308],6797:[1,1,0,1,2,3,9,28,97,378,1601,7116],6798:[1,1,4,13,58,279,1406,7525]}.items():check(n,v)
# Published c2,c3 table indexed by physical vertices2*(accession_index+3).
check(7084,[0,0,0,0,1,1,1,4,5,14,28,86,211,648,1878]);check(7084,[18326,58746],16)
check(7085,[0,0,0,0,0,0,0,1,0,0,1,3,1,5,4,11,20,46])
mismatches.append(dict(oeis='A007084',actual_index=17,physical_vertices=40,export=terms(7084)[15],primary_table=5941,scope='OEIS corrected5931 retained, no source overwrite'))
assert mismatches[0]['export']==5931
(R/'diagnostics-next.json').write_text(json.dumps(dict(tests=tests,mismatches=mismatches,total=sum(len(x['actual']) for x in tests),wall_seconds=time.perf_counter()-t,independent_enumeration=False,samples_are_not_proof=True),indent=2)+'\n');print({'comparisons':sum(len(x['actual']) for x in tests),'mismatches':len(mismatches),'seconds':time.perf_counter()-t})
