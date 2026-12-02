from pathlib import Path
import json,hashlib,math,time,sys,shutil
import sympy as s
R=Path(__file__).parent;inp=json.load(open(R/'inputs.json'));PIN='22f61a38082e35fa4d80f1b8c92d0874238bd522';lo,hi=map(int,sys.argv[1:]);D=R/f'batch{1+(lo-9157)//50:02}-A{lo:06}-A{hi:06}';D.mkdir(exist_ok=True)
sha=lambda b:hashlib.sha256(b).hexdigest()
def save(p,v):p.write_text(json.dumps(v,indent=2,ensure_ascii=False)+'\n')
notes=json.load(open(R/'notes.json'));P={};pending=set(json.load(open(R/'pending.json')));candidates=set(json.load(open(R/'candidates.json')));failed=set();t0=time.time();checks={}
def add(n,f,dom,proof):P[n]=dict(formula=f,domain=dom,proof=proof)
# Further handlers loaded after definitions, only current S determines counted positives.
if (R/'extra.py').exists():exec((R/'extra.py').read_text())
checks.update(json.load(open(R/'diagnostic-counts.json'))) if (R/'diagnostic-counts.json').exists() else None
checks={int(k):v for k,v in checks.items()}
entries=[];pend=[]
for n in range(lo,hi+1):
 a=f'A{n:06}';path=R/'sources'/f'{a}.seq'
 if not path.exists():pend.append(dict(oeis=a,review_status='PENDING',reason='Source retrieval failed'));continue
 raw=path.read_text();fields={}
 for l in raw.splitlines():
  if len(l)>11:fields.setdefault(l[1],[]).append(l[11:])
 name=' '.join(fields.get('N',[]));offset=fields['O'][0];start=int(offset.split(',')[0]);terms=[int(x) for x in ','.join(sum((fields.get(k,[]) for k in 'STU'),[])).split(',') if x.strip()]
 provenance=dict(commit=PIN,url=f'https://raw.githubusercontent.com/oeis/oeisdata/{PIN}/seq/{a[:4]}/{a}.seq',sha256=sha(path.read_bytes()))
 if n in pending:
  pend.append(dict(oeis=a,review_status='PENDING',sequence_identity=name,actual_offset=offset,first_terms=terms[:8],reason=notes[str(n)],investigation_status='pending',research_interest_score=None,retrieval_provenance=provenance));continue
 note=notes[str(n)];p=P.get(n);status='structural_all_index_verified' if p else 'candidate_proof_deferred' if n in candidates else 'source_obsolete' if n in failed else 'no_continuation_found_in_bounded_scope'
 rr=dict(oeis_identifier=a,sequence_identity=name,mathematical_class=p['proof'] if p else name,actual_offset=offset,exceptional_term_handling=dict(first_actual_index=start,first_terms=terms[:8],scope=note),explicit_continuation_formula=p['formula'] if p else None,analytic_domain_and_branches=p['domain'] if p else None,derivation_proof_status=status,derivation=note,proof_references=['shared-proofs.md#'+p['proof']] if p else [],integer_verification=dict(exact_diagnostic_terms=checks.get(n,0),independent_enumeration=False,samples_are_not_proof=True),integer_identity_source=f'sources/{a}.seq:%N,%F',uniqueness_status='deferred',admissible_function_class=None,literature_status='unresolved',exact_publication_evidence=None,search_scope='Pinned OEIS definitions, actual offsets, first terms, formulas and reference trails only; primary publication contents and novelty search deferred.',provisional_research_interest_score=1 if p else None,score_rationale='Routine catalogue construction, not a standalone paper.' if p else 'Unscored; difficulty is separate from interest.',investigation_status='failed' if n in failed else 'provisional',continuation_outcome='continuation_found' if p else 'candidate_formula' if n in candidates else 'source_obsolete' if n in failed else 'no_continuation_found',rigorous_continuation=bool(p),distinguished_continuation=False,F_i=dict(exact_expression='F(i) = '+p['formula'].replace('z','i'),numerical_evaluation='deferred') if p else None,candidate_formula_or_mechanism=('\n'.join(fields.get('F',[]))+'; '+note) if n in candidates else None,attempted_methods=note,next_test='Full literature and selection audit; no substantive paper claim.' if p else note,novelty='PROVISIONAL; none claimed',journal_viability='not a manuscript candidate',screening_protocol='breadth-first-v1',audit_scope='Bounded first pass; shared all-index proofs for positives; literature, selection, independent enumeration and high-precision Fi deferred.',method_version=2,scoring_policy_version=2,retrieval_provenance=provenance)
 if n in [8454,8455,8456]:rr['F_i']['exact_expression']={8454:'-1',8455:'-i',8456:'1'}[n]
 if n==6835:rr['search_scope']='Pinned export plus Jensen-Guttmann cond-mat/9509121 sections2/TableV definition match; full coefficient-index publication/novelty audit deferred.'
 entries.append(dict(oeis=a,review_status='SCREENED',continuation='YES' if p else 'CANDIDATE' if n in candidates else 'NO',literature='UNRESOLVED',F_i=rr['F_i'],research_record=rr,screening_protocol='breadth-first-v1'))
counts=dict(first_pass_screens=len(entries),found=sum(e['continuation']=='YES' for e in entries),rigorous=sum(e['continuation']=='YES' for e in entries),candidate_formulas_awaiting_proof=sum(e['continuation']=='CANDIDATE' for e in entries),unresolved_screens=sum(e['research_record']['continuation_outcome']=='no_continuation_found' for e in entries),failed_obsolete_records=sum(e['research_record']['investigation_status']=='failed' for e in entries),fully_audited_analyses=0,distinguished=0,pending_source_failures=len(pend),unaudited_literature_and_selection=len(entries),new_ranked_leads=0,new_manuscript_candidates=0,exact_diagnostic_checks=sum(checks.get(int(e['oeis'][1:]),0) for e in entries))
ledger=dict(schema_version=2,methodology_version=2,scoring_policy_version=2,screening_protocol='breadth-first-v1',run_date='2026-12-02',entries=entries,pending_source_records=pend,new_batch_counts=counts,next_untouched_accession=f'A{hi+1:06}',master_cumulative_totals=None)
save(D/'ledger.json',ledger);save(D/'deferred-work.json',[dict(oeis=e['oeis'],status=e['research_record']['derivation_proof_status'],next_test=e['research_record']['next_test']) for e in entries]);save(D/'research-candidates.json',dict(new_ranked_leads=[],existing_queue='Preserved without reranking',manuscript_candidates=[]))
save(D/'statistics.json',dict(counts=counts,ratios=dict(found_screened=f"{counts['found']}/{len(entries)}",rigorous_screened=f"{counts['rigorous']}/{len(entries)}",rigorous_found=f"{counts['rigorous']}/{counts['found']}",distinguished_screened=f'0/{len(entries)}',distinguished_found=f"0/{counts['found']}",fully_audited_screened=f'0/{len(entries)}'),global_coverage='Unknown until master reconciliation; new cohort separate from older deep reviews.'))
(D/'sources').mkdir(exist_ok=True)
for n in range(lo,hi+1):
 p=R/'sources'/f'A{n:06}.seq'
 if p.exists():shutil.copyfile(p,D/'sources'/p.name)
save(D/'source-checksums.json',{p.name:sha(p.read_bytes()) for p in sorted((D/'sources').glob('*'))})
oldgaps=set(inp['pointer'].get('pending_definition_gaps_inherited_and_new',[]));oldgaps.update(inp.get('new_gaps_verified',[]));oldgaps.update(e['oeis'] for e in pend)
pre='supplements/2026-12-02/'+D.name;resume=dict(latest_run_id=D.name,latest_ledger=pre+'/ledger.json',latest_resume_metadata=pre+'/resume.json',next_untouched_supplemental_cursor=f'A{hi+1:06}',ledger_sha256=sha((D/'ledger.json').read_bytes()),unreconciled_master=True,earliest_inherited_pending='A002560',screening_protocol='breadth-first-v1',counts_this_batch=counts,pending_definition_gaps_inherited_and_new=sorted(oldgaps),pending_definition_gaps_this_run=sorted(set(inp.get('new_gaps_verified',[]))|{e['oeis'] for e in pend}))
resume['source_note_corrections']=inp['pointer']['source_note_corrections'];save(D/'resume.json',resume);save(D/'timing.json',dict(elapsed_since_run_start=time.time()-inp['start_epoch_ms']/1000,verification_and_render_seconds=time.time()-t0,scope='Source retrieval overlaps analysis/setup; publication/readback separately measured.'))
(D/'STATUS.md').write_text('# Breadth-first screens — December2,2026\n\n'+str(counts)+'\n\nNext untouched cursor after verified save: '+f'A{hi+1:06}'+'. Earlier gaps/earliestA002560, Nov7/8/9 reconciliation and older audits remain. Master totals unknown. All screened rows need full literature/selection audit. Pending is not NO; no nonexistence or novelty claim.\n\n|OEIS|Outcome|Identity|\n|---|---|---|\n'+'\n'.join('|'+e['oeis']+'|'+e['continuation']+'|'+e['research_record']['sequence_identity'].replace('|','/')+'|' for e in entries)+'\n\nPending: '+','.join(e['oeis'] for e in pend)+'\n')
for f in ['review.py','extra.py','positives.json','notes.json','pending.json','candidates.json','shared-proofs.md','fetch.py','fetch-next.py','fetch-last.py','retrieval-times.json','retrieval-times-next.json','retrieval-times-last.json','package.py','inspect_entries.py','inputs.json','prepare.py','prepare2.py','prepare3.py','prepare4.py','prepare5.py','prepare6.py','prepare7.py','prepare8.py','prepare9.py','fetch-end.py','retrieval-times-end.json','fetch-more.py','retrieval-times-more.json','verify.py','rational-gfs.json','source-diagnostics.json']:
 if (R/f).exists():shutil.copyfile(R/f,D/f)
print(json.dumps(dict(batch=D.name,counts=counts)))

