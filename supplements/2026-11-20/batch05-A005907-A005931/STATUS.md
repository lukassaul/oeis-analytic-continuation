# Breadth-first screens, 2026-11-20

A005907–A005931: {'first_pass_screens': 25, 'verified_positives': 6, 'found': 6, 'rigorous': 6, 'candidate_formulas_awaiting_proof': 7, 'unresolved_screens': 12, 'failed_obsolete_records': 0, 'fully_audited_analyses': 0, 'distinguished': 0, 'pending_source_failures': 0, 'unaudited_literature_and_selection': 25, 'exact_diagnostic_checks': 30, 'new_manuscript_candidates': 0}.

All records provisional for full investigation. Literature and selection not assessed; scores separate from success. No new research lead or manuscript candidate. See [ledger](ledger.json), [statistics](statistics.json), [deferred work](deferred-work.json), [shared proofs](shared-proofs.md), [timing](timing.json).

Next cursor after verified commit: A005932. Earlier106 gaps/earliest A002560 and November7/8/9 reconciliation remain. Current master totals unknown. Library master live read/version guards unavailable; identities unchanged. No public release or schedule change.

|OEIS|Outcome|Identity|
|---|---|---|
|A005907|NO|a(n) = floor(tau*a(n-2)) + a(n-1) with a(0)=1 and a(1)=3.|
|A005908|CANDIDATE|a(n) = floor( phi*a(n-1) ) + floor( phi*a(n-2) ), where phi is the golden ratio.|
|A005909|NO|a(n) = floor(tau*a(n-1)) + floor(tau*a(n-2)) with a(0)=0 and a(1)=2.|
|A005910|YES|Truncated octahedral numbers: 16*n^3 - 33*n^2 + 24*n - 6.|
|A005911|CANDIDATE|Number of points on surface of truncated cube: a(n) = 46*n^2 + 2 for n > 0.|
|A005912|YES|Truncated cube numbers.|
|A005913|NO|a(n) = floor(tau*a(n-1)) + floor(tau*a(n-2)) with a(0)=1 and a(1)=3.|
|A005914|CANDIDATE|Number of points on surface of hexagonal prism: 12*n^2 + 2 for n > 0 (coordination sequence for W(2)).|
|A005915|YES|Hexagonal prism numbers: a(n) = (n + 1)*(3*n^2 + 3*n + 1).|
|A005916|YES|Molien series for a certain group of order 52.|
|A005917|YES|Rhombic dodecahedral numbers: a(n) = n^4 - (n - 1)^4.|
|A005918|CANDIDATE|Number of points on surface of square pyramid: 3*n^2 + 2 (n>0).|
|A005919|CANDIDATE|Number of points on surface of tricapped prism: a(n) = 7*n^2 + 2 for n > 0, a(0)=1.|
|A005920|YES|Tricapped prism numbers.|
|A005921|CANDIDATE|From solution to a difference equation.|
|A005922|CANDIDATE|a(1)=1; a(n) = n!*Fibonacci(n+2), n > 1.|
|A005923|NO|From solution to a difference equation.|
|A005924|NO|From solution to a difference equation.|
|A005925|NO|Theta series of diamond.|
|A005926|NO|Theta series of diamond with respect to midpoint of edge.|
|A005927|NO|Theta series of diamond with respect to deep hole.|
|A005928|NO|G.f.: s(1)^3/s(3), where s(k) = eta(q^k) and eta(q) is Dedekind's function, cf. A010815.|
|A005929|NO|Theta series of hexagonal net with respect to midpoint of edge.|
|A005930|NO|Theta series of D_5 lattice.|
|A005931|NO|Theta series of the coset of the E_7 lattice in its dual.|
