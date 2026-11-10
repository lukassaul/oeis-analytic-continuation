import json,hashlib,html,math
from pathlib import Path
import mpmath as mp
R=Path(__file__).parent
COMMIT='22f61a38082e35fa4d80f1b8c92d0874238bd522'
refs={
 'gamma':{'url':'https://dlmf.nist.gov/5.2','title':'NIST DLMF 5.2(i)','evidence':'Euler integral and meromorphic gamma function, simple poles at nonpositive integers. Read definitions/analytic properties.'},
 'selection':{'url':'https://dlmf.nist.gov/5.5#iv','title':'NIST DLMF 5.5(i),(iv)','evidence':'Gamma recurrence and Bohr–Mollerup theorem read. Routine selection after subtracting the signed linear term; no unconstrained interpolation uniqueness.'},
 'mersenne':{'url':'https://ueaeprints.uea.ac.uk/id/eprint/19707/1/everogwar.pdf','title':'Everest, Rogers, Ward, A higher-rank Mersenne problem','publication':'ANTS V, LNCS 2369 (2002), 95–107','evidence':'Primary PDF introduction and abstract read: higher-rank prime-value heuristics and computational evidence. No coefficient-index continuation theorem verified; remaining sections not audited.'}}
queries=['site.dlmf.nist.gov Gamma Bohr Mollerup theorem logarithm convex','"Minimal determinant" "norm 3" lattice','"A higher-rank Mersenne problem" Everest Rogers Ward','"n! + n" "Gamma" analytic continuation','"Pierpont primes" infinitely many conjecture','"Bounds for the density of abundant integers" Deleglise']
def parse(n):
 aid=f'A{n:06}';p=R/'sources'/f'{aid}.seq';raw=p.read_text()
 def tags(c):return [x.split(' ',2)[2] for x in raw.splitlines() if x.startswith('%'+c+' ')]
 terms=[int(x) for x in ','.join(tags('S')+tags('T')+tags('U')).split(',') if x.strip()]
 return aid,p,tags,terms
limit=2000000;sieve=bytearray(b'\x01')*(limit+1);sieve[:2]=b'\0\0'
for d in range(2,math.isqrt(limit)+1):
 if sieve[d]:sieve[d*d::d]=b'\0'*((limit-d*d)//d+1)
primes=[d for d in range(2,limit+1) if sieve[d]]
def fac(n):
 out=[]
 for p in primes:
  if p*p>n:break
  if n%p==0:
   out.append(p)
   while n%p==0:n//=p
 if n>1:out.append(n)
 return out
from functools import lru_cache
@lru_cache(None)
def depth(p,sign):
 if p<=3:return 0
 return 1+max([depth(q,sign) for q in fac(p+sign) if q>3],default=0)
def sigma(n):return sum(d for d in range(1,n+1) if n%d==0)
mp.mp.dps=80
g=mp.gamma(1+1j)
entries=[];verification=[]
for n in range(5092,5112):
 aid,p,tags,terms=parse(n);start=int(tags('O')[0].split(',')[0]);positive=n in (5095,5096)
 formula=None;Fi=None;domain=None;selection={'status':'unresolved','class':None,'proof':None};restricted=None;transform=None;ev=[];score=None
 if n in (5092,5093):
  power=n-5091;fib=[1,2]
  while fib[-1]<len(terms):fib.append(sum(fib[-2:]))
  calc=[sum(f**power for f in fib if f<=j and j%f==0) for j in range(1,len(terms)+1)]
  identity=f'a(n)=sum_{{j>=2,F_j|n}}F_j^{power}; F_0=0,F_1=1, F_2=1 counted once.'
  transform=f'Sum a(n)q^n=Sum_{{j>=2}}F_j^{power}q^(F_j)/(1-q^(F_j)), |q|<1. Sum a(n)n^(-s)=zeta(s)Sum_{{j>=2}}F_j^({power}-s), Re(s)>{power+1}.'
  cls='Weighted Fibonacci-divisor sum; divisor convolution'
  proof='The divisor identity is the definition for every n>=1. Expand each geometric series and collect multiples F_j*h; absolute convergence holds in the stated disk/half-plane. These are transforms, not continuation of n.'
  exc='Offset 1; a(1)=1. Do not double-count F_1=F_2=1. A005093 offset was corrected from 0 to 1 in OEIS.'
 elif n==5094:
  calc=[sum(1 if p%4==1 else -1 if p%4==3 else 0 for p in fac(j)) for j in range(1,len(terms)+1)]
  cls='Strongly additive prime-divisor character sum'
  identity='a(n)=sum_{p|n} chi_4(p)=A005089(n)-A005091(n), with distinct prime divisors and chi_4(2)=0.'
  proof='Direct separation of the prime-divisor sum by residues verifies the identity for every n>=1.'
  transform='Sum a(n)q^n=Sum_p chi_4(p)q^p/(1-q^p), |q|<1. Sum a(n)n^(-s)=zeta(s)Sum_p chi_4(p)p^(-s), Re(s)>1.'
  exc='Offset 1; a(1)=0 by empty sum. Ignore multiplicity and p=2.'
  restricted={'status':'proved_in_restricted_class','class':'Finite sums P_j(z)exp(alpha_j*z)','proof':'|a(n)|<=omega(n)<=log(n)/log(2), but products of t distinct primes 1 mod 4 give a(n)=t (Dirichlet theorem ensures infinitude). An O(log n) finite exponential-polynomial sequence must be bounded: group roots lambda_j=exp(alpha_j), select the maximal modulus >1 and leading polynomial degree, divide by that growth and use Cesaro mean square of distinct unit phases to contradict convergence to zero. After removing roots >1, the same argument excludes degrees >=1 at modulus 1. The remaining terms are bounded. This contradicts unboundedness. No obstruction in other analytic classes is proved.','general_nonexistence_claim':False}
 elif positive:
  s=1 if n==5095 else -1
  identity=f'a(n)=n!{s:+d}*n, n>=0.';formula='Gamma(z+1)'+(' + z' if s==1 else ' - z')
  Fi={'exact':'Gamma(1+i)'+(' + i' if s==1 else ' - i'),'real':mp.nstr(g.real,42),'imag':mp.nstr(g.imag+s,42),'evaluation':'mpmath at 80 decimal digits, rounded to 42 significant digits; numerical value is supplemental, no certified error bound.'}
  domain='Single-valued meromorphic on C; holomorphic on D=C\\{-1,-2,...}, containing all n>=0 and i. No logarithm branch is required. Euler-integral t^z uses real log(t), t>0, initially Re(z)>-1.'
  calc=[math.factorial(j)+s*j for j in range(len(terms))]
  cls='Gamma plus signed linear polynomial; routine factorial continuation'
  proof='Gamma(1)=1 and Gamma(w+1)=w*Gamma(w) imply Gamma(n+1)=n! by induction for every n>=0. Adding the signed n term gives the OEIS definition exactly, including n=0.'
  exc='Offset 0; a(0)=1.'+(' For minus: a(1)=a(2)=0 are recovered exactly.' if s==-1 else ' a(1)=2 recovered exactly.')
  selection={'status':'distinguished_in_explicit_class','class':f'F holomorphic on D; residual G(x)=F(x)-({s})*x positive and log-convex for x>-1, G(0)=1, G(x+1)=(x+1)G(x).','proof':'Set f(t)=G(t-1) for t>0. It is positive and log-convex, f(1)=1 and f(t+1)=t*f(t). Bohr–Mollerup gives f(t)=Gamma(t). Identity theorem on connected D then gives F(z)=Gamma(z+1)+s*z throughout D. This is uniqueness only in the stated gamma-residual class; integer values alone are not unique.','reference':'https://dlmf.nist.gov/5.5#iv'}
  ev=[refs['gamma'],refs['selection']];score=1
 elif 5097<=n<=5099:
  if n==5097:
   calc=[(p-1)//2 for p in primes if p>=3][:len(terms)];identity='a(n)=(p_(n+1)-1)/2, where p_j is j-th prime, n>=1.'
  elif n==5098:
   calc=[(p-1)//4 for p in primes if p%4==1][:len(terms)];identity='a(n)=(p_(1 mod 4,n)-1)/4, sorted positive primes in residue 1 mod 4.'
  else:
   calc=[(p+1)//4 for p in primes if p%4==3][:len(terms)];identity='a(n)=(p_(3 mod 4,n)+1)/4, sorted positive primes in residue 3 mod 4.'
  cls='Affine transform of an ordered prime subsequence';exc='Offset 1; a(1)=1. Ordering/filtering is essential; continuous prime-count approximations do not recover the exact rank.'
  proof='Exact affine bijection with the defining ordered prime set gives the identity at every positive integer rank. No analytic inverse-rank mechanism or selection theorem has been established in this review.'
 elif n in (5100,5101):
  cmp=(lambda j:sigma(j)<2*j) if n==5100 else (lambda j:sigma(j)>2*j)
  calc=[j for j in range(1,max(terms)+1) if cmp(j)]
  typ='deficient' if n==5100 else 'abundant'
  identity=f'a(n)=min{{m>=1: Sum_{{j=1..m}}1_{{sigma(j){"<" if n==5100 else ">"}2*j}}=n}}, n>=1.'
  cls=f'Ordered {typ} integers; inverse arithmetic counting function'
  exc=f'Offset 1; a(1)={terms[0]}. Perfect numbers (sigma(j)=2*j) excluded. Strict inequality used.'
  proof='The counting function increases by one exactly at each qualifying integer, so its first attaining n is the nth qualifying integer. This exact discrete inverse is not a complex-index continuation. Abundant infinitude follows from multiples of 12; deficient infinitude from primes.'
 elif n in (5102,5103,5104):
  calc=None;cls=f'Extremal integral lattice determinant; minimum norm {n-5100}'
  identity=f'OEIS defining extremum: minimal determinant of n-dimensional norm {n-5100} lattice.'
  exc=f'Offset 0; a(0)=1. Only {len(terms)} exported terms supplied; finite data must not be treated as an all-dimension formula.'
  proof='No independent extremal-lattice theorem or coefficient-index formula verified. Conway–Sloane, Sphere Packings, Lattices and Groups p.180 is referenced but not accessed. Finite interpolation is excluded.'
  if n==5102:proof+=' OEIS labels eventual constancy; this alone does not supply an admissible all-index analytic formula handling the finite prefix.'
  if n==5103:proof+=' OEIS warns that the rational generating-function conjecture in Plouffe 1992 is almost certainly wrong; it is explicitly rejected here.'
 else:
  sign=1 if n<=5108 else -1
  cln=n-5104 if sign==1 else n-5108
  calc=[p for p in primes if p<=max(terms) and ((p in (2,3) and cln==1) or (p>3 and depth(p,sign)==cln))]
  identity=f'a(n) is the nth increasing prime of class {cln}{"+" if sign==1 else "-"}. For p>3 define h(2)=h(3)=0, h(p)=1+max({{h(q): q>3 prime, q|p{sign:+d}}} union {{0}}); h(p)={cln}. Include 2 and 3 specially in class 1.'
  cls='Recursively filtered ordered primes; Erdos–Selfridge class'
  exc=f'Offset 1; a(1)={terms[0]}. For the parent recursion only, 2 and 3 have depth 0; they occur specially in class 1 lists. Distinct prime factors suffice.'
  proof='The prime-factor class definition gives this exact recursive characterization. For p>3, each prime q>3 dividing p+1 or p-1 satisfies q<p, so recursion terminates. It generates the finite prefix exactly; no all-index analytic rank prescription or infinitude proof is claimed.'
  if n in (5105,5109):
   identity+=f' Equivalently, sorted prime values 2^u*3^v{(-1 if sign==1 else 1):+d}, u,v>=0.'
   ev=[refs['mersenne']]
 if calc is not None:assert calc==terms,(aid,calc,terms)
 ver={'type':'exact' if calc is not None else 'not_independently_verified','exported_terms_checked':len(terms) if calc is not None else 0,'range':[start,start+len(terms)-1] if calc is not None else None,'all_passed':calc==terms if calc is not None else None,'scope':'Finite exact checks supplement the stated structural argument; not proof of analytic continuation. Lattice extrema were not independently recomputed.'}
 rr={'oeis_identifier':aid,'sequence_identity':tags('N')[0],'mathematical_class':cls,'explicit_continuation_formula':formula,'analytic_domain_and_branches':domain,'F_i':Fi,'actual_offset':tags('O')[0],'exceptional_term_handling':exc,'integer_identity':identity,'transform_identity':transform,'derivation_proof_status':'rigorously_established' if positive else 'no_full_index_continuation_established','derivation':proof,'proof_references':ev,'integer_verification':ver,'uniqueness_status':selection['status'],'admissible_function_class':selection['class'],'selection_audit':selection,'restricted_class_obstruction':restricted,'literature_status':'known' if positive else 'unresolved','known_construction_status':'standard Gamma plus polynomial' if positive else 'Integer definitions/transforms documented; index-continuation literature unresolved.','exact_publication_evidence':{'status':'unverified','evidence':'No exact sequence-specific complex-index publication verified; standard Gamma construction documented in DLMF.' if positive else 'No exact full-index continuation publication verified within this bounded scope.','references':ev},'provisional_research_interest_score':score,'score_rationale':'Routine catalogue entry; Bohr–Mollerup characterization is standard, not a new theorem.' if positive else 'Unscored. Lack of formula or hits does not imply mathematical promise. No bounded substantial theorem route identified.','investigation_status':'complete' if positive else 'provisional','rigorous':positive,'distinguished':positive,'search_scope':{'queries':queries,'oeis_material':'Complete pinned entry definition, offset, formulas, references and programs read.','literature_depth':'DLMF properties and theorem read for Gamma cases; Mersenne primary PDF intro only; other searches are discovery-level, no full specialist novelty audit.','limitations':'Lattice book p.180 not accessed; primality-class and extremal-lattice theories not fully audited; no uniqueness claim beyond the explicit residual class.'},'novelty':'PROVISIONAL; no new mathematical result or novelty claimed','journal_viability':'Not a manuscript candidate. No submission recommendation.','retrieval_provenance':{'url':f'https://raw.githubusercontent.com/oeis/oeisdata/{COMMIT}/seq/A005/{aid}.seq','main_entry':f'https://oeis.org/{aid}','commit':COMMIT,'retrieved':'2026-11-10','sha256':hashlib.sha256(p.read_bytes()).hexdigest(),'retained_raw':f'sources/{aid}.seq'},'method_version':2,'scoring_policy_version':2}
 entries.append({'oeis':aid,'review_status':'SCREENED','continuation':'YES' if positive else 'NO','F_i':Fi,'literature':'YES' if positive else 'NO','literature_flag_scope':'Legacy known-construction flag; exact sequence-specific publication is separately unverified.' if positive else 'No index continuation source verified within bounded scope; not absence or novelty proof.','formula':formula,'branch_domain':domain,'evidence':proof,'novelty_triage':'routine' if positive else 'unresolved','journal_viability':'not a manuscript candidate','research_record':rr})
# Assert independent positive/negative and proof gates.
assert len(entries)==20
assert sum(e['continuation']=='YES' for e in entries)==2
stats={'scope':'This supplemental batch only; not reconciled with live master','screened':20,'block_size':20,'pending_in_block':0,'complete_audited':2,'provisional_investigations':18,'found':2,'rigorous':2,'distinguished':2,'no_continuation_found':18,'positive_proof_audits_pending':0,'restricted_class_obstructions':1,'new_manuscript_candidates':0,'frame_contribution_screened':'20/10000 newly screened','frame_contribution_complete_audited':'2/10000 newly complete','found_among_screened':'2/20','rigorous_among_screened':'2/20','rigorous_among_found':'2/2','distinguished_among_screened':'2/20','distinguished_among_found':'2/2','audit_backlog_in_batch':'18/20 remain provisional; zero positive proof audits pending','sample_caveat':'Entry-level proportions for a convenience accession frame. No random-sampling or family-independent inference.'}
ledger={'schema_version':2,'methodology_version':2,'scoring_policy_version':2,'run_date':'2026-11-10','mode':'supplemental_not_reconciled','master_access':'Library read/materialize routes and current version guards unavailable; original four identities untouched. Repository current snapshot explicitly historical, not a live master.','current_repo_snapshot':{'commit':'028a49f339062296d19eecbb05606c6061ddf275','historical_checkpoint_date':'2026-10-30','screened':4925,'pending':5075,'found':1257,'complete_audited':1053,'rigorous':1053,'distinguished':230,'positive_audits_pending':204,'missing_classifications':388,'earliest_pending':'A002560','earlier_gaps':106,'note':'Read from reports/checkpoint-summary.json at pinned current head; these are historical summary counts, not a freshly restored full checkpoint.'},'user_reported_recovery_baseline':{'as_of':'2026-11-07','screened':4945,'pending':5055,'found':1270,'complete_audited':1066,'rigorous':1066,'distinguished':232,'source':'User supplied saved-run receipt; source records unavailable this run. Do not combine into verified totals.'},'prior_supplement_receipts':[{'date':'2026-11-08','library_file_id':'libfile_7b0954a534108191bb6a98e4ee85a895','range':['A005052','A005071']},{'date':'2026-11-09','library_file_id':'libfile_42397df869dc819189af8615544d3047','range':['A005072','A005091']}],'survey_statistics':stats,'entries':entries,'run_history':[dict(stats,reviewed_range=['A005092','A005111'])],'ranked_research_candidates':{'new':[],'inherited_queue':'Preserved unchanged; repository October ranking and user-reported November priorities are distinct histories, not silently reconciled.','user_reported_leading_unresolved':['A000521','A000658'],'conditional_exploratory_lead':'A005041','next_action':'Recover latest full records before specialist follow-up. No priority promotions from this batch.'},'next_untouched_supplemental_cursor':'A005112','master_next_pending':None,'reconciliation':'Recover and checksum recovery and all supplements before merging, conflict-check accession records and specialist audits, preserve current guards and avoid double counting. Do not interpret count as accession boundary.','publication':'No posting, submission, or messages performed; no journal recommendation.'}
(R/'oeis-supplement-2026-11-10.json').write_text(json.dumps(ledger,indent=2,ensure_ascii=False))
(R/'literature-scope.json').write_text(json.dumps({'queries':queries,'primary_sources':refs,'depth':'No specialist novelty audit; primary sources used only within stated scope.'},indent=2))
def page(title,b):return '<!doctype html><html lang="en"><meta charset="utf-8"><meta name="viewport" content="width=device-width"><title>'+title+'</title><style>body{font:16px system-ui;max-width:1100px;margin:30px auto;padding:20px;background:#f8fafb;color:#18313d}td,th{border:1px solid #abc;padding:8px;text-align:left}table{border-collapse:collapse;width:100%}th{background:#dfebef}details{padding:10px;border-bottom:1px solid #abc}pre{white-space:pre-wrap;overflow-wrap:anywhere}a{color:#075e89}</style><h1>'+title+'</h1><p>November 10, 2026 · methodology 2 · scoring 2 · supplemental, awaiting reconciliation</p>'+b+'</html>'
b='<p>A005092–A005111: 20 screened, 2 routine rigorous continuations, 2 complete audits with explicit restricted-class selection, 18 provisional no-continuation-found outcomes. No manuscript candidate.</p><table><tr><th>OEIS / offset</th><th>Identity</th><th>Continuation / audit</th></tr>'
for e in entries:
 rr=e['research_record'];b+=f'<tr><td><a href="https://oeis.org/{e["oeis"]}">{e["oeis"]}</a><br>{rr["actual_offset"]}</td><td>{html.escape(rr["sequence_identity"])}</td><td>{e["continuation"]}; {rr["investigation_status"]}<br>{html.escape(e["formula"] or "No formula found; F(i)=null")}</td></tr>'
b+='</table><h2>Records, proofs and limitations</h2>'
for e in entries:b+='<details><summary>'+e['oeis']+'</summary><pre>'+html.escape(json.dumps(e['research_record'],indent=2,ensure_ascii=False))+'</pre></details>'
b+='<h2>Remaining work</h2><p>Next untouched saved supplemental cursor A005112. Earlier gaps (earliest A002560), 18 provisional analyses here, prior audit backlogs and recovery reconciliation remain. No updated master totals are asserted.</p>'
(R/'oeis-progress-supplement-2026-11-10.html').write_text(page('OEIS supplemental progress',b))
b='<table><tr><th>Metric — this batch only</th><th>Numerator / denominator</th></tr>'
for k,v in stats.items():b+='<tr><td>'+html.escape(k)+'</td><td>'+html.escape(str(v))+'</td></tr>'
b+='</table><p>Master unavailable. Historical repository snapshot (October 30): 4925/10000 screened, 5075 pending, 1053/10000 complete, 3872/4925 screened not complete; found 1257/4925; rigorous 1053/4925 and 1053/1257; distinguished 230/4925 and 230/1257; 204 positive proof audits pending. These are dated summary results, not current cumulative coverage.</p><p>User-reported November 7 recovery baseline: 4945/10000 screened, 5055 pending; source records not available this run. Neither prior supplement was materialized; no combined total calculated. Counts remain entry-level and method-versioned; no confidence intervals.</p>'
(R/'oeis-statistics-supplement-2026-11-10.html').write_text(page('OEIS supplemental statistics',b))
b='<p>No new ranked lead or manuscript candidate. A005095 and A005096 are routine Gamma-plus-polynomial constructions, each score 1/5, with standard Bohr–Mollerup selection after subtracting the signed linear term. Exact sequence-specific publication remains unverified; no novelty is inferred.</p><p>A005094 has a finite-exponential-polynomial obstruction only. A005102–A005104 remain provisional: source book p.180 not accessed, and finite lattice data do not justify interpolation. A005103 rational-GF conjecture is flagged unreliable by OEIS and was excluded.</p><p>All other records are unscored. Their divisor transforms, ordered-prime definitions or arithmetic inverses do not supply coefficient-index continuation. Prime-value heuristics are not infinitude proofs.</p><h2>Literature inspected</h2>'
for v in refs.values():b+='<p><a href="'+v['url']+'">'+html.escape(v['title'])+'</a>: '+html.escape(v['evidence'])+'</p>'
b+='<p>Scope: primary DLMF definitions/theorem and Mersenne PDF introduction; bounded formula/family/author searches. No specialist novelty audit completed. Inherited ranked histories remain separate; A000521/A000658 remain user-prioritized, A005041 conditional. No submission recommendation or policy clearance claimed.</p>'
(R/'oeis-candidates-supplement-2026-11-10.html').write_text(page('OEIS supplemental candidate review',b))
(R/'STATUS.md').write_text('''# Supplemental survey review — November 10, 2026

A005092–A005111: 20 newly screened, 2 found/rigorous/complete, 2 distinguished within explicit residual classes, 18 provisional no-continuation-found outcomes, 0 new manuscript candidates. All 20 definitions/offsets/formulas/references were read. Lattice extrema were not independently recomputed; their 3 rows remain provisional. Exact exported term checks and structural proofs are retained separately.

The two positives are routine Gamma(z+1) ± z; uniqueness uses Bohr–Mollerup only after subtracting the signed linear term. A005094 excludes finite exponential polynomials only. No general nonexistence or novelty is claimed.

Next saved supplemental cursor: A005112. All earlier gaps, prior audits and recovery reconciliation remain. No current cumulative total is asserted. The Library master identities could not be read or version-guarded. The repository's current October 30 historical view is left unchanged.

This directory is an independently auditable supplement, not a replacement for the historical checkpoint. Reconcile recovery and prior supplements with conflict checks before computing new master totals. Methodology 2 / scoring 2. No public release or submission.
''')
print(json.dumps(stats,indent=2));print('exact finite terms checked',sum(e['research_record']['integer_verification']['exported_terms_checked'] for e in entries));print('Gamma(i)',mp.nstr(g,45))
