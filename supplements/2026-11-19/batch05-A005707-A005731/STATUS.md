# Breadth-first screens, 2026-11-19

A005707–A005731: {'first_pass_screens': 25, 'verified_positives': 14, 'found': 14, 'rigorous': 14, 'candidate_formulas_awaiting_proof': 1, 'unresolved_screens': 10, 'failed_obsolete_records': 0, 'fully_audited_analyses': 0, 'distinguished': 0, 'pending_source_failures': 0, 'unaudited_literature_and_selection': 25, 'exact_diagnostic_checks': 70, 'new_manuscript_candidates': 0}.

All records provisional for full investigation. Literature and selection not assessed; scores separate from success. No new research lead or manuscript candidate. See [ledger](ledger.json), [statistics](statistics.json), [deferred work](deferred-work.json), [shared proofs](shared-proofs.md), [timing](timing.json).

Next cursor after verified commit: A005732. Earlier106 gaps/earliest A002560 and November7/8/9 reconciliation remain. Current master totals unknown. Library master live read/version guards unavailable; identities unchanged. No public release or schedule change.

|OEIS|Outcome|Identity|
|---|---|---|
|A005707|NO|a(1) = a(2) = a(3) = a(4) = 1, a(n) = a(a(n-1))+a(n-a(n-1)) for n >= 5.|
|A005708|YES|a(n) = a(n-1) + a(n-6), with a(i) = 1 for i = 0..5.|
|A005709|YES|a(n) = a(n-1) + a(n-7), with a(i) = 1 for i = 0..6.|
|A005710|YES|a(n) = a(n-1) + a(n-8), with a(i) = 1 for i = 0..7.|
|A005711|YES|a(n) = a(n-1) + a(n-9) for n >= 9; a(n) = 1 for n=0..7; a(8) = 2.|
|A005712|YES|Coefficient of x^4 in expansion of (1+x+x^2)^n.|
|A005713|NO|Define strings S(0)=0, S(1)=11, S(n) = S(n-1)S(n-2); iterate.|
|A005714|YES|Coefficient of x^6 in expansion of (1+x+x^2)^n.|
|A005715|YES|Coefficient of x^7 in expansion of (1+x+x^2)^n.|
|A005716|YES|Coefficient of x^8 in expansion of (1+x+x^2)^n.|
|A005717|YES|Construct triangle in which n-th row is obtained by expanding (1 + x + x^2)^n and take the next-to-central column.|
|A005718|YES|Quadrinomial coefficients: C(2+n,n) + C(3+n,n) + C(4+n,n).|
|A005719|YES|Quadrinomial coefficients.|
|A005720|YES|Quadrinomial coefficients.|
|A005721|YES|Central quadrinomial coefficients.|
|A005722|NO|a(n) = (prime(n) - 1)^2.|
|A005723|NO|Quadrinomial coefficients.|
|A005724|YES|Coefficient of x^(3*n-1) and of x^(3*n+1) in the expansion of (1+x+x^2+x^3)^(2*n).|
|A005725|CANDIDATE|Quadrinomial coefficients.|
|A005726|NO|Quadrinomial coefficients.|
|A005727|NO|n-th derivative of x^x at x=1. Also called Lehmer-Comtet numbers.|
|A005728|NO|Number of fractions in Farey series of order n.|
|A005729|NO|a(n) is the smallest positive integer a for which there is an identity of the form a*n*x = Sum_{i=1..m} ai*gi(x)^n where a1, ..., am are in Z and g1(x), ..., gm(x) are in Z[x].|
|A005730|NO|Related to n-th powers of polynomials: factors complementary to A005731.|
|A005731|NO|Related to n-th powers of polynomials: factors complementary to A005730.|
