from pathlib import Path
import json,hashlib
R=Path(__file__).parent
ledgers=[json.loads(p.read_text()) for p in sorted(R.glob('batch*/ledger.json'))]
entries=[e for l in ledgers for e in l['entries']]
assert len(entries)==150 and len({e['oeis'] for e in entries})==150
assert [e['oeis'] for e in entries]==[f'A{n:06}' for n in range(5357,5507)]
keys=set(k for l in ledgers for k in l['new_batch_counts']);counts={k:sum(l['new_batch_counts'].get(k,0) for l in ledgers) for k in sorted(keys)}
assert counts['first_pass_screens']==counts['verified_positives']+counts['candidate_formulas_awaiting_proof']+counts['unresolved_screens']+counts['failed_obsolete_records']
v=json.loads((R/'verified-checkpoints.json').read_text());rt=[json.loads((R/p).read_text()) for p in ['retrieval-times.json','retrieval-times-extra.json']];comp=[json.loads(p.read_text())['verification_compute_seconds'] for p in sorted(R.glob('batch*/timing.json'))]
elapsed=v['total_elapsed_through_verified_batches_seconds'];retr=sum(p['wall_seconds'] for p in rt);persist=sum(p['persistence_and_readback_seconds'] for p in v['checkpoints'])
sumry=dict(date='2026-11-18',screening_protocol='breadth-first-v1',methodology_version=2,scoring_policy_version=2,new_counts=counts,scope='Only new150 entries; no master cumulative merge or family-level independence inference.',verified_checkpoints=v['checkpoints'],next_durable_untouched_cursor='A005507',remaining=dict(untouched_suffix_accessions=4494,earlier_inherited_gaps=106,earliest_inherited_pending='A002560',current_master_totals=None,reconciliation='Nov7 recovery and Nov8/9 full records outstanding'),timing=dict(total_wall_through_last_batch_verification_seconds=elapsed,retrieval_seconds_by_unique_source_group=[p['wall_seconds'] for p in rt],diagnostic_verification_compute_seconds=comp,persistence_and_readback_seconds=persist,analysis_setup_reporting_residual_wall_seconds=elapsed-retr-persist-sum(comp),analysis_measurement='Residual allocation after timed retrieval, diagnostics and Git publication/readback; retrieval and analysis overlap. Individual batch analysis/setup files contain cumulative windows, not additive per-batch durations. Not a CPU-time measurement.',screens_per_elapsed_minute=150*60/elapsed,comparability='Previous deep20-entry runs have no verified comparable phase timing baseline here. Increased scope does not establish speedup or a population yield difference.'),literature_depth='Pinned OEIS reference trails inspected; publication contents and exact-publication/novelty/uniqueness audits unassessed for all150.',new_manuscript_candidates=[],new_ranked_theorem_leads=[])
(R/'RUN-SUMMARY.json').write_text(json.dumps(sumry,indent=2)+'\n')
(R/'STATUS.md').write_text(f'''# Breadth-first survey, 2026-11-18

Screened **150 new entries, A005357–A005506**, in three verified bounded checkpoints. Protocol breadth-first-v1, methodology2/scoring2. [Run summary](RUN-SUMMARY.json) contains verified commit identities and measured timing.

|Outcome|New entries|
|---|---:|
|Verified continuations / screened|{counts['found']}/150|
|Rigorous continuations / screened|{counts['rigorous']}/150|
|Rigorous continuations / found|{counts['rigorous']}/{counts['found']}|
|Candidates awaiting proof/normalization|{counts['candidate_formulas_awaiting_proof']}|
|Bounded unresolved screens|{counts['unresolved_screens']}|
|Failed obsolete source records|{counts['failed_obsolete_records']}|
|Fully audited / screened|0/150|
|Distinguished / screened; / found|0/150; 0/{counts['found']}|
|Pending source failures within this run|0|
|Unassessed literature/uniqueness investigations|150|

All verified positives have shared structural all-index arguments, domains/branches and exceptional-term checks; none is fully audited for literature/selection. {counts['exact_diagnostic_checks']} exact small diagnostics check indexing, not proof. No new manuscript candidate or ranked theorem lead. Existing specialist queues preserved. Screening contribution150/10000 and fully audited contribution0/10000 are new-cohort contributions only, not current master coverage.

- [A005357–A005406 ledger](batch01-A005357-A005406/ledger.json) and [table](batch01-A005357-A005406/STATUS.md)
- [A005407–A005456 ledger](batch02-A005407-A005456/ledger.json) and [table](batch02-A005407-A005456/STATUS.md)
- [A005457–A005506 ledger](batch03-A005457-A005506/ledger.json) and [table](batch03-A005457-A005506/STATUS.md)

Routine handlers cover Gamma/parity, Hoggatt hypergeometric sums, composed Binet seeds, a source pronic-indicator formula, normal/Poisson moments, fixed-defect Stirling polynomials and q-products. Candidate tails of A005409/A005431/A005436 and unresolved A005416 retain initial-term mismatches; old refuted GFs are not counted. A005497 is explicitly obsolete, not an impossibility theorem.

Next durable cursor: **A005507**. Untouched suffix4494, earlier106 inherited gaps including A002560, prior audits, and Nov7/8/9 full-record reconciliation remain. Current master totals unknown. Library live master/schema read/version guards unavailable; original identities unchanged. No public release, submission, messages or schedule changes.
''')
pre='supplements/2026-11-18/'
files=[R/'RUN-SUMMARY.json',R/'STATUS.md',R/'summarize.py',R/'verified-checkpoints.json']
e=[dict(path=pre+p.name,mode='100644',type='blob',content=p.read_text()) for p in files]
def blob(t):
 b=t.encode();return hashlib.sha1(b'blob '+str(len(b)).encode()+b'\0'+b).hexdigest()
(R/'summary-bundle.json').write_text(json.dumps(dict(tree_elements=e,expected_blobs={p['path']:blob(p['content']) for p in e}),ensure_ascii=False))
print(json.dumps(counts));print(json.dumps(sumry['timing']))
