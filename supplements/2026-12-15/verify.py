from pathlib import Path
import json,hashlib,time
R=Path(__file__).parent;D=R/'summary';t=time.perf_counter();P=json.load(open(D/'resume.json'));Q=json.load(open(D/'pending-definition-attempts.json'));L=json.load(open(R/'batch01-primary-definition-backfill/ledger.json'));expected=set(P['pending_definition_gaps_inherited_and_new']+P['historical_gap_backfill_pending']);assert len(expected)==120 and {e['oeis'] for e in Q['entries']}==expected;assert len(Q['entries'])==120;assert min(expected)==P['next_pending_accession']=='A002883';assert len(P['pending_definition_gaps_inherited_and_new'])==83 and len(P['historical_gap_backfill_pending'])==37
assert P['next_untouched_supplemental_cursor'] is None and P['counts_this_run']['first_pass_screens']==2;assert hashlib.sha256((R/'batch01-primary-definition-backfill/ledger.json').read_bytes()).hexdigest()==P['ledger_sha256'];assert {e['oeis'] for e in L['entries']}=={'A003322','A008403'}
for e in L['entries']:
 rr=e['research_record'];assert rr['F_i'] is None and rr['provisional_research_interest_score'] is None and rr['literature_status']=='unresolved';assert rr['integer_verification']['samples_are_not_proof'];assert e['oeis'] not in expected
for n,h in json.load(open(D/'source-checksums.json')).items():assert hashlib.sha256((D/n).read_bytes()).hexdigest()==h,n
v=dict(validated=True,new_screens=2,pending_attempts=16,pending_queue_partition_exact=True,ledger_checksum_exact=True,seconds=time.perf_counter()-t);(R/'verification.json').write_text(json.dumps(v,indent=2)+'\n');print(v)
