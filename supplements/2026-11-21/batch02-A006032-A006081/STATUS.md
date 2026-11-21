# Breadth-first screens, 2026-11-21

A006032–A006081: {'first_pass_screens': 50, 'verified_positives': 10, 'found': 10, 'rigorous': 10, 'candidate_formulas_awaiting_proof': 5, 'unresolved_screens': 35, 'failed_obsolete_records': 0, 'fully_audited_analyses': 0, 'distinguished': 0, 'pending_source_failures': 0, 'unaudited_literature_and_selection': 50, 'exact_diagnostic_checks': 35, 'new_manuscript_candidates': 0}.

All records provisional for full investigation. Literature and selection not assessed; scores separate from success. No new research lead or manuscript candidate. See [ledger](ledger.json), [statistics](statistics.json), [deferred work](deferred-work.json), [shared proofs](shared-proofs.md), [timing](timing.json).

Next cursor after verified commit: A006082. Earlier106 gaps/earliest A002560 and November7/8/9 reconciliation remain. Current master totals unknown. Library master live read/version guards unavailable; identities unchanged. No public release or schedule change.

|OEIS|Outcome|Identity|
|---|---|---|
|A006032|NO|Numbers k such that (14^k - 1)/13 is prime.|
|A006033|NO|Numbers k such that (15^k - 1)/14 is prime.|
|A006034|NO|Numbers k such that (17^k - 1)/16 is prime.|
|A006035|NO|Numbers k such that (19^k - 1)/18 is prime.|
|A006036|NO|Primitive pseudoperfect numbers.|
|A006037|NO|Weird numbers: abundant (A005101) but not pseudoperfect (A005835).|
|A006038|NO|Odd primitive abundant numbers.|
|A006039|NO|Primitive nondeficient numbers.|
|A006040|YES|a(n) = Sum_{i=0..n} (n!/(n-i)!)^2.|
|A006041|NO|a(n+1) = (n^2 - 1)*a(n) + n + 1.|
|A006042|NO|The nim-square of n.|
|A006043|YES|A traffic light problem: expansion of 2/(1 - 3*x)^3.|
|A006044|YES|a(n) = 4^(n-4)*(n-1)*(n-2)*(n-3).|
|A006045|NO|Sum of orders of all 2 X 2 matrices with entries mod n.|
|A006046|NO|Total number of odd entries in first n rows of Pascal's triangle: a(0) = 0, a(1) = 1, a(2k) = 3*a(k), a(2k+1) = 2*a(k) + a(k+1).  a(n) = Sum_{i=0..n-1} 2^wt(i).|
|A006047|NO|Number of entries in n-th row of Pascal's triangle not divisible by 3.|
|A006048|NO|Number of entries in first n rows of Pascal's triangle not divisible by 3.|
|A006049|NO|Numbers k such that k and k+1 have the same number of distinct prime divisors.|
|A006050|NO|Smallest number of additive persistence n.|
|A006051|YES|Square hex numbers.|
|A006052|NO|Number of magic squares of order n composed of the numbers from 1 to n^2, counted up to rotations and reflections.|
|A006053|YES|a(n) = a(n-1) + 2*a(n-2) - a(n-3), with a(0) = a(1) = 0, a(2) = 1.|
|A006054|YES|a(n) = 2*a(n-1) + a(n-2) - a(n-3), with a(0) = a(1) = 0, a(2) = 1.|
|A006055|NO|Primes with consecutive (ascending) digits.|
|A006056|NO|Number of topologies on n labeled points satisfying the T_4 axiom.|
|A006057|NO|Number of topologies on n labeled points satisfying axioms T_0-T_4.|
|A006058|NO|Number of connected labeled T_4-topologies with n points.|
|A006059|NO|Number of connected labeled T_0-T_4-topologies with n points.|
|A006060|YES|Triangular star numbers.|
|A006061|YES|Star numbers (A003154) that are squares.|
|A006062|YES|Star-hex numbers.|
|A006063|CANDIDATE|A card-arranging problem: values of n such that there exists a permutation p_1, ..., p_n of 1, ..., n such that i + p_i is a cube for every i.|
|A006064|NO|Smallest junction number with n generators.|
|A006065|NO|Maximal number of 4-tree rows in n-tree orchard problem.|
|A006066|NO|Kobon triangles: maximal number of nonoverlapping triangles that can be formed from n lines drawn in the plane.|
|A006067|NO|Number of ways to quarter an n X n chessboard, with the central square removed for odd n.|
|A006068|NO|a(n) is Gray-coded into n.|
|A006069|NO|Number of directed Hamiltonian cycles (or Gray codes) on n-cube with a marked starting node.|
|A006070|NO|Number of Hamiltonian paths on n-cube which are strictly not cycles.|
|A006071|CANDIDATE|Maximal length of rook tour on an n X n board.|
|A006072|NO|Numbers with mirror symmetry about middle.|
|A006073|NO|Numbers k such that k, k+1 and k+2 all have the same number of distinct prime divisors.|
|A006074|NO|Number of polyaboloes (or polytans): number of different shapes that can be formed with n congruent isosceles right triangles, identifying mirror images.|
|A006075|NO|Minimal number of knights needed to cover an n X n board.|
|A006076|NO|Sequence A006075 gives minimal number of knights needed to cover an n X n board. This sequence gives number of inequivalent solutions using A006075(n) knights.|
|A006077|YES|(n+1)^2*a(n+1) = (9n^2+9n+3)*a(n) - 27*n^2*a(n-1), with a(0) = 1 and a(1) = 3.|
|A006078|CANDIDATE|Number of triangulated (n+2)-gons rooted at an exterior edge.|
|A006079|CANDIDATE|Number of asymmetric planted projective plane trees with n+1 nodes; bracelets (reversible necklaces) with n black beads and n-1 white beads.|
|A006080|CANDIDATE|Number of rooted projective plane trees with n nodes.|
|A006081|NO|Number of line-rooted projective plane trees with n nodes.|
