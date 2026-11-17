# Breadth-first screens, 2026-11-17

A005232–A005281: {'first_pass_screens': 50, 'verified_positives': 12, 'found': 12, 'rigorous': 12, 'candidate_formulas_awaiting_proof': 2, 'unresolved_screens': 36, 'fully_audited_analyses': 0, 'distinguished': 0, 'pending_source_failures': 0, 'unaudited_literature_and_selection': 50, 'exact_diagnostic_checks': 77, 'new_manuscript_candidates': 0}.

All records provisional for full investigation. Literature and selection not assessed; scores separate from success. No new research lead or manuscript candidate. See [ledger](ledger.json), [statistics](statistics.json), [deferred work](deferred-work.json), [shared proofs](shared-proofs.md), [timing](timing.json).

Next cursor after verified commit: A005282. Earlier106 gaps/earliest A002560 and November7/8/9 reconciliation remain. Current master totals unknown. Library master live read/version guards unavailable; identities unchanged. No public release or schedule change.

|OEIS|Outcome|Identity|
|---|---|---|
|A005232|YES|Expansion of (1-x+x^2)/((1-x)^2*(1-x^2)*(1-x^4)).|
|A005233|NO|A finite sequence associated with the Lie algebra A_5.|
|A005234|NO|Primes p such that 1 + product of primes up to p is prime.|
|A005235|NO|Fortunate numbers: least m > 1 such that m + prime(n)# is prime, where p# denotes the product of all primes <= p.|
|A005236|NO|Barriers for omega(n): numbers n such that, for all m < n, m + omega(m) <= n.|
|A005237|NO|Numbers k such that k and k+1 have the same number of divisors.|
|A005238|NO|Numbers k such that k, k+1 and k+2 have the same number of divisors.|
|A005239|NO|Irregular triangle of Section I numbers. Row n contains numbers k with 2^n < k < 2^(n+1) and phi^n(k) = 2, where phi^n means n iterations of Euler's totient function.|
|A005240|NO|P-positions in Epstein's Put or Take a Square game.|
|A005241|NO|N-positions in Epstein's Put or Take a Square game.|
|A005242|NO|Lexicographically earliest sequence of distinct positive integers such that sums of two or three consecutive earlier terms are excluded.|
|A005243|NO|A self-generating sequence: start with 1 and 2, take all sums of any number of successive previous elements and adjoin them to the sequence. Repeat!|
|A005244|NO|A self-generating sequence: start with 2 and 3, take all products of any 2 previous elements, subtract 1 and adjoin them to the sequence.|
|A005245|NO|The (Mahler-Popken) complexity of n: minimal number of 1's required to build n using + and *.|
|A005246|CANDIDATE|a(n) = (1 + a(n-1)*a(n-2))/a(n-3), a(0) = a(1) = a(2) = 1.|
|A005247|YES|a(n) = 3*a(n-2) - a(n-4), a(0)=2, a(1)=1, a(2)=3, a(3)=2. Alternates Lucas (A000032) and Fibonacci (A000045) sequences for even and odd n.|
|A005248|YES|Bisection of Lucas numbers: a(n) = L(2*n) = A000032(2*n).|
|A005249|YES|Determinant of inverse Hilbert matrix.|
|A005250|NO|Record gaps between primes.|
|A005251|YES|a(0) = 0, a(1) = a(2) = a(3) = 1; thereafter, a(n) = a(n-1) + a(n-2) + a(n-4).|
|A005252|YES|a(n) = Sum_{k=0..floor(n/4)} binomial(n-2k,2k).|
|A005253|YES|Number of binary words of length n in which the ones occur only in blocks of length at least 4.|
|A005254|NO|Number of weighted voting procedures.|
|A005255|NO|Atkinson-Negro-Santoro sequence: a(n+1) = 2*a(n) - a(n-floor(n/2+1)).|
|A005256|NO|Number of weighted voting procedures.|
|A005257|CANDIDATE|Number of weighted voting procedures.|
|A005258|YES|Apéry numbers: a(n) = Sum_{k=0..n} binomial(n,k)^2 * binomial(n+k,k).|
|A005259|YES|Apery (Apéry) numbers: Sum_{k=0..n} (binomial(n,k)*binomial(n+k,k))^2.|
|A005260|YES|a(n) = Sum_{k = 0..n} binomial(n,k)^4.|
|A005261|YES|a(n) = Sum_{k = 0..n} C(n,k)^5.|
|A005262|YES|a(n) = floor((7*2^(n+1)-9*n-10)/3).|
|A005263|NO|Number of labeled Greg trees.|
|A005264|NO|Number of labeled rooted Greg trees with n nodes.|
|A005265|NO|a(1)=3, b(n) = Product_{k=1..n} a(k), a(n+1) is the smallest prime factor of b(n)-1.|
|A005266|NO|a(1)=3, b(n) = Product_{k=1..n} a(k), a(n+1) is the largest prime factor of (b(n)-1).|
|A005267|NO|a(n) = -1 + a(0)*a(1)*...*a(n-1) with a(0) = 3.|
|A005268|NO|Number of elementary sequences of length n.|
|A005269|NO|a(n) = number of length-n sequences s with s[1]=1, s[2]=1, s[k-1] <=s[k] <= s[k-2]+s[k-1] (s is called a sub-Fibonacci sequence of length n).|
|A005270|NO|Number of sequences s of length n with s[1]=1, s[2]=1, s[j-1]<s[j]<=s[j-2]+s[j-1] for j>=3.|
|A005271|NO|Number of perfect matchings in n-cube.|
|A005272|NO|Number of Van Lier sequences of length n.|
|A005273|NO|(5,4)-graphs.|
|A005274|NO|(6,5)-graphs.|
|A005275|NO|(7,6)-graphs.|
|A005276|NO|Betrothed (or quasi-amicable) numbers.|
|A005277|NO|Nontotients: even numbers k such that phi(m) = k has no solution.|
|A005278|NO|Noncototients: numbers k such that x - phi(x) = k has no solution.|
|A005279|NO|Numbers having divisors d, e with d < e < 2*d.|
|A005280|NO|Davenport-Schinzel numbers of degree 5 on n symbols.|
|A005281|NO|Davenport-Schinzel numbers of degree 6 on n symbols.|
