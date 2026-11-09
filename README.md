# OEIS analytic-continuation survey

Private research workspace for a method-versioned survey of **A000001–A010000**. The main output is a reproducible corpus of structurally justified complex-index continuations. Individual research papers require substantive mathematics beyond extending an index to a complex variable.

This repository is separate from [oeis-fitting-survey](https://github.com/lukassaul/oeis-fitting-survey). Empirical orthogonal-basis fitting is outside this repository's scope.

## Imported state

The initial import preserves the November 7 recovery snapshot, November 8 supplemental ledger and November 8 descriptive analysis of `F(i)`. These are the bytes available in the originating conversation, **not a verified latest Library master**. No new sequence reviews or mathematical audits were performed during migration.

| Record | Recovery snapshot | Supplemental batch |
| --- | ---: | ---: |
| Screened entries | 4,945/10,000 | 20/20 |
| Continuations selected | 1,270/4,945 | 9/20 |
| Complete, rigorous records | 1,066/4,945 | 9/20 |
| Restricted-class distinguished continuations | 232/4,945 | 2/20 |

The read-only validator confirms the supplement's baseline hash and that its 20 rows were pending in that recovery snapshot. Their reconstructed union has **4,965 screened, 5,035 pending, 1,279 selected, 1,075 complete/rigorous, and 234 distinguished**. It remains a derived recovery view awaiting reconciliation with the live master. There are 204 positive proof/selection audits outstanding.

Earliest inherited pending accession: **A002560**. Next untouched saved supplemental cursor: **A005072**. These are different cursors; do not skip the 106 earlier gaps or treat a screened count as an accession number. Derive live counts and cursors from the loaded records.

## Start here

```sh
python3 scripts/survey_state.py --validate
python3 -m unittest discover -s tests -v
```

Both commands use the Python standard library. The validator checks file hashes, archive integrity, accession coverage, baseline guards, conflicts, inherited record preservation and descriptive-analysis consistency. It does not certify the mathematical correctness of inherited proofs.

## Repository contents

- `data/archives/`: byte-preserved recovery/supplement/analysis ZIPs and a lossless compressed copy of the original attachment. The recovery ZIP contains the complete 10,000-record checkpoint, three HTML reports, 20 pinned official exports and historical scripts.
- `data/supplements/`: the complete November 8 JSON ledger, also preserved inside its original archive.
- `data/provenance.json`: exact hashes, Library identities and known version metadata. Unavailable version guards stay null.
- `docs/methodology.json`: methodology 2 and scoring policy 2, extracted without changes.
- `docs/research-candidates.json`: the inherited ranked queue, without reranking or promotion.
- `docs/RECOVERY.md`: provenance, reconciliation rules and remaining access limits.
- `reports/recovery-view.json`: dynamically computed, explicitly qualified recovery summary.
- `reports/fi-distribution-2026-11-08/`: the preliminary numerical summary, figure and self-contained report. Full data and original analysis scripts are in the analysis ZIP.

To inspect the full checkpoint without extracting it:

```python
import json, zipfile
with zipfile.ZipFile('data/archives/oeis-survey-recovery-2026-11-07.zip') as archive:
    checkpoint = json.loads(archive.read('oeis-10000-checkpoint-recovery-2026-11-07.json'))
```

The archive's review scripts are historical reproducibility records with their original path assumptions and fixed batch ranges. Do not use them as incremental runners without adapting and reviewing them. The separately identified canonical research-record schema and earlier pilot files were not accessible for this migration; their identities are documented, but no replacement schema or missing audit has been fabricated.

## Research standards

`PENDING` is never a negative result. `no_continuation_found` records a bounded investigation, not general nonexistence. A restricted-class obstruction is not an obstruction to every analytic continuation. Integer verification must be structural and exact; numerical agreement is supplementary. Arbitrary entire interpolation is excluded. Branch choices, actual offsets and exceptional terms must be explicit.

Known constructions, exact complex-index publications, proof status and uniqueness are separate fields. Scores and novelty remain provisional. No current lead is designated a manuscript candidate. The accession frame is not a representative random sample; family duplicates and method changes must remain visible in statistics.

The `F(i)` report evaluates 808/1,075 recorded audited constructions. It leaves 266 unevaluated and quarantines the inconsistent numerical value for A001367. It does not establish a full-corpus mode or mean, and does not alter the source record.

## Attribution and release

Pinned official OEIS exports retain their source, commit and checksums; source material identifies CC BY-SA 4.0 attribution requirements. See [OEIS licensing](https://oeis.org/wiki/The_OEIS_End-User_License_Agreement). No blanket license is assigned to mixed research notes and third-party material by this import.

The repository is private. A blog series is planned after the 10,000-screened milestone, with the remaining audit backlog stated explicitly. Public release, manuscript submission and messages to others require a separate user instruction. This migration does not change the existing daily automation or its persistence destinations.
