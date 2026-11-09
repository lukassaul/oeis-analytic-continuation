#!/usr/bin/env python3
"""Create compact, explicitly lossy views of a preserved survey checkpoint."""
import argparse
import collections
import csv
import hashlib
import io
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
FIELDS = ['oeis_id', 'name', 'offset', 'continuation_status', 'rigor_status',
          'investigation_status', 'distinguished_status', 'literature_status',
          'mathematical_class', 'interest_score', 'writeup_candidate']


def serialize(value):
    return json.dumps(value, ensure_ascii=False, indent=2) + '\n'


def build(source):
    raw = source.read_bytes()
    doc = json.loads(raw)
    entries = doc['entries']
    target = doc['progress']['target_entries']
    ids = [e['oeis_id'] for e in entries]
    expected = [f'A{n:06}' for n in range(1, target + 1)]
    if ids != expected:
        raise ValueError('Checkpoint must contain the complete ordered accession frame')
    blob = hashlib.sha1(b'blob ' + str(len(raw)).encode() + b'\0' + raw).hexdigest()
    manifest = json.loads((ROOT / 'data/original-files.json').read_text())
    original = next(x for x in manifest['files'] if x['path'] == 'backup/oeis-10000-checkpoint.json')
    if blob != original['git_blob_sha'] or len(raw) != original['bytes']:
        raise ValueError('Input differs from the pinned source; reconcile provenance before regeneration')
    records = [e['research_record'] for e in entries]
    states = collections.Counter(r['continuation_status'] for r in records)
    allowed = {'pending', 'found', 'no_continuation_found', 'nonexistence_proved'}
    if set(states) - allowed:
        raise ValueError('Unknown continuation status')
    audited = sum(r['rigorous_establishment']['status'] == 'established' for r in records)
    complete = sum(r['investigation_status'] == 'complete' for r in records)
    distinguished = sum(r['distinguished_continuation']['status'] == 'established' for r in records)
    checks = {'target_accessions': target, 'screened_accessions': target - states['pending'],
              'pending_accessions': states['pending'], 'found_continuations': states['found'],
              'no_continuation_found': states['no_continuation_found'],
              'nonexistence_proved_in_defined_restricted_class': states['nonexistence_proved'],
              'rigorously_established_audited': audited, 'complete_audited_records': complete,
              'distinguished_audited': distinguished,
              'rigor_status_unaudited': sum(r['rigorous_establishment']['status'] == 'unknown_requires_audit' for r in records)}
    for key, value in checks.items():
        if doc['survey_statistics'][key] != value:
            raise ValueError(f'Aggregate disagrees with rows: {key}')
    pending = [e['oeis_id'] for e in entries if e['research_record']['continuation_status'] == 'pending']
    screened_ids = [e['oeis_id'] for e in entries if e['research_record']['continuation_status'] != 'pending']
    next_untouched = f'A{int(screened_ids[-1][1:]) + 1:06}' if screened_ids and int(screened_ids[-1][1:]) < target else None
    if pending[0] != doc['progress']['next_accession'] or next_untouched != doc['progress']['next_untouched_accession']:
        raise ValueError('Saved cursors disagree with source records')
    early_gaps = [i for i in pending if next_untouched is None or i < next_untouched]
    summary = {'view': 'historical_checkpoint_summary', 'source_updated_at': doc['survey_statistics']['updated_at'],
               'source_git_blob_sha': blob, 'source_sha256': hashlib.sha256(raw).hexdigest(),
               'source_bytes': len(raw), 'source_commit': manifest['preserved_commit'],
               'not_a_live_master': True, 'statistics': doc['survey_statistics'],
               'earliest_pending': pending[0], 'next_untouched': next_untouched,
               'earlier_pending_count': len(early_gaps), 'earlier_pending_accessions': early_gaps,
               'limitations': ['Lossy navigation index; restore the checkpoint for formulas, proofs, branches, terms and provenance.',
                              'Later recovery HTML is retained separately; later README totals are unverified claims.',
                              'Restricted-class nonexistence is not global nonexistence; pending is not negative.',
                              'Accession-order sample is not representative of OEIS. No novelty or new proof audit is asserted.']}
    out = {'reports/checkpoint-summary.json': serialize(summary),
           'docs/methodology.json': serialize({'methodology': doc['methodology'], 'criteria': doc['criteria'], 'publication_goal': doc['publication_goal']}),
           'data/research-queues.json': serialize({k: doc[k] for k in ['candidate_queue', 'ranked_research_candidates', 'catalogue_audit_queue']})}
    stream = io.StringIO(newline='')
    writer = csv.DictWriter(stream, fieldnames=FIELDS, lineterminator='\n')
    writer.writeheader()
    for e, r in zip(entries, records):
        writer.writerow({'oeis_id': e['oeis_id'], 'name': r['sequence_identity'], 'offset': e.get('offset'),
                         'continuation_status': r['continuation_status'],
                         'rigor_status': r['rigorous_establishment']['status'],
                         'investigation_status': r['investigation_status'],
                         'distinguished_status': r['distinguished_continuation']['status'],
                         'literature_status': r['literature_status'], 'mathematical_class': r['mathematical_class'],
                         'interest_score': r['research_interest']['score'], 'writeup_candidate': r['writeup_candidate']})
    out['data/sequence-index.csv'] = stream.getvalue()
    # Keep human-readable run outcomes; omit embedded source code and repeated evidence.
    keys = ['date', 'action', 'new_reviews', 'new_continuations', 'new_rigorous_continuations',
            'new_distinguished_continuations', 'writeup_candidates', 'next_pending', 'next_untouched',
            'screening_protocol', 'methodology_version']
    out['data/run-summary.jsonl'] = ''.join(json.dumps({k: run[k] for k in keys if k in run}, ensure_ascii=False) + '\n' for run in doc['run_history'])
    rows = [('Screened', checks['screened_accessions']), ('Pending', states['pending']),
            ('Selected continuations', states['found']), ('Audited rigorous', audited),
            ('Positive proof audits pending', checks['rigor_status_unaudited']),
            ('Restricted-class distinguished', distinguished),
            ('Bounded no-continuation-found', states['no_continuation_found']),
            ('Restricted-class nonexistence', states['nonexistence_proved'])]
    out['reports/STATUS.md'] = ('# Checkpoint status\n\nHistorical checkpoint dated ' + summary['source_updated_at'] +
        '. These totals were recomputed from 10,000 rows; they are not a live master or a merge of later recovery claims.\n\n' +
        '| Measure | Count |\n| --- | ---: |\n' + ''.join(f'| {k} | {v:,} |\n' for k, v in rows) +
        f'\nEarliest pending: **{pending[0]}**. Next untouched: **{next_untouched}**. Earlier pending gaps: **{len(early_gaps)}**.\n\n' +
        'The source records no manuscript candidates. Selected, audited, distinguished, and literature status remain separate. ' +
        'A restricted-class obstruction does not exclude arbitrary analytic continuations.\n\n' +
        'The November recovery HTML remains in `backup/`. Claims in `docs/previous-readme.md` refer to missing recovery/supplement archives and cannot be verified from this checkout. ' +
        'No regression to the October checkpoint is implied; reconcile later records before resuming research.\n')
    return out


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('checkpoint', type=Path)
    parser.add_argument('--check', action='store_true', help='Verify generated files without changing them')
    args = parser.parse_args()
    outputs = build(args.checkpoint)
    for name, content in outputs.items():
        path = ROOT / name
        if args.check:
            if not path.exists() or path.read_bytes() != content.encode('utf-8'):
                raise SystemExit(f'Stale or missing: {name}')
        else:
            path.parent.mkdir(parents=True, exist_ok=True)
            path.write_bytes(content.encode('utf-8'))
    print(f'{"Verified" if args.check else "Generated"} {len(outputs)} summaries; 10,000 rows; counts and source hash match.')


if __name__ == '__main__':
    main()
