from pathlib import Path
import json,hashlib,time,sys,re
from math import comb,factorial
from fractions import Fraction as Q
import sympy as sp
R=Path(__file__).parent;lo,hi=map(int,sys.argv[1:3]);D=R/f'batch{1+(lo-5732)//50:02}-A{lo:06}-A{hi:06}';D.mkdir(exist_ok=True);PIN='22f61a38082e35fa4d80f1b8c92d0874238bd522';notes=json.loads((R/'notes.json').read_text());inp=json.loads((R/'inputs.json').read_text())
def save(p,o):p.write_text(json.dumps(o,indent=2,ensure_ascii=False)+'\n')
def sha(b):return hashlib.sha256(b).hexdigest()
def parse(n):
 a=f'A{n:06}';ls=(R/'sources'/f'{a}.seq').read_text().splitlines();f=lambda k:'\n'.join(l[11:] for l in ls if l.startswith('%'+k+' '));return dict(a=a,name=f('N'),offset=f('O'),start=int(f('O').split(',')[0]),F=f('F'),refs=f('D')+'\n'+f('H'),comments=f('C'),terms=[int(v) for l in ls if l[:2] in ['%S','%T','%U'] for v in l[11:].split(',') if v])
verification_started=time.time();S={n:parse(n) for n in range(lo,hi+1)};P={};checks={};candidates={5768,5773,5775,5777};failed={5734,5780,5781};x=sp.Symbol('x')
def positive(n,formula,domain,proof,kind):
 if n in S:P[n]=dict(formula=formula,domain=domain,proof_template=proof,mathematical_class=kind)
def ck(n,v):
 v=list(v);assert v==S[n]['terms'][:len(v)],(n,v,S[n]['terms'][:len(v)]);checks[n]=len(v)
positive(5732,'binom(z+3,6)+binom(z+1,5)+binom(z,5), fixed-lower binomials evaluated as falling-factorial polynomials','Entire C; finite polynomial; requiredn>=3.','polynomial','Fixed binomial polynomial')
Hs={5744:'x*(1+x-x^2)/((1-x)^4*(1+x))',5745:'-(x^8-x^7-x^6-2*x^5+2*x^4+x^3-3*x^2-2*x-1)/((x^3-1)^2*(x^2-1)^2*(x-1)^4)',5770:'(1-3*x+2*x^2+x^3)/((1-3*x+x^2)^2*(1-6*x+8*x^2))'}
if 5746 in S:
 f=S[5746]['F'].split('G.f.: ')[1].split(' - Corrected')[0].strip().rstrip('.');Hs[5746]=str(sp.cancel(sp.sympify(f.replace('^','**'))/x))
for n,H in Hs.items():
 if n in S:
  shift=0 if n==5744 else S[n]['start'];h=sp.cancel(sp.sympify(H.replace('^','**')));a,b=sp.fraction(h);assert sp.degree(a,x)<sp.degree(b,x) and b.subs(x,0)!=0
  positive(n,f'R_H(z-{shift}), H(x)={H}; R_H defined by exact partial fractions in shared-proofs.md#rational','Entire C; fixed reciprocal-root logs Arg(-pi,pi], repeated-pole polynomials retained.','rational','Proper rational coefficient transform')
  ck(n,[int(sp.series(h,x,0,5).removeO().expand().coeff(x,k)) for k in range(5)])
H69='(2-20*x+75*x^2-127*x^3+95*x^4-27*x^5+4*x^6)/((1-4*x)^2*(1-2*x)*(1-3*x+x^2)^2)'
positive(5769,'R_H(z-4)-2*exp((z-4)*log(4))*Gamma(z-5/2)/(Gamma(3/2)*Gamma(z-3)), H(x)='+H69,'Meromorphic C, holomorphic off{5/2-m:m>=0 integer}; domain includesi and every actualn>=6. log4 real; reciprocalGamma entire; R_H uses fixed Arg(-pi,pi].','rational-gamma','Algebraic GF / rational plus Gamma coefficients')
positive(5774,'Integral_0^pi (cos(theta)+cos(2*theta))*exp(z*Log(1+2*cos(theta))) dtheta/pi','Holomorphic Re z>-1; positive real log and upper negative log, integrable simple zero at2pi/3.','fourier','Signed compact Fourier moment')
for n in S:
 if n==5732:ck(n,[sum(comb(k+a,b) if k+a>=b else 0 for a,b in[(3,6),(1,5),(0,5)]) for k in range(3,8)])
 if n==5769:
  h=sp.sympify(H69.replace('^','**'));ck(n,[int((sp.series(h,x,0,7).removeO().expand()).coeff(x,k-4))-2*4**(k-4)*sp.rf(sp.Rational(3,2),k-4)/factorial(k-4) for k in range(6,11)])
 if n==5774:
  # Fourier coefficient at frequencies1 and2 of(1+x+x^-1)^n.
  ck(n,[sum(comb(k,j)*comb(k-j,(k-j-1)//2) for j in range(k+1) if k-j>=1 and (k-j-1)%2==0)+sum(comb(k,j)*comb(k-j,(k-j-2)//2) for j in range(k+1) if k-j>=2 and (k-j-2)%2==0) for k in range(5)])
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
 rr=dict(oeis_identifier=d['a'],sequence_identity=d['name'],mathematical_class=p['mathematical_class'] if p else d['name'],actual_offset=d['offset'],exceptional_term_handling=dict(first_terms=d['terms'][:8],first_actual_index=d['start'],scope=note),explicit_continuation_formula=p['formula'] if p else None,candidate_formula_or_mechanism=(d['F']+'; '+note) if n in candidates else None,analytic_domain_and_branches=p['domain'] if p else None,derivation_proof_status='structural_all_index_verified' if p else 'candidate_proof_deferred' if n in candidates else 'source_obsolete' if n in failed else 'no_continuation_found_in_bounded_scope',derivation=note,proof_references=['shared-proofs.md#'+p['proof_template']] if p else [],integer_identity_source=f'sources/{d["a"]}.seq:%N,%F',integer_verification=dict(exact_diagnostic_terms=checks.get(n,0),not_all_index_proof=True,independent_enumeration=False),uniqueness_status='deferred',admissible_function_class=None,literature_status='unresolved',exact_publication_evidence=None,search_scope='Pinned OEIS entry definitions, offsets, initial terms, formulas and reference trail only; no external publication contents checked in this breadth-first cohort.',provisional_research_interest_score=1 if p else None,score_rationale='Routine catalogue construction; deeper promise separate.' if p else 'Unscored; first-pass failure is not low interest.',investigation_status='failed' if n in failed else 'provisional',continuation_outcome='continuation_found' if p else 'candidate_formula' if n in candidates else 'source_obsolete' if n in failed else 'no_continuation_found',rigorous_continuation=bool(p),distinguished_continuation=False,F_i=dict(exact_expression='Substitute z=i in: '+p['formula'],numerical_evaluation='deferred') if p else None,attempted_methods=note,next_test='Literature/selection audit deferred; any paper contribution must exceed routine substitution.' if p else note,novelty='PROVISIONAL; none claimed',journal_viability='not a manuscript candidate',screening_protocol='breadth-first-v1',audit_scope='First pass with shared structural proofs for positives; extensive literature, uniqueness, independent enumeration, numerical Fi deferred.',method_version=2,scoring_policy_version=2,retrieval_provenance=dict(commit=PIN,url=f'https://raw.githubusercontent.com/oeis/oeisdata/{PIN}/seq/{d["a"][:4]}/{d["a"]}.seq',sha256=sha((R/'sources'/f'{d["a"]}.seq').read_bytes())))
 entries.append(dict(oeis=d['a'],review_status='SCREENED',continuation='YES' if p else 'CANDIDATE' if n in candidates else 'NO',literature='UNRESOLVED',F_i=rr['F_i'],screening_protocol='breadth-first-v1',research_record=rr))
counts=dict(first_pass_screens=len(entries),verified_positives=len(P),found=len(P),rigorous=len(P),candidate_formulas_awaiting_proof=sum(n in candidates for n in S),unresolved_screens=sum(n not in P and n not in candidates and n not in failed for n in S),failed_obsolete_records=sum(n in failed for n in S),fully_audited_analyses=0,distinguished=0,pending_source_failures=0,unaudited_literature_and_selection=len(entries),exact_diagnostic_checks=sum(checks.values()),new_manuscript_candidates=0)
ledger=dict(schema_version=2,methodology_version=2,scoring_policy_version=2,screening_protocol='breadth-first-v1',run_date='2026-11-20',entries=entries,new_batch_counts=counts,next_untouched_accession=f'A{hi+1:06}',master_cumulative_totals=None,cohort_note='Do not pool with prior deeper audit yield; historical master/recovery unreconciled; earlier106 gaps including A002560 retained.')
save(D/'ledger.json',ledger);save(D/'deferred-work.json',[dict(oeis=e['oeis'],status=e['research_record']['derivation_proof_status'],next_test=e['research_record']['next_test']) for e in entries]);save(D/'statistics.json',dict(counts=counts,screening_protocol='breadth-first-v1',ratios=dict(found_screened=f'{len(P)}/{len(entries)}',rigorous_screened=f'{len(P)}/{len(entries)}',rigorous_found=f'{len(P)}/{len(P)}',distinguished_screened=f'0/{len(entries)}',distinguished_found=f'0/{len(P)}',fully_audited_screened=f'0/{len(entries)}'),global_coverage='Unknown pending master reconciliation; only this batch counted.'))
(D/'sources').mkdir(exist_ok=True)
for n in S:(D/'sources'/f'A{n:06}.seq').write_bytes((R/'sources'/f'A{n:06}.seq').read_bytes())
save(D/'source-checksums.json',{p.name:sha(p.read_bytes()) for p in sorted((D/'sources').glob('*.seq'))});save(D/'research-candidates.json',dict(new_ranked_leads=[],manuscript_candidates=[],inherited_queue='Preserved; no reranking.'))
pre='supplements/2026-11-20/'+D.name;resume=dict(latest_run_id=D.name,latest_ledger=pre+'/ledger.json',latest_resume_metadata=pre+'/resume.json',next_untouched_supplemental_cursor=f'A{hi+1:06}',ledger_sha256=sha((D/'ledger.json').read_bytes()),unreconciled_master=True,earliest_inherited_pending='A002560',screening_protocol='breadth-first-v1',counts_this_batch=counts)
save(D/'resume.json',resume)
retr=json.loads((R/'retrieval-times.json').read_text());save(D/'timing.json',dict(retrieval_wall_seconds_for_source_group=retr['wall_seconds'],source_group_size=len(retr['files']),verification_compute_seconds=verification_seconds,elapsed_since_run_start_seconds=time.time()-inp['started_epoch'],phase_scope='Retrieval overlaps analysis and setup; persistence separately timed in verified run summary.'))
rows='\n'.join(f'|{e["oeis"]}|{e["continuation"]}|{e["research_record"]["sequence_identity"].replace("|","/") }|' for e in entries)
(D/'STATUS.md').write_text(f'# Breadth-first screens, 2026-11-20\n\nA{lo:06}–A{hi:06}: {counts}.\n\nAll records provisional for full investigation. Literature and selection not assessed; scores separate from success. No new research lead or manuscript candidate. See [ledger](ledger.json), [statistics](statistics.json), [deferred work](deferred-work.json), [shared proofs](shared-proofs.md), [timing](timing.json).\n\nNext cursor after verified commit: A{hi+1:06}. Earlier106 gaps/earliest A002560 and November7/8/9 reconciliation remain. Current master totals unknown. Library master live read/version guards unavailable; identities unchanged. No public release or schedule change.\n\n|OEIS|Outcome|Identity|\n|---|---|---|\n'+rows+'\n')
print(json.dumps(dict(directory=str(D),counts=counts)))

