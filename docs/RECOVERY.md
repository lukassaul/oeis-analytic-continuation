# Recovering detailed source records

The original files are pinned at commit `eedf69f77667f89d01dadb30dfeec4fd3c37dd40`. The exact paths, Git blob identities and byte sizes are in [original-files.json](../data/original-files.json). No history was rewritten. Summaries are intentionally lossy; the historical files are the source of formulas, proof evidence and reproducibility scripts.

## Restore the checkpoint

From a checkout containing the original commit:

```sh
mkdir -p local
git show 'eedf69f77667f89d01dadb30dfeec4fd3c37dd40:backup/oeis-10000-checkpoint.json' > local/oeis-10000-checkpoint.json
python3 scripts/summarize_checkpoint.py local/oeis-10000-checkpoint.json --check
```

The original checkpoint is 67,817,338 bytes. Its SHA-256 is `6be01afb0bee37b6cfa3f343739235186fcbcb0d2f84e94ec9acce226c28377e`, and its Git blob SHA is `dee25c141f800387e1588aebdbf019dbfd76cb6f`. The generator verifies both byte length and Git identity before trusting this source. Restore other files with `git show 'COMMIT:path' > local/filename`, using the pinned commit and manifest path.

For a shallow clone, fetch the preserved commit before restoration:

```sh
git fetch origin eedf69f77667f89d01dadb30dfeec4fd3c37dd40
```

## What replaced the bulky files?

| Original | Active replacement |
| --- | --- |
| `backup/oeis-10000-checkpoint.json` | `reports/checkpoint-summary.json`, `data/sequence-index.csv`, methodology, queues and concise run history |
| Both `backup/oeis-10000-progress*.html` | `reports/STATUS.md` and per-sequence index; the originals have identical Git blob identities |
| `backup/oeis-research-candidates.html` | `data/research-queues.json`, extracted from the pinned October checkpoint |
| `backup/oeis-survey-statistics.html` | `reports/checkpoint-summary.json`, with inherited statistics checked against row statuses for key counts |
| `backup/library.html` | Original-file manifest and this recovery guide; this exported page was not a source of new survey evidence |

The November recovery HTML and small A000698 audit remain in `backup/`. They have not been overwritten by older checkpoint summaries. External links in historical HTML may refer to files absent from this checkout. The older A000698 note is a dated construction audit; consult the full record and later evidence before treating it as current status.

## Later state and missing material

The original README is preserved verbatim at `docs/previous-readme.md` as an inherited claim, not validation evidence. It references a November recovery ZIP, November 8 supplement, F(i) analysis and validator that were not present at cleanup. The attached checkpoint's run history ends October 30. This cleanup cannot establish the later totals or reconstruct missing rows from prose. Do not add presumed reviews, promote proof flags, erase earlier pending gaps, or resume at the README's later cursor without the underlying records.

## Size policy

Keep small dated reports, scripts and compact indexes in the current tree. Preserve large source snapshots with immutable identifiers and checksums before replacing their active copies. Generated full HTML and restored checkpoints belong in ignored `local/`. Retain full mathematical evidence; a summary alone cannot resume a rigorous audit. A normal clone still downloads existing historical blobs; use `git clone --depth 1` for a small current checkout. Removing historical blobs would require a separate history-rewrite decision.
