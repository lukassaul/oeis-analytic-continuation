# OEIS analytic-continuation survey

Private research survey of A000001–A010000, seeking structurally justified complex-index continuations and substantive mathematical results. The empirical [fitting survey](https://github.com/lukassaul/oeis-fitting-survey) is a separate project.

## Start here

- [Latest saved supplement and resume cursor](supplements/resume.json): independently verified new batches; historical master reconciliation remains outstanding.

- [Checkpoint status](reports/STATUS.md): counts recomputed from the preserved October 30 checkpoint.
- [Per-sequence index](data/sequence-index.csv): 10,000 accessions with separate continuation, proof, selection and literature statuses.
- [Research queues](data/research-queues.json): inherited questions and next tests, without reranking or promotion.
- [Methodology](docs/methodology.json): inherited criteria and scoring policy.
- [Run summaries](data/run-summary.jsonl): concise outcomes without repeated embedded scripts.
- [Recovery and storage](docs/RECOVERY.md): exact original-file references and restoration commands.

## Current screening strategy

Use the [breadth-first screening protocol](docs/BREADTH_FIRST.md) for new reviews. The initial pilot targets about 100 actual screens per daily run within a 30-minute budget, with verified GitHub saves in bounded batches. Hard cases retain their structural clues and next tests in a follow-up queue. Detailed literature, obstruction proofs, expensive enumeration and numerical evaluations are deferred. Candidate, unresolved, verified and fully audited outcomes remain separate; difficulty does not determine mathematical interest. The new screening scope is labeled `breadth-first-v1` so its statistics can be distinguished from earlier deeper reviews.

## Which state is available?

The attached checkpoint matches the repository's original backup byte for byte. It is dated **October 30, 2026**, with **4,925 screened**, **1,257 selected continuations**, **1,053 audited rigorous records**, and **204 positive proof audits outstanding**. Earliest pending is **A002560**; next untouched is **A005032**. These are historical totals, not a claim about today's live survey state.

Among the **4,925 screened sequences, 1,257 (25.52%) have selected analytic continuations** in this verified checkpoint. Of the screened sequences, **1,053 (21.38%) have audited rigorous continuations**; the other 204 positive records await proof audits. The 5,075 pending sequences are excluded from these percentages. These are descriptive results for the screened accession frame, not an estimate for all OEIS sequences.

The November recovery candidate report is retained separately in `backup/oeis-research-candidates-recovery-2026-11-07.html`, together with the small A000698 audit note. The [previous README](docs/previous-readme.md) claims a later recovery/supplement union of 4,965 screened and 1,279 selected, but its referenced archives, supplement ledger, scripts and F(i) report were absent from the repository at cleanup. Those claims remain unverified; they have not been silently merged into the October summary. Obtain and reconcile the later source records before resuming from a newer cursor.

## Top research leads

The inherited October 30 queue ranks the following leads. Scores are provisional research-interest scores out of 5. **None is currently a manuscript candidate, and novelty is not established.** Resolved routine constructions remain listed for context; their next step must go beyond constructing a continuation.

| Rank | Sequence | Score | Current position and next research test |
| ---: | --- | ---: | --- |
| 1 | [A000511](https://oeis.org/A000511) | 3/5 | Lattice-walk continuation remains unresolved. Recover the original full-walk generating function, verify integer normalization, and seek a justified coefficient-index kernel. The tested positive-measure Mellin route is excluded. |
| 2 | [A000172](https://oeis.org/A000172) | 3/5 | Franel continuation is known and proof-audited. Seek a substantive new growth characterization, complex-zero result or connection theorem, with a literature comparison. |
| 3 | [A000657](https://oeis.org/A000657) | 2/5 | Entire positive-moment construction and selection within its positive-measure Mellin class are resolved. Further priority requires a new zero, growth or parameter-family theorem. |
| 4 | [A000658](https://oeis.org/A000658) | 2/5 | Hypergeometric continuation is proved; routine catalogue follow-up. Compare exact publications and alternate transform representations; seek an intrinsic selection or growth/zero theorem. |
| 5 | [A000521](https://oeis.org/A000521) | 2/5 | Modular-coefficient continuation remains unresolved for the full sequence: the Rademacher tail gives 24 at zero instead of 744. Seek a structurally justified normalization including indices −1 and 0, with a selection/growth theorem. |
| 6 | [A000698](https://oeis.org/A000698) | 2/5 | Documented Mellin tail fails the exceptional initial term. Retain the obstruction as a survey example; a full-sequence continuation needs a new structural principle. Individual-paper work is deprioritized. |
| 7 | [A000795](https://oeis.org/A000795) | 1/5 | Two structural continuations and positive-Mellin selection are resolved. Audit exact publications and compare the prescriptions; a substantive new theorem is still needed. |

See [the complete research queues](data/research-queues.json) for detailed next tests, audit references and ranking history. This list preserves the saved ranking and does not reconcile later recovery material.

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
