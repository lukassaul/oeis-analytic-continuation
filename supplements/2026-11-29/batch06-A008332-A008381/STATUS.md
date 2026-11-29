# Breadth-first screens — November29,2026

{'first_pass_screens': 41, 'found': 16, 'rigorous': 16, 'candidate_formulas_awaiting_proof': 8, 'unresolved_screens': 17, 'failed_obsolete_records': 0, 'fully_audited_analyses': 0, 'distinguished': 0, 'pending_source_failures': 9, 'unaudited_literature_and_selection': 41, 'new_ranked_leads': 0, 'new_manuscript_candidates': 0, 'exact_diagnostic_checks': 142}

Next untouched cursor after verified save: A008382. Earlier gaps/earliestA002560, Nov7/8/9 reconciliation and older audits remain. Master totals unknown. All screened rows need full literature/selection audit. Pending is not NO; no nonexistence or novelty claim.

|OEIS|Outcome|Identity|
|---|---|---|
|A008332|NO|Sum of divisors of p-1, p prime.|
|A008333|NO|Sum of divisors of p+1, p prime.|
|A008334|NO|Number of distinct primes dividing p-1, where p = n-th prime.|
|A008335|NO|Number of distinct primes dividing p+1 as p runs through the primes.|
|A008336|NO|a(n+1) = a(n)/n if n/a(n) else a(n)*n, a(1) = 1.|
|A008338|NO|a(n+1) = a(n)/n! if n! divides a(n) else a(n)*n!.|
|A008339|NO|a(1)=1; for n >= 1, a(n+1) = lcm(a(n),n) / gcd(a(n),n).|
|A008340|CANDIDATE|Coordination sequence for E_8 lattice.|
|A008341|NO|a(n)=1, a(n+1) = lcm(a(n),b(n)) / gcd(a(n),b(n)), where {b(n)} = {fibonacci(n)}.|
|A008342|NO|Minimal number of shift, add and subtract operations to multiply by n.|
|A008343|NO|a(1)=1; thereafter a(n+1) = a(n)-n if a(n) >= n otherwise a(n+1) = a(n)+n.|
|A008344|NO|a(1)=0; thereafter a(n+1) = a(n) - n if a(n) >= n otherwise a(n+1) = a(n) + n.|
|A008345|NO|a(n+1) = a(n)-b(n+1) if a(n) >= b(n+1) else a(n)+b(n+1), where {b(n)} are the triangular numbers A000217.|
|A008346|YES|a(n) = Fibonacci(n) + (-1)^n.|
|A008347|NO|a(n) = Sum_{i=0..n-1} (-1)^i * prime(n-i).|
|A008348|NO|a(0)=0; thereafter a(n) = a(n-1) + prime(n) if a(n-1) < prime(n), otherwise a(n) = a(n-1) - prime(n).|
|A008349|YES|Crystal ball sequence for E_8 lattice.|
|A008351|NO|a(n) is the concatenation of a(n-1) and a(n-2) with a(1)=1, a(2)=2.|
|A008352|NO|a(n) is formed by concatenating a(n-2) and a(n-1), with a(0) = 1, a(1) = 2.|
|A008353|YES|a(n) = 2^n*(2^(n+1) - n - 1).|
|A008354|YES|a(n) = (5*n^2 + 1)*n^2 / 6.|
|A008355|CANDIDATE|Coordination sequence for D_5 lattice.|
|A008356|YES|Crystal ball sequence for D_5 lattice.|
|A008357|CANDIDATE|Coordination sequence for D_6 lattice.|
|A008358|YES|Crystal ball sequence for D_6 lattice.|
|A008359|CANDIDATE|Coordination sequence for D_7 lattice.|
|A008360|YES|Crystal ball sequence for D_7 lattice.|
|A008361|CANDIDATE|Coordination sequence for D_8 lattice.|
|A008362|YES|Crystal ball sequence for D_8 lattice.|
|A008363|YES|a(n) = floor(n/5)*ceiling(n/5).|
|A008364|YES|11-rough numbers: not divisible by 2, 3, 5 or 7.|
|A008365|YES|13-rough numbers: positive integers that have no prime factors less than 13.|
|A008366|YES|Smallest prime factor is >= 17.|
|A008367|NO|Composite but smallest prime factor >= 17.|
|A008368|CANDIDATE|Number of orbits on points that are at n steps from the origin in the f.c.c. lattice.|
|A008376|CANDIDATE|Coordination sequence for D_9 lattice.|
|A008377|YES|Crystal ball sequence for D_9 lattice.|
|A008378|CANDIDATE|Coordination sequence for D_10 lattice.|
|A008379|YES|Crystal ball sequence for D_10 lattice.|
|A008380|YES|4*(2n-1)!*H(2n), where H(n) = Sum 1/i are harmonic numbers.|
|A008381|YES|floor(n/5)*floor((n+1)/5)*floor((n+2)/5)*floor((n+3)/5).|

Pending: A008337,A008350,A008369,A008370,A008371,A008372,A008373,A008374,A008375
