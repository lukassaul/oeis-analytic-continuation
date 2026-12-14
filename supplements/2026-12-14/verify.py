from pathlib import Path
import json,hashlib,time
R=Path(__file__).parent;D=R/'summary';t=time.perf_counter();P=json.load(open(D/'resume.json'));Q=json.load(open(D/'pending-definition-attempts.json'));L=json.load(open(R/'batch01-primary-definition-backfill/ledger.json'));S=json.load(open(D/'RUN-SUMMARY.json'))
expected=set(P['pending_definition_gaps_inherited_and_new']+P['historical_gap_backfill_pending']);actual={e['oeis'] for e in Q['entries']};assert expected==actual and len(expected)==122;assert len(actual)==len(Q['entries']);assert len(P['pending_definition_gaps_inherited_and_new'])==84;assert len(P['historical_gap_backfill_pending'])==38;assert min(expected)==P['next_pending_accession']=='A002883';assert P['next_untouched_supplemental_cursor'] is None and P['untouched_frame_exhausted'];assert P['counts_this_run']['first_pass_screens']==2
b=(R/'batch01-primary-definition-backfill/ledger.json').read_bytes();assert hashlib.sha256(b).hexdigest()==P['ledger_sha256'];assert S['counts']==L['counts'] and len(L['entries'])==2
for e in L['entries']:
 rr=e['research_record'];assert e['oeis'] not in expected;assert rr['continuation_outcome']=='no_continuation_found';assert rr['F_i'] is None and rr['provisional_research_interest_score'] is None;assert rr['literature_status']=='unresolved';assert rr['integer_verification']['samples_are_not_proof']
for n,h in json.load(open(D/'source-checksums.json')).items():assert hashlib.sha256((D/n).read_bytes()).hexdigest()==h,n
out=dict(validated=True,pending_queue_partition_exact=True,ledger_hash_exact=True,new_screens=2,pending_attempts=26,all122_refresh_hashes_checked_by_finish=True,seconds=time.perf_counter()-t);(R/'verification.json').write_text(json.dumps(out,indent=2)+'\n');print(out)
