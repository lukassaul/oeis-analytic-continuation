from functools import cmp_to_key
from pathlib import Path
import json,time
R=Path(__file__).parent;t=time.perf_counter();M=160
pairs=[(a,b) for a in range(1,M+1) for b in range(a)]
def cmp(p,q):
 da=p[0]-q[0];db=p[1]-q[1];u=2*da+db;v=db
 if not v:return (u>0)-(u<0)
 if not u:return (v>0)-(v<0)
 if (u>0)==(v>0):return (u>0)-(u<0)
 return ((u>0)-(u<0))*((u*u>5*v*v)-(u*u<5*v*v))
def box(order):
 seen=set();boxes=[]
 for a,b in order:
  row=[a,b];x,y=a,b
  while y<=M:
   x,y=y,x+y;row.append(y)
  eligible=[v for v in row[3:] if v<=M and v not in seen]
  if eligible:boxes.append(eligible[0])
  seen.update(v for v in row if v<=M)
 return sorted(boxes)
results={7072:box(sorted(pairs,key=cmp_to_key(cmp))),7073:box(pairs),7074:box(sorted(pairs,key=lambda p:(p[0],-p[1])))}
# These are finite operational diagnostics, not a primary all-index identification proof.
tests=[]
for n,got in results.items():
 a=f'A{n:06}';ls=(R/'sources'/f'{a}.seq').read_text().splitlines();v=[int(x) for l in ls if l[:2] in ['%S','%T','%U'] for x in l[11:].split(',') if x];count=20;assert got[:count]==v[:count],(a,got[:count],v[:count]);tests.append(dict(oeis=a,actual=v[:count],expected=got[:count],scope='Finite seed window a<=160 and row values<=160; exact quadratic comparison for eventual Binet order. Indexing only, no global definition/termination theorem.'))
(R/'array-diagnostics.json').write_text(json.dumps(dict(tests=tests,seconds=time.perf_counter()-t,seed_bound=M),indent=2)+'\n');print([(n,g[:20]) for n,g in results.items()])
