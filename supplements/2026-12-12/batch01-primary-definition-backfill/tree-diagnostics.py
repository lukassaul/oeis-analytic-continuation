from pathlib import Path
import json,time
R=Path(__file__).parent;t=time.perf_counter();b=[0]*8;b[1]=1
for n in range(2,8):b[n]=sum(b[k]*b[n-k] for k in range(1,n))+(b[n//2] if n%2==0 else 0)
tests=[]
for num,pred in [(7866,b[1:]),(7867,[1]+[v//2 for v in b[2:]])]:
 raw=(R/'sources'/f'A{num:06}.seq').read_text();a=[int(x) for l in raw.splitlines() if l[:2] in ['%S','%T','%U'] for x in l[11:].split(',') if x.strip()];tests.append(dict(oeis=f'A{num:06}',actual=a,expected=pred,scope='Finite OGF/tree-quotient coefficient diagnostics, not all-index identification proof or independent enumeration.'))
(R/'tree-diagnostics.json').write_text(json.dumps(dict(tests=tests,seconds=time.perf_counter()-t),indent=2)+'\n')
