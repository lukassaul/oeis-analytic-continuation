# Breadth-first screens, 2026-11-21

A006132–A006181: {'first_pass_screens': 47, 'verified_positives': 11, 'found': 11, 'rigorous': 11, 'candidate_formulas_awaiting_proof': 3, 'unresolved_screens': 32, 'failed_obsolete_records': 1, 'fully_audited_analyses': 0, 'distinguished': 0, 'pending_source_failures': 3, 'unaudited_literature_and_selection': 47, 'exact_diagnostic_checks': 15, 'new_manuscript_candidates': 0}.

All records provisional for full investigation. Literature and selection not assessed; scores separate from success. No new research lead or manuscript candidate. See [ledger](ledger.json), [statistics](statistics.json), [deferred work](deferred-work.json), [shared proofs](shared-proofs.md), [timing](timing.json).

Next cursor after verified commit: A006182. Earlier106 gaps/earliest A002560 and November7/8/9 reconciliation remain. Current master totals unknown. Library master live read/version guards unavailable; identities unchanged. No public release or schedule change.

|OEIS|Outcome|Identity|
|---|---|---|
|A006132|NO|Related to representations as sums of Fibonacci numbers.|
|A006133|NO|Related to representations as sums of Fibonacci numbers.|
|A006134|YES|a(n) = Sum_{k=0..n} binomial(2*k,k).|
|A006135|NO|T(n+2,2) from table A045912 of characteristic polynomial of negative Pascal matrix.|
|A006136|NO|T(n+3,3) from table A045912 of characteristic polynomial of negative Pascal matrix.|
|A006137|YES|a(n) = 1 + n/2 + 9*n^2/2.|
|A006138|YES|a(n) = a(n-1) + 3*a(n-2).|
|A006139|YES|n*a(n) = 2*(2*n-1)*a(n-1) + 4*(n-1)*a(n-2) with a(0) = 1.|
|A006140|NO|Erroneous version of A003406.|
|A006141|NO|Number of integer partitions of n whose smallest part is equal to the number of parts.|
|A006145|NO|Ruth-Aaron numbers (1): sum of prime divisors of n = sum of prime divisors of n+1.|
|A006146|NO|Sums of prime divisors of Ruth-Aaron numbers (A006145).|
|A006147|NO|Reversion of Ramanujan numbers.|
|A006148|YES|Number of 4 X n binary matrices up to row and column permutations.|
|A006149|YES|Number of 3-tuples (p_1, p_2, p_3) of Dyck paths of semilength n, such that each p_i is never below p_{i-1}.|
|A006150|YES|Number of 4-tuples (p_1, p_2, ..., p_4) of Dyck paths of semilength n, such that each p_i is never below p_{i-1}.|
|A006151|YES|Number of 5-tuples (p_1, p_2, ..., p_5) of Dyck paths of semilength n, such that each p_i is never below p_{i-1}.|
|A006152|CANDIDATE|Exponential generating function x*exp(x/(1-x)).|
|A006153|CANDIDATE|E.g.f.: 1/(1-x*exp(x)).|
|A006154|CANDIDATE|Number of labeled ordered partitions of an n-set into odd parts.|
|A006155|YES|Expansion of e.g.f.: 1/(2-x-exp(x)).|
|A006156|NO|Number of ternary squarefree words of length n.|
|A006157|YES|a(n+1) = (n-1)*a(n) + n*n!.|
|A006158|NO|a(n) = a(a(n-3)) + a(n-a(n-3)).|
|A006159|NO|a(n) = a(a(n-4)) + a(n-a(n-4)).|
|A006160|NO|a(n)=a(a(n-5))+a(n-a(n-5)).|
|A006161|NO|a(n)=a(a(n-1)-1)+a(n+1-a(n-1)).|
|A006162|NO|a(n)=a(a(n-1)-2)+a(n+2-a(n-1)).|
|A006163|NO|a(n)=a(a(n-1)-3)+a(n+3-a(n-1)).|
|A006164|NO|a(n)=a(a(n-1)-4)+a(n+4-a(n-1)).|
|A006165|NO|a(1) = a(2) = 1; thereafter a(2n+1) = a(n+1) + a(n), a(2n) = 2a(n).|
|A006166|NO|a(0)=0, a(1)=a(2)=1; for n >= 1, a(3n+2) = 2a(n+1) + a(n), a(3n+1) = a(n+1) + 2a(n), a(3n) = 3a(n).|
|A006167|NO|Number of factorization patterns of polynomials of degree n over F_2.|
|A006168|NO|Number of factorization patterns of polynomials of degree n over F_3.|
|A006169|NO|Number of factorization patterns of polynomials of degree n over F_4.|
|A006170|NO|Number of factorization patterns of polynomials of degree n over F_5.|
|A006171|NO|Number of factorization patterns of polynomials of degree n over integers.|
|A006172|YES|a(n) = 1 + F(2*n+1) + (-1)^n*L(n).|
|A006173|NO|Witt vector *2!.|
|A006174|NO|Witt vector *3!.|
|A006175|NO|Witt vector *4!.|
|A006176|NO|Witt vector *5!.|
|A006177|NO|Witt vector *2!/2!.|
|A006178|NO|Witt vector *3!/3!.|
|A006179|NO|Witt vector *4!/4!.|
|A006180|NO|Witt vector *5!/5!.|
|A006181|NO|Maximal partial Steiner triple systems of order n.|
