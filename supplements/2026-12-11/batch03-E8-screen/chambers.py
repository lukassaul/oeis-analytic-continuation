from pathlib import Path
import json,itertools,time
R=Path(__file__).parent;t=time.perf_counter();out=[]
def parts(total,d,cap):
 if d==0:
  if total==0:yield ()
  return
 for a in range(min(total,cap),-1,-1):
  for tail in parts(total-a,d-1,a):yield (a,)+tail
for d in range(4,11):
 a=f'A{8365+d:06}';raw=(R/'sources'/ (a+'.seq')).read_text();actual=[int(x) for l in raw.splitlines() if l[:2] in ['%S','%T','%U'] for x in l[11:].split(',') if x.strip()];pred=[]
 for n in range(len(actual)):
  pred.append(sum(max(p[0],sum(p)//2)==n for s in range(0,2*n+1,2) for p in parts(s,d,n)))
 out.append(dict(oeis=a,dimension=d,actual=actual,predicted=pred,match=actual==pred,formula='Sorted nonnegative integer coordinates, even sum, max(x1,sum(x)/2)=n',scope='Exact finite chamber diagnostic; not independent graph enumeration or index-continuation proof.'))
print([(e['oeis'],e['match'],e['actual'][:6],e['predicted'][:6]) for e in out]);(R/'chamber-diagnostics.json').write_text(json.dumps(dict(tests=out,seconds=time.perf_counter()-t),indent=2)+'\n')
