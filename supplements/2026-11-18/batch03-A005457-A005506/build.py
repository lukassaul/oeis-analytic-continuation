from pathlib import Path
import json,hashlib,time,sys
from fractions import Fraction as Q
from math import comb,factorial
R=Path(__file__).parent;lo,hi=map(int,sys.argv[1:3]);D=R/f'batch{1 if lo==5357 else 2 if lo==5407 else 3:02}-A{lo:06}-A{hi:06}';D.mkdir(exist_ok=True);PIN='22f61a38082e35fa4d80f1b8c92d0874238bd522';notes=json.loads((R/'notes.json').read_text());inp=json.loads((R/'inputs.json').read_text())
def save(p,o):p.write_text(json.dumps(o,indent=2,ensure_ascii=False)+'\n')
def sha(b):return hashlib.sha256(b).hexdigest()
def parse(n):
 a=f'A{n:06}';ls=(R/'sources'/f'{a}.seq').read_text().splitlines();f=lambda k:'\n'.join(l[11:] for l in ls if l.startswith('%'+k+' '));return dict(a=a,name=f('N'),offset=f('O'),start=int(f('O').split(',')[0]),F=f('F'),refs=f('D')+'\n'+f('H'),comments=f('C'),terms=[int(v) for l in ls if l[:2] in ['%S','%T','%U'] for v in l[11:].split(',') if v])
verification_started=time.time();S={n:parse(n) for n in range(lo,hi+1)};P={};checks={};candidates={5386,5389,5390,5403,5404,5405,5406,5407,5409,5431,5436}
def positive(n,formula,domain,proof,kind):
 if n in S:P[n]=dict(formula=formula,domain=domain,proof_template=proof,mathematical_class=kind)
positive(5359,'Gamma(z+1)*(1+cos(pi*z))/2','Meromorphic C; holomorphic Re z>-1. Standard Gamma and cosine.','parity','Gamma / finite parity projector')
for n in range(5362,5367):
 d=n-5358;positive(n,f'{d}F{d-1}(-z,-z-1,...,-z-{d-1};2,3,...,{d};{(-1)**d})',f'Holomorphic Re z>{Q(1,d)-d}; defining absolutely convergent series, excess {d*d-1}+{d}*z. Fixed lower positive integers; no argument branch.', 'hoggatt',f'Hoggatt hypergeometric d={d}')
positive(5367,'exp((z+1)*log(4))+exp((z+1)*log(2))-2','Entire C; real logs of2,4.','exponential','Exponential polynomial')
positive(5369,'-sin(pi*z)*tan((pi/2)*sqrt(1+4*z))/sqrt(1+4*z), with all removable values filled analytically','Entire C after removable singularities. tan(sqrt(w))/sqrt(w) even in sqrt, so branch-independent meromorphic function of w; pronic poles canceled.', 'pronic','Structured pronic indicator formula')
positive(5370,'B(B(z+1)+1), B(w)=(exp(w*log(phi))-exp(w*(-log(phi)+i*pi)))/sqrt(5), phi=(1+sqrt(5))/2','Entire C; positive phi log real and negative Binet base fixed upper log -log(phi)+i*pi.','composition','Nested Fibonacci composition')
positive(5371,'L(L(z)), L(w)=exp(w*log(phi))+exp(w*(-log(phi)+i*pi)), phi=(1+sqrt(5))/2','Entire C; fixed Binet base logs as in composition proof.','composition','Nested Lucas composition')
positive(5372,'L(L(z+1)+1), L(w)=exp(w*log(phi))+exp(w*(-log(phi)+i*pi)), phi=(1+sqrt(5))/2','Entire C; fixed Binet base logs as in composition proof.','composition','Nested Lucas composition')
positive(5408,'2*z+1','Entire C, polynomial.','polynomial','Linear polynomial')
positive(5418,'exp((z-2)*log(2))+(1+cos(pi*z))/2*exp((z/2-1)*log(2))+(1-cos(pi*z))/2*exp((z-3)/2*log(2))','Entire C; log2 real, cosine parity prescription. Actual required integers n>=1.','reversal','Finite parity / word-reversal Burnside')
positive(5425,'1/sqrt(2*pi) Integral_{-infinity..infinity} exp(-t^2/2)*(t+2)^z dt','Holomorphic Re z>-1; positive base real log, negative base log|t+2|+i*pi; integrable improper point t=-2.','normal','Signed-base shifted Gaussian moments')
for n,pow in [(5429,3),(5430,1)]:positive(n,f'z^{pow}*Gamma(2*z+1)/Gamma(z+1)^2','Meromorphic C; holomorphic Re z>-1/2; single-valued Gamma, integer polynomial power.','gamma','Polynomial times central-binomial Gamma')
for n,shift in [(5442,1),(5443,0)]:positive(n,f'Gamma(z+1)*B(z+{shift}), B(w)=(exp(w*log(phi))-exp(w*(-log(phi)+i*pi)))/sqrt(5), phi=(1+sqrt(5))/2','Meromorphic C; holomorphic Re z>-1; fixed upper negative Binet log and real log(phi), standard Gamma.','gamma-binet','Factorial / Fibonacci product')
positive(5448,'3*z*(z-1)/2+1','Entire C; polynomial; actual required integers n>=1.','polynomial','Centered triangular polynomial')
positive(5449,'z*(3*z+1)/2','Entire C; polynomial, includes a0=0.','polynomial','Second pentagonal polynomial')
def ck(n,vals):
 assert list(vals)==S[n]['terms'][:len(vals)],(n,vals,S[n]['terms'][:len(vals)]);checks[n]=len(vals)
def fib(n):
 a,b=0,1
 for k in range(n):a,b=b,a+b
 return a
def luc(n):return fib(n+1)+(fib(n-1) if n else 1)
for n in S:
 if n==5359:ck(n,[factorial(k) if k%2==0 else 0 for k in range(5)])
 if 5362<=n<=5366:
  d=n-5358;vals=[]
  for m in range(5):
   total=t=Q(1)
   for k in range(1,m+1):t*=Q(comb(m+d-k,d),comb(d+k-1,d));total+=t
   vals.append(int(total))
  ck(n,vals)
 if n==5367:ck(n,[4**(k+1)+2**(k+1)-2 for k in range(5)])
 if n==5369:ck(n,[int(any(k==m*(m+1) for m in range(8))) for k in range(8)])
 if n==5370:ck(n,[fib(fib(k+1)+1) for k in range(5)])
 if n==5371:ck(n,[luc(luc(k)) for k in range(5)])
 if n==5372:ck(n,[luc(luc(k+1)+1) for k in range(5)])
 if n==5408:ck(n,[2*k+1 for k in range(5)])
 if n==5418:ck(n,[int(Q(2)**(k-2)+Q(2)**(k//2-1)) for k in range(1,6)])
 if n==5425:ck(n,[sum(comb(k,2*j)*2**(k-2*j)*factorial(2*j)//(2**j*factorial(j)) for j in range(k//2+1)) for k in range(5)])
 if n in (5429,5430):ck(n,[k**(3 if n==5429 else 1)*comb(2*k,k) for k in range(5)])
 if n in (5442,5443):ck(n,[factorial(k)*fib(k+(1 if n==5442 else 0)) for k in range(5)])
 if n==5448:ck(n,[3*k*(k-1)//2+1 for k in range(1,6)])
 if n==5449:ck(n,[k*(3*k+1)//2 for k in range(5)])
# Additional reusable handlers for the third checkpoint.
positive(5460,'(3*z+4)*Gamma(z+4)/24','Meromorphic C; holomorphic Re z>-4; standard Gamma.','gamma-polynomial','Polynomial times factorial')
positive(5461,'z*(z+1)*Gamma(z+4)/48','Meromorphic C; holomorphic Re z>-4; standard Gamma.','stirling-diagonal','Fixed Stirling defect3 / factorial')
for n in range(5462,5465):
 d=n-5458;positive(n,f'Gamma(z+3)*Q_{d}(z+2), Q_d is the explicit finite polynomial in shared-proofs.md#stirling-diagonal','Meromorphic C; holomorphic Re z>-3. Polynomial Q_d evaluated without apparent Gamma/polynomial quotients.','stirling-diagonal',f'Fixed Stirling defect{d} / factorial')
positive(5465,'exp(-1)*Sum_{k>=0} exp(z*log(k+2))/k! - exp(z*log(3))','Entire C; locally uniformly convergent factorial-weighted series; all logarithms real positive-base.','dobinski','Shifted Poisson moment difference')
positive(5475,'z*(5*z+1)/2','Entire C; polynomial, a0=0.','polynomial','Quadratic polynomial')
positive(5476,'z*(5*z-1)/2','Entire C; polynomial, a0=0.','polynomial','Quadratic polynomial')
positive(5477,'exp(log(2)*(z^2+z-2)/2)*(exp(z*log(2))-1)*(-q;q)_infinity/(-q^z;q)_infinity, q=1/2','Meromorphic C with possible poles z=-k+(2m+1)*pi*i/log(q), k>=0,m integer; holomorphic off this lattice, containing every actual n>=0 and i. q^z=exp(-z*log2).','q-plus','q-Pochhammer product')
positive(5491,'z^3+3*z+1','Entire C; polynomial.','polynomial','Cubic polynomial')
positive(5492,'z^4-16*z^3+102*z^2-300*z+340','Entire C; polynomial; required integers n>=4.','polynomial','Quartic polynomial')
for n,r in [(5493,2),(5494,3)]:positive(n,f'exp(-1)*Sum_{{k>=0}} exp(z*log(k+{r}))/k!','Entire C; locally uniformly convergent factorial-weighted series, positive-base real logarithms.','dobinski',f'{r}-Bell shifted Poisson moments')
def stirl(N,K):
 a=[1]+[0]*N
 for m in range(1,N+1):a=[0]+[a[j-1]+j*a[j] for j in range(1,N+1)]
 return a[K]
def bell(N):return sum(stirl(N,k) for k in range(N+1))
for n in S:
 start=S[n]['start']
 if n==5460:ck(n,[(3*k+4)*factorial(k+3)//24 for k in range(5)])
 if n==5461:ck(n,[k*(k+1)*factorial(k+3)//48 for k in range(1,6)])
 if 5462<=n<=5464:ck(n,[factorial(k-start)*stirl(k+2,k-(start-1)) for k in range(start,start+5)])
 if n in (5465,5493,5494):
  r=3 if n==5494 else 2
  ck(n,[sum(comb(k,j)*r**(k-j)*bell(j) for j in range(k+1))-(3**k if n==5465 else 0) for k in range(5)])
 if n in (5475,5476):ck(n,[k*(5*k+(1 if n==5475 else -1))//2 for k in range(5)])
 if n==5477:
  vals=[0]
  for k in range(1,5):
   v=2**(k-1)*(2**k-1)
   for j in range(1,k):v*=2**j+1
   vals.append(v)
  ck(n,vals)
 if n==5491:ck(n,[k**3+3*k+1 for k in range(5)])
 if n==5492:ck(n,[k**4-16*k**3+102*k*k-300*k+340 for k in range(4,9)])

verification_seconds=time.time()-verification_started

entries=[]
for n,d in S.items():
 note=notes.get(str(n))
 if False:
  note='String-state representation/mass-level coefficients; ordinary partition/product GF route inspected, not coefficient-index continuation. Actual offset and initial coefficients retained. Next: retrieve exact sector GF and examine a branch-normalized coefficient kernel; literature and contour selection deferred.'
  if n==5304:note+=' Source explicitly queries product exponent continuation; do not infer it from displayed prefix.'
  if n in (5309,5310):note+=' Source rejects or doubts the old rational GF; it is not used.'
 assert note,n
 p=P.get(n);status='verified_positive' if p else 'candidate_formula_proof_deferred' if n in candidates else 'screened_unresolved'
 rr=dict(oeis_identifier=d['a'],sequence_identity=d['name'],mathematical_class=p['mathematical_class'] if p else d['name'],actual_offset=d['offset'],exceptional_term_handling=dict(first_terms=d['terms'][:8],first_actual_index=d['start'],scope=note),explicit_continuation_formula=p['formula'] if p else None,candidate_formula_or_mechanism=(d['F']+'; '+note) if n in candidates else None,analytic_domain_and_branches=p['domain'] if p else None,derivation_proof_status='structural_all_index_verified' if p else 'candidate_proof_deferred' if n in candidates else 'no_continuation_found_in_bounded_scope',derivation=note,proof_references=['shared-proofs.md#'+p['proof_template']] if p else [],integer_identity_source=f'sources/{d["a"]}.seq:%N,%F',integer_verification=dict(exact_diagnostic_terms=checks.get(n,0),not_all_index_proof=True,independent_enumeration=False),uniqueness_status='deferred',admissible_function_class=None,literature_status='unresolved',exact_publication_evidence=None,search_scope='Pinned OEIS entry definitions, offsets, initial terms, formulas and reference trail only; no external publication contents checked in this breadth-first cohort.',provisional_research_interest_score=1 if p else None,score_rationale='Routine catalogue construction; deeper promise separate.' if p else 'Unscored; first-pass failure is not low interest.',investigation_status='failed' if n==5497 else 'provisional',continuation_outcome='continuation_found' if p else 'candidate_formula' if n in candidates else 'source_obsolete' if n==5497 else 'no_continuation_found',rigorous_continuation=bool(p),distinguished_continuation=False,F_i=dict(exact_expression='Substitute z=i in: '+p['formula'],numerical_evaluation='deferred') if p else None,attempted_methods=note,next_test='Literature/selection audit deferred; any paper contribution must exceed routine substitution.' if p else note,novelty='PROVISIONAL; none claimed',journal_viability='not a manuscript candidate',screening_protocol='breadth-first-v1',audit_scope='First pass with shared structural proofs for positives; extensive literature, uniqueness, independent enumeration, numerical Fi deferred.',method_version=2,scoring_policy_version=2,retrieval_provenance=dict(commit=PIN,url=f'https://raw.githubusercontent.com/oeis/oeisdata/{PIN}/seq/{d["a"][:4]}/{d["a"]}.seq',sha256=sha((R/'sources'/f'{d["a"]}.seq').read_bytes())))
 entries.append(dict(oeis=d['a'],review_status='SCREENED',continuation='YES' if p else 'CANDIDATE' if n in candidates else 'NO',literature='UNRESOLVED',F_i=rr['F_i'],screening_protocol='breadth-first-v1',research_record=rr))
counts=dict(first_pass_screens=len(entries),verified_positives=len(P),found=len(P),rigorous=len(P),candidate_formulas_awaiting_proof=sum(n in candidates for n in S),unresolved_screens=sum(n not in P and n not in candidates and n!=5497 for n in S),failed_obsolete_records=int(5497 in S),fully_audited_analyses=0,distinguished=0,pending_source_failures=0,unaudited_literature_and_selection=len(entries),exact_diagnostic_checks=sum(checks.values()),new_manuscript_candidates=0)
ledger=dict(schema_version=2,methodology_version=2,scoring_policy_version=2,screening_protocol='breadth-first-v1',run_date='2026-11-18',entries=entries,new_batch_counts=counts,next_untouched_accession=f'A{hi+1:06}',master_cumulative_totals=None,cohort_note='Do not pool with prior deeper audit yield; historical master/recovery unreconciled; earlier106 gaps including A002560 retained.')
save(D/'ledger.json',ledger);save(D/'deferred-work.json',[dict(oeis=e['oeis'],status=e['research_record']['derivation_proof_status'],next_test=e['research_record']['next_test']) for e in entries]);save(D/'statistics.json',dict(counts=counts,screening_protocol='breadth-first-v1',ratios=dict(found_screened=f'{len(P)}/{len(entries)}',rigorous_screened=f'{len(P)}/{len(entries)}',rigorous_found=f'{len(P)}/{len(P)}',distinguished_screened=f'0/{len(entries)}',distinguished_found=f'0/{len(P)}',fully_audited_screened=f'0/{len(entries)}'),global_coverage='Unknown pending master reconciliation; only this batch counted.'))
(D/'sources').mkdir(exist_ok=True)
for n in S:(D/'sources'/f'A{n:06}.seq').write_bytes((R/'sources'/f'A{n:06}.seq').read_bytes())
save(D/'source-checksums.json',{p.name:sha(p.read_bytes()) for p in sorted((D/'sources').glob('*.seq'))});save(D/'research-candidates.json',dict(new_ranked_leads=[],manuscript_candidates=[],inherited_queue='Preserved; no reranking.'))
pre='supplements/2026-11-18/'+D.name;resume=dict(latest_run_id=D.name,latest_ledger=pre+'/ledger.json',latest_resume_metadata=pre+'/resume.json',next_untouched_supplemental_cursor=f'A{hi+1:06}',ledger_sha256=sha((D/'ledger.json').read_bytes()),unreconciled_master=True,earliest_inherited_pending='A002560',screening_protocol='breadth-first-v1',counts_this_batch=counts)
save(D/'resume.json',resume)
retr=json.loads((R/('retrieval-times-extra.json' if lo==5457 else 'retrieval-times.json')).read_text());tim=dict(retrieval_wall_seconds_for_source_group=retr['wall_seconds'],retrieved_group_size=len(retr['files']),analysis_and_setup_elapsed_seconds=time.time()-inp['started_epoch']-retr['wall_seconds']-verification_seconds,verification_compute_seconds=verification_seconds,measured_until_epoch=time.time(),verification_compute_scope='Exact small indexing diagnostics only; timed together with record building; persistence timing recorded separately after verified commit.');save(D/'timing.json',tim)
rows='\n'.join(f'|{e["oeis"]}|{e["continuation"]}|{e["research_record"]["sequence_identity"].replace("|","/") }|' for e in entries)
(D/'STATUS.md').write_text(f'# Breadth-first screens, 2026-11-18\n\nA{lo:06}–A{hi:06}: {counts}.\n\nAll records provisional for full investigation. Literature and selection not assessed; scores separate from success. No new research lead or manuscript candidate. See [ledger](ledger.json), [statistics](statistics.json), [deferred work](deferred-work.json), [shared proofs](shared-proofs.md), [timing](timing.json).\n\nNext cursor after verified commit: A{hi+1:06}. Earlier106 gaps/earliest A002560 and November7/8/9 reconciliation remain. Current master totals unknown. Library master live read/version guards unavailable; identities unchanged. No public release or schedule change.\n\n|OEIS|Outcome|Identity|\n|---|---|---|\n'+rows+'\n')
print(json.dumps(dict(directory=str(D),counts=counts)))
