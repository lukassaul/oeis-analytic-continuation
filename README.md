# OEIS analytic-continuation survey

Private research survey of A000001–A010000, seeking structurally justified complex-index continuations and substantive mathematical results. The empirical [fitting survey](https://github.com/lukassaul/oeis-fitting-survey) is a separate project.

## Start here

- [Checkpoint status](reports/STATUS.md): counts recomputed from the preserved October 30 checkpoint.
- [Per-sequence index](data/sequence-index.csv): 10,000 accessions with separate continuation, proof, selection and literature statuses.
- [Research queues](data/research-queues.json): inherited questions and next tests, without reranking or promotion.
- [Methodology](docs/methodology.json): inherited criteria and scoring policy.
- [Run summaries](data/run-summary.jsonl): concise outcomes without repeated embedded scripts.
- [Recovery and storage](docs/RECOVERY.md): exact original-file references and restoration commands.

## Which state is available?

The attached checkpoint matches the repository's original backup byte for byte. It is dated **October 30, 2026**, with **4,925 screened**, **1,257 selected continuations**, **1,053 audited rigorous records**, and **204 positive proof audits outstanding**. Earliest pending is **A002560**; next untouched is **A005032**. These are historical totals, not a claim about today's live survey state.

Among the **4,925 screened sequences, 1,257 (25.52%) have selected analytic continuations** in this verified checkpoint. Of the screened sequences, **1,053 (21.38%) have audited rigorous continuations**; the other 204 positive records await proof audits. The 5,075 pending sequences are excluded from these percentages. These are descriptive results for the screened accession frame, not an estimate for all OEIS sequences.

The November recovery candidate report is retained separately in `backup/oeis-research-candidates-recovery-2026-11-07.html`, together with the small A000698 audit note. The [previous README](docs/previous-readme.md) claims a later recovery/supplement union of 4,965 screened and 1,279 selected, but its referenced archives, supplement ledger, scripts and F(i) report were absent from the repository at cleanup. Those claims remain unverified; they have not been silently merged into the October summary. Obtain and reconcile the later source records before resuming from a newer cursor.

## Regenerate and validate

Use Python 3 with its standard library. First restore the full checkpoint using [the recovery instructions](docs/RECOVERY.md), then run:

```sh
python3 scripts/summarize_checkpoint.py local/oeis-10000-checkpoint.json
python3 scripts/summarize_checkpoint.py local/oeis-10000-checkpoint.json --check
```

The script checks the pinned source hash, complete ordered accession coverage, aggregate counts and both cursors. It creates compact views; it does not certify inherited mathematical arguments. The CSV is a navigation index. Formulas, analytic domains, branches, derivations, numerical values and detailed provenance remain in the original checkpoint and must be restored for research.

## Research standards

Pending is never negative. A bounded search failure is not nonexistence. Restricted-class impossibility does not apply to all analytic continuations. Exact all-index arguments, actual offsets, exceptional terms, domains and branches must be explicit. Numerical agreement supplements proof. Arbitrary entire interpolation is excluded. Known constructions, exact complex-index publication, proof and uniqueness are separate questions. Missing publication hits do not establish novelty. Accession order is not a representative random sample.

No new sequence reviews, mathematical audits, queue promotions or schedule changes accompany this cleanup. The original files remain in Git history, so ordinary full clones still contain their historical size. The working tree uses summaries; a shallow clone avoids downloading that old bulk.

## Attribution

Preserve OEIS source and reference attribution when restoring or publishing data. See the [OEIS end-user license agreement](https://oeis.org/wiki/The_OEIS_End-User_License_Agreement). No blanket license is assigned to mixed notes and third-party content. Publication remains a separate project decision.
