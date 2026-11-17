from pathlib import Path
import json,hashlib,time,sys
from fractions import Fraction as Q
from math import comb,factorial
import sympy as s
R=Path(__file__).parent;lo,hi=map(int,sys.argv[1:3]);D=R/f'batch{1 if lo==5232 else 2 if lo==5282 else 3:02}-A{lo:06}-A{hi:06}';D.mkdir(exist_ok=True);x,z=s.symbols('x z');PIN='22f61a38082e35fa4d80f1b8c92d0874238bd522';notes=json.loads((R/'notes.json').read_text());inp=json.loads((R/'inputs.json').read_text())
def save(p,o):p.write_text(json.dumps(o,indent=2,ensure_ascii=False)+'\n')
def sha(b):return hashlib.sha256(b).hexdigest()
def parse(n):
 a=f'A{n:06}';ls=(R/'sources'/f'{a}.seq').read_text().splitlines();f=lambda k:'\n'.join(l[11:] for l in ls if l.startswith('%'+k+' '));return dict(a=a,name=f('N'),offset=f('O'),start=int(f('O').split(',')[0]),F=f('F'),refs=f('D')+'\n'+f('H'),comments=f('C'),terms=[int(v) for l in ls if l[:2] in ['%S','%T','%U'] for v in l[11:].split(',') if v])
verification_started=time.time()
S={n:parse(n) for n in range(lo,hi+1)};P={};checks={};candidates={5246,5257,5288,5289,5313,5337,5338,5339,5340,5341}
def positive(n,formula,domain,proof,kind):P[n]=dict(formula=formula,domain=domain,proof_template=proof,mathematical_class=kind)
# Rational handler is restricted to proper GFs without finite polynomial transients.
rat={5232:(1-x+x*x)/((1-x)**2*(1-x*x)*(1-x**4)),5247:(2+x-3*x*x-x**3)/(1-3*x*x+x**4),5251:x*(1-x)/(1-2*x+x*x-x**3),5252:(1-x)/(1-2*x+x*x-x**4),5253:(1-x+x**4)/(1-2*x+x*x-x**5),5314:x/(1-2*x+x*x-x**3)}
for n,g in rat.items():
 if n not in S:continue
 N,Qp=s.fraction(s.cancel(g));assert s.degree(N,x)<s.degree(Qp,x) and Qp.subs(x,0)!=0
 vals=[int(s.expand(s.series(g,x,0,8).removeO()).coeff(x,k)) for k in range(8)];assert vals==S[n]['terms'][:8]
 checks[n]=8
 positive(n,f'R[{s.sstr(N)} ; {s.sstr(Qp)}](z), defined exactly in shared-proofs.md#rational','Entire C; logs Arg in (-pi,pi], negative real bases use +i*pi. Polynomial binomial factors, not Gamma quotients.', 'rational','Rational GF / finite exponential polynomial')
for n,fo,domain,proof,kind in [
(5248,'((3+sqrt(5))/2)^z+((3-sqrt(5))/2)^z','Entire C; real logs of both positive bases.','binet','Lucas bisection'),
(5249,'BarnesG(2*z+1)/BarnesG(z+1)^4','Meromorphic C; holomorphic Re z>-1/2; standard single-valued Barnes G.','barnes','Cauchy determinant / Barnes'),
(5258,'3F2(z+1,-z,-z;1,1;1)','Holomorphic Re z>-1; absolutely convergent defining series, excess 1+z.','hypergeometric','Apery binomial sum'),
(5259,'4F3(z+1,z+1,-z,-z;1,1,1;1)','Entire parameter z; absolutely convergent defining series, fixed excess1.','hypergeometric','Apery binomial sum'),
(5260,'4F3(-z,-z,-z,-z;1,1,1;1)','Holomorphic Re z>-3/4; absolutely convergent defining series, excess3+4z.','hypergeometric','Fourth binomial powers'),
(5261,'5F4(-z,-z,-z,-z,-z;1,1,1,1;-1)','Holomorphic Re z>-4/5; absolutely convergent series on this stated sufficient domain, excess4+5z.','hypergeometric','Fifth binomial powers'),
(5262,'(28*exp(z*log(2))-18*z-exp(i*pi*z)-21)/6','Entire C; log2 real, fixed log(-1)=i*pi.','floor-parity','Floor / parity exponential polynomial'),
(5286,'(z+3)*(z^2+6*z+2)/6','Entire C; polynomial, no branch.','polynomial','Polynomial'),
(5287,'z*(z+1)*(z^2+z-14)/24','Entire C; polynomial; required integers n>=4 only.','fixed-inversions','Fixed inversion polynomial'),
(5317,'(exp(z*log(2))+Gamma(2*z+1)/Gamma(z+1)^2)/2','Meromorphic C; holomorphic Re z>-1/2; log2 real, Gamma single-valued.','gamma','Central binomial / exponential sum'),
(5319,'((3+2*sqrt(2))^z-(3-2*sqrt(2))^z)/sqrt(2)','Entire C; real logs of positive bases.','binet','Second-order Binet'),
(5320,'sqrt(3)*((2+sqrt(3))^z-(2-sqrt(3))^z)/2','Entire C; real logs of positive bases.','binet','Second-order Binet'),
(5329,'exp(log(2)*z*(z+1)/2)*(q;q)_infinity/(q^(z+1);q)_infinity, q=1/2','Meromorphic C; holomorphic Re z>-1; q^w=exp(-w*log2), log2 real.','q-product','q-factorial')]:
 if n in S:positive(n,fo,domain,proof,kind)
for n in range(5322,5326):
 if n in S:positive(n,f'2/pi Integral_0^pi sin(theta)*sin({n-5319}*theta)*(1+2*cos(theta))^z dtheta','Holomorphic Re z>-1; positive base real log; negative base log|t|+i*pi; improper integral at simple zero2pi/3.','motzkin','Motzkin endpoint spectral moment')
# Small exact diagnostics; never substitute for all-index arguments.
for n in S:
 if n in (5258,5259,5260,5261):
  def v(k):return sum(comb(k,j)**(2 if n in (5258,5259) else n-5256)* (comb(k+j,j)**(n-5257) if n in (5258,5259) else 1) for j in range(k+1))
  assert [v(k) for k in range(5)]==S[n]['terms'][:5];checks[n]=5
 if n==5249:
  def G(k):return s.prod(factorial(j) for j in range(k-1))
  assert [int(G(2*k+1)/G(k+1)**4) for k in range(5)]==S[n]['terms'][:5];checks[n]=5
 if n==5248:
  a=[2,3]
  for k in range(2,6):a.append(3*a[-1]-a[-2])
  assert a==S[n]['terms'][:6];checks[n]=6
 if n==5262:
  assert [(28*2**k-18*k-(-1)**k-21)//6 for k in range(6)]==S[n]['terms'][:6];checks[n]=6
 if n in (5286,5287):
  f=lambda k:(k+3)*(k*k+6*k+2)//6 if n==5286 else k*(k+1)*(k*k+k-14)//24
  assert [f(k) for k in range(S[n]['start'],S[n]['start']+5)]==S[n]['terms'][:5];checks[n]=5
 if n==5317:assert [(2**k+comb(2*k,k))//2 for k in range(6)]==S[n]['terms'][:6];checks[n]=6
 if n in (5319,5320):
  a=[0,4 if n==5319 else 3];b=6 if n==5319 else 4
  for k in range(2,6):a.append(b*a[-1]-a[-2])
  assert a==S[n]['terms'][:6];checks[n]=6
 if 5322<=n<=5325:
  h=n-5320;v=[1]+[0]*12;out=[v[h]]
  for k in range(1,h+5):v=[v[j]+(v[j-1] if j else 0)+(v[j+1] if j<12 else 0) for j in range(13)];out.append(v[h])
  assert out[h:h+5]==S[n]['terms'][:5];checks[n]=5
 if n==5329:assert [int(s.prod(2**j-1 for j in range(1,k+1))) for k in range(6)]==S[n]['terms'][:6];checks[n]=6
verification_seconds=time.time()-verification_started
entries=[]
for n,d in S.items():
 note=notes.get(str(n))
 if 5290<=n<=5310:
  note='String-state representation/mass-level coefficients; ordinary partition/product GF route inspected, not coefficient-index continuation. Actual offset and initial coefficients retained. Next: retrieve exact sector GF and examine a branch-normalized coefficient kernel; literature and contour selection deferred.'
  if n==5304:note+=' Source explicitly queries product exponent continuation; do not infer it from displayed prefix.'
  if n in (5309,5310):note+=' Source rejects or doubts the old rational GF; it is not used.'
 assert note,n
 p=P.get(n);status='verified_positive' if p else 'candidate_formula_proof_deferred' if n in candidates else 'screened_unresolved'
 rr=dict(oeis_identifier=d['a'],sequence_identity=d['name'],mathematical_class=p['mathematical_class'] if p else d['name'],actual_offset=d['offset'],exceptional_term_handling=dict(first_terms=d['terms'][:8],first_actual_index=d['start'],scope=note),explicit_continuation_formula=p['formula'] if p else None,analytic_domain_and_branches=p['domain'] if p else None,derivation_proof_status='structural_all_index_verified' if p else 'candidate_proof_deferred' if n in candidates else 'no_continuation_found_in_bounded_scope',derivation=note,proof_references=['shared-proofs.md#'+p['proof_template']] if p else [],integer_identity_source=f'sources/{d["a"]}.seq:%N,%F',integer_verification=dict(exact_diagnostic_terms=checks.get(n,0),not_all_index_proof=True,independent_enumeration=False),uniqueness_status='deferred',admissible_function_class=None,literature_status='unresolved',exact_publication_evidence=None,search_scope='Pinned OEIS entry definitions, offsets, initial terms, formulas and reference trail only; no external publication contents checked in this breadth-first cohort.',provisional_research_interest_score=1 if p else None,score_rationale='Routine catalogue construction; deeper promise separate.' if p else 'Unscored; first-pass failure is not low interest.',investigation_status='provisional',continuation_outcome='continuation_found' if p else 'candidate_formula' if n in candidates else 'no_continuation_found',rigorous_continuation=bool(p),distinguished_continuation=False,F_i=dict(exact_expression=p['formula'].replace('(z)','(i)')+' evaluated at z=i',numerical_evaluation='deferred') if p else None,attempted_methods=note,next_test='Literature/selection audit deferred; any paper contribution must exceed routine substitution.' if p else note,novelty='PROVISIONAL; none claimed',journal_viability='not a manuscript candidate',screening_protocol='breadth-first-v1',audit_scope='First pass with shared structural proofs for positives; extensive literature, uniqueness, independent enumeration, numerical Fi deferred.',method_version=2,scoring_policy_version=2,retrieval_provenance=dict(commit=PIN,url=f'https://raw.githubusercontent.com/oeis/oeisdata/{PIN}/seq/{d["a"][:4]}/{d["a"]}.seq',sha256=sha((R/'sources'/f'{d["a"]}.seq').read_bytes())))
 entries.append(dict(oeis=d['a'],review_status='SCREENED',continuation='YES' if p else 'CANDIDATE' if n in candidates else 'NO',literature='UNRESOLVED',F_i=rr['F_i'],screening_protocol='breadth-first-v1',research_record=rr))
counts=dict(first_pass_screens=len(entries),verified_positives=len(P),found=len(P),rigorous=len(P),candidate_formulas_awaiting_proof=sum(n in candidates for n in S),unresolved_screens=sum(n not in P and n not in candidates for n in S),fully_audited_analyses=0,distinguished=0,pending_source_failures=0,unaudited_literature_and_selection=len(entries),exact_diagnostic_checks=sum(checks.values()),new_manuscript_candidates=0)
ledger=dict(schema_version=2,methodology_version=2,scoring_policy_version=2,screening_protocol='breadth-first-v1',run_date='2026-11-17',entries=entries,new_batch_counts=counts,next_untouched_accession=f'A{hi+1:06}',master_cumulative_totals=None,cohort_note='Do not pool with prior deeper audit yield; historical master/recovery unreconciled; earlier106 gaps including A002560 retained.')
save(D/'ledger.json',ledger);save(D/'deferred-work.json',[dict(oeis=e['oeis'],status=e['research_record']['derivation_proof_status'],next_test=e['research_record']['next_test']) for e in entries]);save(D/'statistics.json',dict(counts=counts,screening_protocol='breadth-first-v1',ratios=dict(found_screened=f'{len(P)}/{len(entries)}',rigorous_screened=f'{len(P)}/{len(entries)}',rigorous_found=f'{len(P)}/{len(P)}',distinguished_screened=f'0/{len(entries)}',distinguished_found=f'0/{len(P)}',fully_audited_screened=f'0/{len(entries)}'),global_coverage='Unknown pending master reconciliation; only this batch counted.'))
(D/'sources').mkdir(exist_ok=True)
for n in S:(D/'sources'/f'A{n:06}.seq').write_bytes((R/'sources'/f'A{n:06}.seq').read_bytes())
save(D/'source-checksums.json',{p.name:sha(p.read_bytes()) for p in sorted((D/'sources').glob('*.seq'))});save(D/'research-candidates.json',dict(new_ranked_leads=[],manuscript_candidates=[],inherited_queue='Preserved; no reranking.'))
pre='supplements/2026-11-17/'+D.name;resume=dict(latest_run_id=D.name,latest_ledger=pre+'/ledger.json',latest_resume_metadata=pre+'/resume.json',next_untouched_supplemental_cursor=f'A{hi+1:06}',ledger_sha256=sha((D/'ledger.json').read_bytes()),unreconciled_master=True,earliest_inherited_pending='A002560',screening_protocol='breadth-first-v1',counts_this_batch=counts)
save(D/'resume.json',resume)
retr=json.loads((R/('retrieval-times.json' if lo<5332 else 'retrieval-times-extra.json')).read_text());tim=dict(retrieval_wall_seconds_for_source_group=retr['wall_seconds'],retrieved_group_size=len(retr['files']),analysis_and_setup_elapsed_seconds=time.time()-inp['started_epoch']-retr['wall_seconds']-verification_seconds,verification_compute_seconds=verification_seconds,measured_until_epoch=time.time(),verification_compute_scope='Exact small indexing diagnostics only; timed together with record building; persistence timing recorded separately after verified commit.');save(D/'timing.json',tim)
rows='\n'.join(f'|{e["oeis"]}|{e["continuation"]}|{e["research_record"]["sequence_identity"].replace("|","/") }|' for e in entries)
(D/'STATUS.md').write_text(f'# Breadth-first screens, 2026-11-17\n\nA{lo:06}–A{hi:06}: {counts}.\n\nAll records provisional for full investigation. Literature and selection not assessed; scores separate from success. No new research lead or manuscript candidate. See [ledger](ledger.json), [statistics](statistics.json), [deferred work](deferred-work.json), [shared proofs](shared-proofs.md), [timing](timing.json).\n\nNext cursor after verified commit: A{hi+1:06}. Earlier106 gaps/earliest A002560 and November7/8/9 reconciliation remain. Current master totals unknown. Library master live read/version guards unavailable; identities unchanged. No public release or schedule change.\n\n|OEIS|Outcome|Identity|\n|---|---|---|\n'+rows+'\n')
print(json.dumps(dict(directory=str(D),counts=counts)))
