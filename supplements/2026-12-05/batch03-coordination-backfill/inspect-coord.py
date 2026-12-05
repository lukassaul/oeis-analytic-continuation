from pathlib import Path
import re,json,time,sys
R=Path(__file__).parent;t=time.perf_counter();results=[]
def trim(p):
 while len(p)>1 and p[-1]==0:p.pop()
 return p
def mul(p,q):
 a=[0]*(len(p)+len(q)-1)
 for i,v in enumerate(p):
  for j,w in enumerate(q):a[i+j]+=v*w
 return trim(a)
def divide(p,q):
 r=trim(p[:]);a=[0]*max(1,len(p)-len(q)+1)
 while len(r)>=len(q) and r!=[0]:
  k=len(r)-len(q);v=r[-1]//q[-1];assert v*q[-1]==r[-1];a[k]=v
  for j,w in enumerate(q):r[k+j]-=v*w
  trim(r)
 return trim(a),trim(r)
for a in json.load(open(R/(sys.argv[1] if len(sys.argv)>1 else 'coord-selected.json'))):
 p=R/'java'/f'{a}.java'
 if not p.exists():continue
 java=p.read_text();arr=re.findall(r'new (?:long|int)\[\]\s*\{([^}]+)\}',java)
 if len(arr)!=2:print('PENDING unsupported implementation',a);continue
 N,PL=[[int(v.strip()) for v in z.split(',')] for z in arr];Q=[1]
 for k in PL:Q=mul(Q,[1]+[0]*(k-1)+[-1])
 quotient,rem=divide(N,Q);raw=(R/'sources'/f'{a}.seq').read_text();fs={}
 for l in raw.splitlines():
  if len(l)>11:fs.setdefault(l[1],[]).append(l[11:])
 name=' '.join(fs['N']);off=fs['O'][0];first=[int(v) for k in 'STU' for l in fs.get(k,[]) for v in l.split(',') if v.strip()];c=[]
 for k in range(min(max(12,len(quotient)),len(first))):c.append((N[k] if k<len(N) else 0)-sum(Q[j]*c[k-j] for j in range(1,min(k,len(Q)-1)+1)))
 assert off.split(',')[0]=='0';ok=c==first[:len(c)]
 for pat in [r'Zeolite Code ([\w-]+)',r'\bT\d+\b']:
  z=re.search(pat,name)
  if z:assert z[0] in java,(a,z[0])
 r=dict(oeis=a,identity=name,actual_offset=off,first_terms=first[:len(c)],numerator=N,period_lengths=PL,denominator=Q,polynomial_quotient=quotient,proper_remainder=rem,exact_diagnostic_coefficients=c,match=ok,GF_degree=[len(N)-1,len(Q)-1],candidate_scope='Published implementation GF; graph-to-GF all-index proof not audited. Proper rational part has an entire finite exponential-polynomial candidate; a nonzero quotient contributes required finite-index terms and cannot be discarded.',source_java=f'java/{a}.java',full_identity_in_java=name.casefold() in java.casefold());results.append(r)
 print(a,name,'offset',off,'first',first[:6],'degrees',r['GF_degree'],'PL',PL,'quotient',quotient,'match',ok)
# Mismatches are retained explicitly, never treated as a positive.
(R/'coord-evidence.json').write_text(json.dumps(dict(entries=results,seconds=time.perf_counter()-t,exact_diagnostics=sum(len(z['exact_diagnostic_coefficients']) for z in results)),indent=2)+'\n')
