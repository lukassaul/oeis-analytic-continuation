from pathlib import Path
import json,hashlib,subprocess,shutil
from functools import cache
R=Path(__file__).parent
p=R/'build.py';s=p.read_text().replace("assert a in P['pending_definition_gaps_inherited_and_new']","assert a in P['pending_definition_gaps_inherited_and_new']+P['historical_gap_backfill_pending']")
s=s.replace("New first-pass screens of previously pending supplemental definition gaps; no repeat screen of prior reviewed entries.","New first-pass screens of previously pending supplemental/historical definition gaps; no repeat screen of prior reviewed entries.")
s=s.replace("resume.pop('run_summary',None);save(D/'resume.json',resume)","resume['historical_gap_backfill_pending']=[a for a in P['historical_gap_backfill_pending'] if a not in ids];resume['historical_gap_backfill_screened']=P['historical_gap_backfill_screened']+[a for a in ids if a in P['historical_gap_backfill_pending']];resume['historical_pending_gap_count_remaining']=len(resume['historical_gap_backfill_pending']);resume.pop('run_summary',None);save(D/'resume.json',resume)")
s=s.replace("+' supplemental definition gaps and85 historical gaps remain separate; earliest A002560.","+' supplemental definition gaps and '+str(len(resume['historical_gap_backfill_pending']))+' historical gaps remain separate; earliest A002560.")
p.write_text(s)
inp=json.load(open(R/'inputs.json'));inp['pointer']=json.load(open(R/'batch04-definition-backfill/resume.json'));(R/'inputs.json').write_text(json.dumps(inp,indent=2)+'\n')
dec={}
def add(n,cls,note,test,cand=None):dec[str(n)]=dict(mathematical_class=cls,note=note,next_test=test,candidate=cand)
add(2842,'four-letter abelian-square-free words','Pinned program resolves strongly asymmetric: words over {0,1,2,3} contain no adjacent equal-length blocks with the same letter multiplicities (abelian square). It fixes the last letter0 and multiplies by4 by alphabet symmetry, prepending letters and checking only newly introduced squares. Actual offset1, a1=4,a2=12; no empty term required. Constraint ranges over every block length, so fixed bounded-memory matrix spectra do not follow from the program. No full-index continuation found in bounded transform/recurrence triage.','Extract multiscale return/word generating equations; test whether any convergent moment kernel can recover all word lengths. Check Fiala definition contents before a specialist claim.')
add(2608,'Gaussian harmonic theta coefficient / recursive Glaisher function','Program resolves chi8(m)=1/4 sum_(j²+k²=m)(j+i*k)^8, chi8(0)=0. For output a(s), let n=2s+1: first sum over even k>=0 with k²<=4n+1 of (-1)^(k/2)*chi8(4n+1-k²)*(1 if k=0 else 2); add recursively -32*3*a(floor((n-2)/2)), +32*5*a(floor((n-6)/2)), -32*7*a(floor((n-12)/2)), ... whenever argument>=0; divide total by-32. Triangular j sequence2,6,12,... and alternating signs are preserved in code. Actual offset0, a0=33; eight representations of5 give chi8(5)=-1054 and first total-1056. Harmonic theta/GF-variable modularity is not coefficient-index continuation. No index kernel established in this bounded screen.','Read Glaisher1907 section38(i) with harmonic-theta normalization, then test a Mellin/Dirichlet route while keeping coefficient index distinct from modular variable.')
add(6270,'cubic cotangent orbit differences with exceptional origin','Pinned parent u0=1,u_(n+1)=u_n³+3u_n; output starts u0=1 then u_n-u_(n-1), n>=1. Actual offset0 first1,3,72. The conjugacy u(w)=2sinh(3^w*asinh(1/2)) solves the recurrence but its difference tail at0 is1-u(-1), not1; u(-1)>0. No arbitrary finite patch permitted. Primary continued-cotangent identification not audited.','Check Shallit continued-cotangent normalization and derive a structural correction or admissible kernel that retains the exceptional n0.', 'Entire tail u(z)-u(z-1), u(w)=2sinh(exp(w*log3)*asinh(1/2)); full-origin correction unresolved, no Fi.')
add(6272,'cubic cotangent orbit differences','Pinned parent u0=2,u_(n+1)=u_n³+3u_n; subclass consumes u0 before first output, so a(n)=u_(n+1)-u_n at actual offset0. First12,2772 match. Triple-angle sinh gives u(w)=2sinh(3^w*asinh1), an entire conditional continuation. Identification of this orbit difference with the specified continued-cotangent denominator sequence still requires primary all-index proof, so no promotion based on code alone.','Read Shallit1976 to establish denominator recurrence and actual offset, then apply triple-angle conjugacy with all initial terms.', '2sinh(exp((z+1)*log3)*asinh1)-2sinh(exp(z*log3)*asinh1), entire with real logs; conditional on denominator identity.')
add(6502,'Fibonacci-Eulerian triangle diagonal / conjectural rational GF','Parent implementation supplies T(n,k)=0 for negative arguments,T(0,0)=1, otherwise (n-k+1)T(n-1,k-1)+kT(n-1,k)+T(n-2,k)-2T(n-2,k-1)+T(n-2,k-2). Subclass gives a(n)=T(n+2,n) at actual offset0, first1. Proposed rational GF in official export remains explicitly conjectural. Exact recurrence-prefix diagnostics do not prove that GF or the original polynomial identity.','Derive a bivariate generating PDE from the displayed triangular recurrence and extract defect2 to prove or refute the proposed GF; retain offset0.', 'Repeated-pole continuation of source conjectured rational GF, with denominator (x²+3x-1)(x²+2x-1)²(x²+x-1)³ and exact numerator retained in official source; all-index derivation deferred.')
for n,kind,part,shift in [(6537,'Pierce','numerator',0),(6539,'Engel','numerator',1),(6540,'Engel','denominator',1)]:
 add(n,'Euclidean-expansion worst-case extremum',f'Pinned implementation resolves the extremum by ascending denominator a>=1 and k=1..a. For each fixed a, initialize P(0)=0 and sequentially set P(k)=1+P(v(a,k)), v=a mod k for Pierce, v=(-a) mod k for Engel. Track running record length L and its first-achieving k; for each L retain the first denominator a and the first k that reached L. A{n:06} takes the {part} of this retained pair for length n+{shift}. Actual offset'+('1' if n==6537 else '0')+'; first1. These are length-indexed minimizers, not continuation of a fixed rational fraction. Mod/remainders and variable minima obstruct direct Gamma/Binet handlers; no index kernel found in bounded screen. Termination/existence for every length and equivalence to literature convention not newly proved.', 'Verify extremal/tie convention against Erdos-Shallit/Keselj, derive structural record-length bounds or generating recurrence, then test an analytic index mechanism without replacing integer minima by ad hoc interpolation.')
(R/'decisions-last.json').write_text(json.dumps(dec,indent=2)+'\n');diag=json.load(open(R/'diagnostics.json'))
def terms(n):return [int(x) for l in (R/'sources'/f'A{n:06}.seq').read_text().splitlines() if l[:2] in ['%S','%T','%U'] for x in l[11:].split(',') if x.strip()]
def test(n,indices,vals):
 exp=terms(n)[:len(vals)];assert vals==exp,(n,vals,exp);diag['tests'].append(dict(oeis=f'A{n:06}',indices=indices,actual=list(map(str,vals)),expected=exp,match=True,scope='Exact integer definition/program indexing diagnostic only, not all-index publication proof or independent enumeration'))
test(2842,[1,2],[4,4*3])
for n,u,skip in [(6270,1,False),(6272,2,True)]:
 vals=[]
 if not skip:vals=[u]
 for i in range(4-len(vals)):
  v=u**3+3*u;vals.append(v-u);u=v
 test(n,list(range(4)),vals)
@cache
def T(n,k):
 if n<0 or k<0:return 0
 if n==k==0:return 1
 return (n-k+1)*T(n-1,k-1)+k*T(n-1,k)+T(n-2,k)-2*T(n-2,k-1)+T(n-2,k-2)
test(6502,list(range(12)),[T(n+2,n) for n in range(12)])
def mul(z,w):return (z[0]*w[0]-z[1]*w[1],z[0]*w[1]+z[1]*w[0])
def chi(m):
 import math
 s=0
 for j in range(-math.isqrt(m),math.isqrt(m)+1):
  for k in range(-math.isqrt(m),math.isqrt(m)+1):
   if j*j+k*k==m:
    z=(1,0)
    for h in range(8):z=mul(z,(j,k))
    s+=z[0]
 assert s%4==0;return s//4 if m else 0
A=[]
for size in range(6):
 import math
 n=2*size+1;m=4*n+1;ss=sum((-1)**(k//2)*chi(m-k*k)*(1 if k==0 else 2) for k in range(0,math.isqrt(m)+1,2));k=3;j=2;sign=-1
 while n-j>=0:
  ss+=sign*32*k*A[(n-j)//2];k+=2;j+=k-1;sign=-sign
 assert ss%32==0;A.append(ss//-32)
test(2608,list(range(6)),A)
(R/'diagnostics.json').write_text(json.dumps(diag,indent=2)+'\n')
subprocess.run(['python',str(R/'build.py'),'decisions-last.json','batch05-definition-backfill'],check=True)
D=R/'batch05-definition-backfill';(D/'java').mkdir(exist_ok=True)
parents=['A006266','A006267','A259708','A006538','A002607']
for a in [f'A{int(n):06}' for n in dec]+parents:shutil.copyfile(R/'java'/f'{a}.java',D/'java'/f'{a}.java')
for f in ['prepare-last.py','decisions-last.json','java-other-retrieval.json','java-parent-retrieval.json']:shutil.copyfile(R/f,D/f)
lookup={x['name']:x for f in ['java-other-retrieval.json','java-parent-retrieval.json'] for x in json.load(open(R/f))['files']};led=json.load(open(D/'ledger.json'))
for e in led['entries']:e['research_record']['implementation_provenance']=lookup[e['oeis']];e['research_record']['implementation_commit']='99286179ae5dddb69cc2c6418f770e66da092bd3';e['research_record']['supporting_java_sources']=parents
(D/'ledger.json').write_text(json.dumps(led,indent=2)+'\n');p=json.load(open(D/'resume.json'));p['ledger_sha256']=hashlib.sha256((D/'ledger.json').read_bytes()).hexdigest();(D/'resume.json').write_text(json.dumps(p,indent=2)+'\n');(D/'java-checksums.json').write_text(json.dumps({f.name:hashlib.sha256(f.read_bytes()).hexdigest() for f in (D/'java').glob('*')},indent=2)+'\n')
elems=[dict(path='supplements/2026-12-05/'+D.name+'/'+str(f.relative_to(D)),mode='100644',type='blob',content=f.read_text()) for f in D.rglob('*') if f.is_file()];elems.append(dict(path='supplements/resume.json',mode='100644',type='blob',content=(D/'resume.json').read_text()))
def blob(s):b=s.encode();return hashlib.sha1(b'blob '+str(len(b)).encode()+b'\0'+b).hexdigest()
(R/'bundle.json').write_text(json.dumps(dict(tree_elements=elems,expected_blobs={e['path']:blob(e['content']) for e in elems})))
