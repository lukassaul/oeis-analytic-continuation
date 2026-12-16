from pathlib import Path
import json
R=Path(__file__).parent
def save(n,v):(R/n).write_text(json.dumps(v,indent=2)+'\n')
i=json.load(open(R/'inputs.json'));i['pointer']=json.load(open(R/'current-resume.json'));save('inputs-current.json',i)
s=(R/'build.py').read_text().replace("R/'inputs.json'","R/'inputs-current.json'").replace("if (R/name).exists():shutil.copyfile(R/name,D/name)","if (R/name).exists():shutil.copyfile(R/name,D/name)")
s=s.replace("for name in ['build.py','decisions.json','diagnostics.json','diagnose.py','source-manifest.json','primary-scope.json','fetch.py','retrieval.json','retrieval-an-mui.json']:","for name in ['build02.py','diagnostics.json','source-manifest.json','primary-scope.json','retrieval-triangular.json']:")
s=s.replace("elements=[dict(path=", "shutil.copyfile(R/(sys.argv[1] if len(sys.argv)>1 else 'decisions.json'),D/'decisions.json')\nelements=[dict(path=")
(R/'build02.py').write_text(s)
d={}
for n,kind in [(6803,'bond'),(6836,'site')]:d[str(n)]=dict(mathematical_class='High-density directed triangular '+kind+' percolation probability coefficients',note='Actual offset0 and a0=1 retained. Primary Table'+('VIII' if kind=='bond' else 'III')+' matches all exported terms. q=1-p; directed graph is Figure1. The appendix fixes the site origin as occupied. This is a stabilized finite-lattice coefficient sequence, not index continuation; no full-index formula established by routine handlers in this bounded scope.',next_test='Seek an index-transform prescription for the coefficient-stabilized animal/perimeter expression; prove convergence, branches and recovery at every actual index before F(i).',primary='triangular: Jensen/Guttmann cond-mat/9511084v1 section2/Figure1, Table'+('VIII' if kind=='bond' else 'III')+', AppendixA.1',candidate=None)
save('decisions02.json',d)
p={'screening_protocol':'breadth-first-v1','scope':'Definition/normalization/selected tables only; full coefficient-index literature and selection audits deferred.','sources':[dict(key='triangular',url='https://arxiv.org/pdf/cond-mat/9511084',pinned_version='v1',sha256='0517a7690b20fad51f65d85ae9a502ed2af7acd6ae6a65dc8f1bc0a4e56c5e9a',sections='section2 Figure1, TablesIII/VIII, AppendixEqA.1',selected_evidence='Acyclic triangular orientation as Figure1. q=1-p. P(q)=lim_N P_N(q), with coefficients stable to order N(site) or2N(bond). Appendix: P_site(q)=1-sum_A q^perimeter(A)*(1-q)^(size(A)-1), origin certainly occupied; bond exponent=size(A). No GF-variable continuation counted as index continuation.') ]};save('primary-scope02.json',p);save('primary-scope.json',p)
# Source-table substitutions only, not enumeration.
b=(R/'primary/triangular.txt').read_text();tables={6803:b.split('n               an              n                     an')[1].split('Table VIII:')[0],6836:b.split('n       an           n              an')[1].split('Table III:')[0]};tests=[]
for n,txt in tables.items():
 vals={}
 for l in txt.splitlines():
  x=l.split()
  if len(x)==4 and all(v.lstrip('-').isdigit() for v in x):vals[int(x[0])]=int(x[1]);vals[int(x[2])]=int(x[3])
 raw=(R/'sources'/('A%06d.seq'%n)).read_text();a=[int(v) for l in raw.splitlines() if l[:2] in ['%S','%T','%U'] for v in l[11:].split(',') if v];pred=[vals[j] for j in range(len(a))];assert a==pred;tests.append(dict(oeis='A%06d'%n,actual=a,predicted=pred,scope='Primary table comparison; no independent enumeration or proof'))
save('diagnostics.json',dict(tests=tests,exact_comparisons=sum(len(t['actual']) for t in tests),samples_are_not_proof=True))
s=(R/'package.py').read_text().replace("D=R/'batch01-primary-definition-backfill'","D=R/'batch02-primary-definition-backfill'").replace('2026-12-16/batch01-primary-definition-backfill/','2026-12-16/batch02-primary-definition-backfill/').replace("Q=json.load(open(R/'old-queue.json'))","Q=json.load(open(R/'batch01-primary-definition-backfill/pending-definition-attempts.json'))").replace("actual_new_screens=len(ids)","actual_new_screens=7").replace('Five newly screened definitions removed','Two additional newly screened definitions removed')
(R/'package02.py').write_text(s)
