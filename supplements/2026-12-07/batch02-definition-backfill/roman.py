from pathlib import Path
from fractions import Fraction
import json,time
R=Path(__file__).parent;D=R/'batch02-definition-backfill';t=time.monotonic()
letters=[0,1,2,3,2,1,2,3,4,2]
strokes=[[0,1,2,3,3,2,3,4,5,3],[0,2,4,6,4,2,4,6,8,4],[0,2,4,6,5,3,5,7,9,6]]
def g(r,c):
 digits=[r%10,(r//10)%10,r//100]
 return sum((strokes[j] if c==4 else letters)[d] for j,d in enumerate(digits))
tests=[]
def check(n,values):
 actual=[int(x) for l in (R/'sources'/f'A{n:06}.seq').read_text().splitlines() if l.startswith(('%S','%T','%U')) for x in l[11:].split(',') if x.strip()];v=values[:len(actual)];assert v==actual,(n,actual,v);tests.append(dict(oeis=f'A{n:06}',actual=actual,computed=v,scope='Exact small indexing diagnostics, not independent enumeration or all-index proof.'))
for n,c in [(2963,4),(6968,1)]:check(n,[c*(k//1000)+g(k%1000,c) for k in range(1,301)])
inv=[]
for s in range(1,200):
 v=[1000*((s-g(r,4))//4)+r for r in range(1000) if s>=g(r,4) and (s-g(r,4))%4==0 and 1000*((s-g(r,4))//4)+r>0];inv.append(min(v))
check(2964,inv)
ledger=json.loads((D/'ledger.json').read_text())
for e in ledger['entries']:
 if e['oeis'] in ['A002963','A006968']:
  c=4 if e['oeis']=='A002963' else 1;r=e['research_record'];formula=f'F(z)={c}*z/1000 + sum_(k=0..999) H_k*exp(2*pi*i*k*z/1000), H_k=(1/1000)*sum_(r=0..999)(g(r)-{c}*r/1000)*exp(-2*pi*i*k*r/1000).'
  e.update(continuation='YES',F_i=f'{c}*i/1000 + sum_(k=0..999) H_k*exp(-2*pi*k/1000)')
  r.update(explicit_continuation_formula=formula,analytic_domain_and_branches='Entire complex plane; finite exponential sum, no branches.',derivation_proof_status='structural_all_index_proof_verified',proof_references=['shared-proofs.md#roman-residue-fourier'],continuation_outcome='verified_continuation',rigorous_continuation=True,F_i=e['F_i'],candidate_formula_or_mechanism=None)
  r['derivation']+=' Proof: unique division n=1000q+r and concatenated source blocks give c*q+g(r); Fourier orthogonality recovers periodic g(r)-c*r/1000 at every integer. The z term restores c*n/1000. No finite exceptional patch is used.'
  r['integer_verification']['exact_diagnostic_terms']=len(next(x for x in tests if x['oeis']==e['oeis'])['actual'])
  r['provisional_research_interest_score']=1;r['score_rationale']='Routine finite-dimensional residue Fourier continuation; novelty and intrinsic selection unassessed.'
for e in ledger['entries']:
 if e['oeis']=='A002964':e['research_record']['integer_verification']['exact_diagnostic_terms']=len(next(x for x in tests if x['oeis']==e['oeis'])['actual'])
count=sum(len(x['actual']) for x in tests);ledger['counts'].update(verified_positives=2,rigorous=2,bounded_unresolved=len(ledger['entries'])-2,exact_small_diagnostic_comparisons=count)
(D/'ledger.json').write_text(json.dumps(ledger,indent=2)+'\n');resume=json.loads((D/'resume.json').read_text());resume['counts_this_batch']=ledger['counts'];resume['counts_this_run'].update(verified_positives=2,rigorous=2,bounded_unresolved=resume['counts_this_run']['first_pass_screens']-2,exact_small_diagnostic_comparisons=192+count)
(D/'resume.json').write_text(json.dumps(resume,indent=2)+'\n')
(D/'statistics.json').write_text(json.dumps(dict(counts=ledger['counts'],found_screened='2/22',rigorous_screened='2/22',rigorous_found='2/2',distinguished_screened='0/22',distinguished_found='0/2',fully_audited_screened='0/22',literature_selection_unaudited=22,master_coverage=None),indent=2)+'\n')
(D/'roman-diagnostics.json').write_text(json.dumps(dict(tests=tests,wall_seconds=time.monotonic()-t),indent=2)+'\n')
s=(D/'STATUS.md').read_text();s=s.replace('No Fi or nonexistence claim.','Two entire residue-Fourier continuations with exact finite F(i) expressions, under explicit repeated-M convention; no nonexistence claim.');s=s.replace(str({}),str({}));s=s.replace('|A002963|NO|','|A002963|YES|').replace('|A006968|NO|','|A006968|YES|');start=s.index('{');end=s.index('}',start)+1;s=s[:start]+str(ledger['counts'])+s[end:];(D/'STATUS.md').write_text(s)
print({'verified':2,'diagnostics':count,'wall_seconds':time.monotonic()-t})
