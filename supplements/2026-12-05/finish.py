from pathlib import Path
import json,hashlib,time,shutil
import sympy as S
R=Path(__file__).parent;D=R/'summary';D.mkdir(exist_ok=True);t=time.perf_counter()
def save(p,v):p.write_text(json.dumps(v,indent=2,ensure_ascii=False)+'\n')
def sha(b):return hashlib.sha256(b).hexdigest()
def blob(b):return hashlib.sha1(b'blob '+str(len(b)).encode()+b'\0'+b).hexdigest()
initial=json.load(open(R/'initial-resume.json'));batches=sorted(R.glob('batch*/ledger.json'));ledgers=[json.load(open(p)) for p in batches];entries=[e for l in ledgers for e in l['entries']];ids=[e['oeis'] for e in entries];assert len(ids)==len(set(ids))==171
allowed=set(initial['pending_definition_gaps_inherited_and_new'])|set(initial['historical_gap_backfill_pending']);assert set(ids)<=allowed
counts={k:sum(l['counts'][k] for l in ledgers) for k in ledgers[0]['counts']};assert counts['candidates']==158 and counts['bounded_unresolved']==13
P=json.load(open(batches[-1].parent/'resume.json'));assert P['counts_this_run']==counts
assert set(P['pending_definition_gaps_inherited_and_new'])==set(initial['pending_definition_gaps_inherited_and_new'])-set(ids)
assert set(P['historical_gap_backfill_pending'])==set(initial['historical_gap_backfill_pending'])-set(ids)
assert len(P['pending_definition_gaps_inherited_and_new'])==288 and len(P['historical_gap_backfill_pending'])==83
assert P['next_untouched_supplemental_cursor'] is None and P['untouched_frame_exhausted'] and P['next_pending_accession']=='A002560'
for e in entries:
 a=e['oeis'];rr=e['research_record'];b=(R/'sources'/f'{a}.seq').read_bytes();assert sha(b)==rr['retrieval_provenance']['sha256'];raw=b.decode();off=next(l[11:] for l in raw.splitlines() if l.startswith('%O '));assert rr['actual_offset']==off
 assert rr['screening_protocol']=='breadth-first-v1' and rr['F_i'] is None and not rr['rigorous_continuation'] and rr['literature_status']=='unresolved'
x=S.symbols('x');coord=json.load(open(R/'coord-evidence.json'))
def poly(a):return S.Poly(sum(c*x**i for i,c in enumerate(a)),x)
for z in coord['entries']:
 N,Q,q,r=[poly(z[k]) for k in ['numerator','denominator','polynomial_quotient','proper_remainder']];assert N==q*Q+r and r.degree()<Q.degree() and not q.is_zero and z['match'] and z['full_identity_in_java']
assert len(coord['entries'])==151
# Fresh source manifests pin every reused official export to a checked committed Git blob.
manifest=json.load(open(R/'source-manifest-all.json'))+json.load(open(R/'historical-source-manifest.json'))
for z in manifest:assert blob((R/'sources'/f"{z['oeis']}.seq").read_bytes())==z['source']['sha']
# Every Java fetch has immutable provenance; retain distinct files not yet in this run's batch trees.
java_man={};retrievals=[]
for fn in ['java-retrieval.json','java-other-retrieval.json','java-parent-retrieval.json','java-more-retrieval.json','java-small-retrieval.json']:
 j=json.load(open(R/fn));retrievals.append(dict(path=fn,wall_seconds=j['wall_seconds'],attempts=len(j['files']),failed=sum(z['status']!='retrieved' for z in j['files'])))
 for z in j['files']:
  if z['status']=='retrieved':assert sha((R/'java'/f"{z['name']}.java").read_bytes())==z['sha256'];java_man[z['name']]=dict(z,commit=j['commit'])
committed_java={p.name for b in batches for p in (b.parent/'java').glob('*.java')};(D/'java').mkdir(exist_ok=True)
for a in java_man:
 if a+'.java' not in committed_java:shutil.copyfile(R/'java'/f'{a}.java',D/'java'/f'{a}.java');java_man[a]['saved_path']='supplements/2026-12-05/summary/java/'+a+'.java'
 else:java_man[a]['saved_path']='supplements/2026-12-05/'+next(str(p.relative_to(R)) for b in batches for p in (b.parent/'java').glob(a+'.java'))
assert len(java_man)==203
save(D/'implementation-source-manifest.json',java_man)
# Retrieval/definition failures remain pending, never become screened negatives.
selected=json.load(open(R/'other-selected.json'))+json.load(open(R/'more-selected.json'));assert len(selected)==82
all_attempts={z['name']:z for fn in ['java-other-retrieval.json','java-more-retrieval.json'] for z in json.load(open(R/fn))['files'] if z['name'].startswith('A')}
pending_attempts=[]
notes={
'A002560':'Pinned implementation404; original term definition still missing.',
'A002876':'Conjectural class explicitly doubts isomorphism test/general generation beyond n8; primary weighted-space convention unresolved.',
'A002877':'Inverse Euler transform depends on unresolved A002876 weighted-space definition and conjectural enumeration.',
'A002904':'Implementation limits strict Roman dictionary to k<5000; infinite spelling/large-n numeral convention not established.',
'A002936':'Class implements UnimplementedSequence and returns null; commented partial code does not resolve definition.',
'A002963':'Roman helper/large-n numeral convention not inspected; stroke weights alone do not establish entire sequence definition.',
'A002964':'Depends on unresolved Roman convention and first-occurrence/minimum behavior.',
'A002987':'Source inequality excludes k1 whereas implementation includes it, and minimum-positive vs least-nonnegative representative is not specified in title. Keep pending exact convention.',
'A003078':'Danish language helper conventions not inspected; code title alone is insufficient.',
'A003097':'Cycle-index implementation depends on unresolved critical-topology definition; no primary equivalence proof read.',
'A006264':'Implementation alpha branches explicitly only cover machine-long range, not a full all-index diagonal definition.',
'A006312':'Implementation flags discriminant-square ambiguity and treats p3 separately; primary period-polynomial convention unresolved.',
'A006329':'Auxiliary preorder chain still depends on A050447 and primary compatible-order convention, not recovered in full.',
'A006544':'Euler/cycle-index forest transform precise only conditional on undefined stable-tree series A003426; fetched parent reduces to A002988 without defining stability.',
'A006576':'Implementation explicitly states primitive is not exactly understood and its filter only matches known terms; not accepted as full definition.',
'A006642':'Title literal n7 gives discriminant-27, but code filters discriminants before ordinal indexing. Need field/fundamental-discriminant and ordinal convention; not mark screened.',
'A006685':'A002198 parent delegates to uninspected A002197.nextQ; normalized denominator-of-rational coefficient definition still unresolved.',
'A006692':'Input3 and factorial division supplied, but connectedness/action/equivalence convention delegated to uninspected A027834.',
'A006719':'Alias plus1 delegates to Hamilton-number A000905 without recovering its defining rule.'}
for a in selected:
 z=all_attempts[a]
 if a in ids:continue
 reason=notes.get(a,'Pinned class404; precise published definition/site/statistic still unavailable.' if z['status']!='retrieved' else 'Implementation dependency/precise mathematical convention not completely recovered; no screen counted.')
 pending_attempts.append(dict(oeis=a,status='PENDING',retrieval=z,reason=reason,next_test='Recover the exact primary definition or complete the explicitly named implementation dependency before screening.'))
assert len(pending_attempts)==65
save(D/'pending-definition-attempts.json',dict(attempted82=True,actual_new_screens_in_this_subset=17,pending65=pending_attempts,implementation_404_count=sum(z['status']!='retrieved' for z in all_attempts.values()),official_accession_retrieval_failures=0,not_no_results=True))
receipts=json.load(open(R/'verified-checkpoints.json'));assert len(receipts)==len(batches)
verification=dict(actual_new_screen_ids=ids,unique_first_pass_screens=len(ids),new_supplemental_screens=sum(a in initial['pending_definition_gaps_inherited_and_new'] for a in ids),new_historical_screens=[a for a in ids if a in initial['historical_gap_backfill_pending']],source_sha256_and_actual_offsets_verified=True,fresh_committed_official_source_blob_checks=len(manifest),unique_java_sha256_checks=len(java_man),exact_GF_division_identities=151,exact_small_indexing_comparisons=counts['exact_small_diagnostic_comparisons'],samples_are_not_proofs=True,independent_enumeration=False,all_prior_pending_preserved_except_verified_new_screen_ids=True,local_verification_seconds=time.perf_counter()-t)
save(D/'verification.json',verification)
summary=dict(run_date='2026-12-05',screening_protocol='breadth-first-v1',methodology_version=2,scoring_policy_version=2,cohort='New first-pass screens of prior pending gaps; separate from older deeper reviews',counts=counts,first_pass_new=171,candidates_awaiting_proof_or_normalization=158,bounded_unresolved=13,verified_positives=0,fully_audited=0,distinguished=0,new_ranked_or_manuscript_leads=0,source_retrieval_failures=0,implementation_class_404=45,unique_implementation_sources_retained=203,source_scope='171 complete official pinned exports retained in batch trees; all reused cache exports checked against fresh committed Git blob hashes; primary publication contents not read this run. 151 exact rational GF divisions and 2263 small indexing comparisons are diagnostics, not all-index graph/statistic proofs or independent enumeration.',literature_selection_audits_outstanding=171,proportions=dict(found_screened='0/171',rigorous_screened='0/171',rigorous_found='0/0 undefined',distinguished_screened='0/171',distinguished_found='0/0 undefined',fully_audited_screened='0/171'),remaining=dict(supplemental_definition_gaps=288,historical_definition_gaps_separate=83,earliest_pending='A002560',untouched_frame_exhausted=True,next_untouched_cursor=None,frame_end='A010000',screened_10000_milestone=False,master_aggregate_counts=None,old_specialist_audits_and_Nov7_8_9_reconciliation='remain'),checkpoints=[dict(path='supplements/2026-12-05/'+p.parent.name,**rr) for p,rr in zip(batches,receipts)],timing=dict(cache_validation=json.load(open(R/'cache-validation.json'))['wall_seconds'],java_retrieval_windows=retrievals,coord_parser_and_division_seconds=coord['seconds'],batch_local_timings=[json.load(open(p.parent/'timing.json')) for p in batches],local_verification_seconds=verification['local_verification_seconds'],model_reasoning_seconds=None,primary_web_seconds=None,elapsed_before_summary_build_seconds=time.time()-json.load(open(R/'inputs.json'))['start_epoch_ms']/1000,retrieval_overlaps_analysis_and_persistence=True,old20_entry_comparable_baseline=None,scope='Wall windows are observed phase windows, not additive attribution. Active model reasoning uninstrumented; no invented residual or population yield comparison. Summary publication/readback measured separately in final receipt.'),material_limitations=['All coefficient-index literature and uniqueness audits unassessed; OEIS reference trails/selected pinned implementation only.','151 coordination formulas have nonzero polynomial quotients; required finite prefixes and graph-to-GF theorems remain deferred, no arbitrary patch or full Fi.','Lonsdaleite exact periodic graph supplied, but shells are not walk counts and model-to-source correspondence not audited.','A006270 tail fails origin; A006272 conditional cubic formula still needs primary denominator identity.','45 missing implementation classes retain pending rows; no official accession-source failure.','Known prior shared Irvine PDF403 not retried; primary graph construction remains deferred.','No approved live Library master/schema version guards; original identities unchanged. No public release, messages, schedule or fitting changes.'])
summary['timing']['through_last_checkpoint_verification_screens_per_minute']=171/receipts[-1]['elapsed_seconds']*60;summary['timing']['throughput_scope']='171 first-pass screens divided by observed wall through last checkpoint verification; includes retrieval, analysis, orchestration and persistence, not pure mathematical reasoning.';save(D/'RUN-SUMMARY.json',summary)
P['latest_run_id']='2026-12-05-summary';P['latest_resume_metadata']='supplements/2026-12-05/resume.json';P['run_summary']='supplements/2026-12-05/RUN-SUMMARY.json';P['newly_screened_prior_pending']=ids;P['actual_screen_count_this_run']=171;P['pending_definition_attempts']='supplements/2026-12-05/pending-definition-attempts.json';P['next_coordination_definition_recovery']=None;P['next_definition_recovery_action']='Recover primary definitions/complete implementation dependencies listed in pending-definition-attempts.json; earliest historical pending A002560; no A010001 screening.';save(D/'resume.json',P)
(D/'STATUS.md').write_text('# Breadth-first pending-gap backfill — December 5, 2026\n\n171 new first-pass screens:169 supplemental gaps and2 historical gaps (A002608,A002842).158 candidates awaiting proof/normalization;13 bounded unresolved;0 verified positives,0 fully audited analyses,0 distinguished continuations,0 new ranked/manuscript leads. Every literature/selection audit remains unassessed; unresolved is not nonexistence.\n\n151 coordination candidates retain exact GF polynomial quotients and missing graph-to-GF proofs. No full Fi or arbitrary finite correction. Other checks recovered actual shifts, nonlinear orbit definitions, exceptions and ambiguity.2263 exact small indexing comparisons and151 division identities are diagnostics, not all-index proofs or independent enumeration.\n\n|Coverage/output|This run|\n|---|---:|\n|New screens|171|\n|Candidates|158|\n|Bounded unresolved|13|\n|Verified/rigorous positives|0|\n|Fully audited/distinguished|0|\n|Remaining supplemental definition gaps|288|\n|Remaining historical gaps, separately|83|\n|Official accession source failures|0|\n|Implementation classes404, still pending|45|\n\nEarliest pending A002560. Untouched frame exhausted through A010000; cursor null. This is not the10000-screened milestone. Current master aggregate totals unknown; old specialist/proof/selection queues and Nov7/8/9 full-record reconciliation remain.\n\nLatest ledger: `'+P['latest_ledger']+'`. Exact batch commit receipts in verified-checkpoints.json. All publication uses expected-head checking, no force, complete changed-blob verification, unrelated-blob preservation, and exact ledger/resume readback. No Library master replacement, public release, submission, messages, fitting edits or schedule change.\n')
# Compact summary at date root; preserve sources by manifest or only newly materialized Java blobs.
for fn in ['finish.py','verified-checkpoints.json','initial-resume.json','source-manifest-all.json','historical-source-manifest.json','cache-validation.json','java-retrieval.json','java-other-retrieval.json','java-parent-retrieval.json','java-more-retrieval.json','java-small-retrieval.json','fetch-coord.py','other-selected.json','more-selected.json','parents-selected.json','small-selected.json']:
 shutil.copyfile(R/fn,D/fn)
elems=[dict(path='supplements/2026-12-05/'+str(f.relative_to(D)),mode='100644',type='blob',content=f.read_text()) for f in D.rglob('*') if f.is_file()]
# Summary Java sources are stored at date root/java, align manifest paths accordingly.
for a,z in java_man.items():z['saved_path']=z['saved_path'].replace('/summary/java/','/java/')
save(D/'implementation-source-manifest.json',java_man)
elems=[dict(path='supplements/2026-12-05/'+str(f.relative_to(D)),mode='100644',type='blob',content=f.read_text()) for f in D.rglob('*') if f.is_file()];elems.append(dict(path='supplements/resume.json',mode='100644',type='blob',content=(D/'resume.json').read_text()));save(R/'summary-bundle.json',dict(tree_elements=elems,expected_blobs={e['path']:blob(e['content'].encode()) for e in elems}));print(dict(counts=counts,summary_blobs=len(elems),verification_seconds=verification['local_verification_seconds'],remaining_supplemental=288,historical_separate=83,uncommitted_java_summary=len(list((D/'java').glob('*.java')))))
