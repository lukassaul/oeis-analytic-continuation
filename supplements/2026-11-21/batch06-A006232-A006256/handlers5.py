if lo>=6182:
 candidates={6183,6198,6199,6200,6217,6223,6228,6231}&set(S);failed=set()
 pending_records=[dict(oeis=S[k]['a'],review_status='PENDING',reason=reason,actual_offset=S[k]['offset'],first_terms=S[k]['terms'][:8],source_path='sources/'+S[k]['a']+'.seq') for k,reason in [(6182,'Deficiencies statistic not precisely specified in export; need Colbourn-Rosa definition.'),(6188,'Trivalent-cycle extremum parameter not specified precisely; no formula/code, need Entringer-Slater definition.'),(6219,'Only says from descending subsequences; exact statistic absent, need Pilpel source.'),(6220,'Only says from descending subsequences; exact statistic absent, need Pilpel source.')] if k in S]
 for e in pending_records:del S[int(e['oeis'][1:])]
 add(6185,'Sum(r=0..5, p_r(z)/6*Sum(j=0..5, exp(2*pi*i*j*(z-r)/6))), p_0=p_2=z*(z+1)/6, p_1=p_3=z*(z-1)/6, p_4=(z^2+z+4)/6, p_5=(z^2-z+16)/6','quadratic quasipolynomial','Entire; explicit finite Fourier exponentials, no branch ambiguity.','six-fourier')
 for k,num in [(6189,'(1-x)*(1-2*x)'),(6191,'x*(1-2*x)'),(6192,'x*(1-x^2)')]:
  if k in S:
   q=(1-x+x*x)*(1-3*x-x*x);assert s.gcd(q,s.diff(q,x))==1 and q.subs(x,0)!=0
   add(k,f'-Sum(rho: Q(rho)=0, N(rho)*exp(-z*Log(rho))/(rho*Qprime(rho))), N(x)={num}, Q(x)=(1-x+x^2)*(1-3*x-x^2)','proper rational spectral','Entire; fixed principal root logarithms, negative real roots upper argument+pi.','proper-rational-numerator')
   gf=s.sympify(num,locals={'x':x})/q
   coeff=s.series(gf,x,0,S[k]['start']+5).removeO().expand()
   for j,v in enumerate(S[k]['terms'][:5]):assert coeff.coeff(x,S[k]['start']+j)==v,(k,j)
   checks[k]=5
 add(6190,'(exp(z*log((3+sqrt(13))/2))-exp(z*(log((sqrt(13)-3)/2)+i*pi)))/sqrt(13)','Binet','Entire; upper negative log and real positive log.','bronze-binet')
 E='E(w)=exp((w+2)*log(2))*Gamma(w+1)/exp((w+1)*log(pi))*((1+cos(pi*w))/2*DirichletBeta(w+1)+(1-cos(pi*w))/2*(1-exp(-(w+1)*log(2)))*Zeta(w+1)); value atw0 by removable limit1'
 add(6212,'E(z+2)-E(z), '+E,'Euler-shift parity','Holomorphic Re(z)>-1/2; removable z0; real logs2 andpi, entire Dirichlet beta.','euler-shifts')
 add(6216,'3*E(z+2)-E(z), '+E,'Euler-shift parity','Holomorphic Re(z)>-1/2; removable z0; real logs2 andpi.','euler-shifts')
 add(6221,'34*z^3+51*z^2+27*z+5','polynomial','Entire, no branches.','defining-polynomial')
 add(6222,'11*z^2+11*z+3','polynomial','Entire, no branches.','defining-polynomial')
 add(6230,'7-6*exp((z-2)*log(2))+2*exp((z-2)*log(3))','fixed Stirling exponential polynomial','Entire; real positive-base logarithms, actual offset4.','stirling-fixed')
 literature_overrides={k:dict(exact_publication_evidence=dict(url='https://arxiv.org/pdf/0706.2421',publication='Bau-Sen Du, Fibonacci Quarterly27(1989),116–124, arXiv0706.2421v1',scope='Theorems1,4,5; Remarks1–2 and Tables1–2 on PDFpp2–7; definitions and integer dynamical/divisor identities only, no index-continuation theorem located or searched deeply.'),search_scope='Pinned OEIS plus bounded reading of Du primary definitions/remarks/tables; no exact complex-index formula/literature novelty audit.') for k in range(6207,6212) if k in S}
 candidate_overrides={6228:dict(formula='2^(z-2)*(exp(pi/2)-exp(i*pi*z)*exp(-pi/2))*Gamma((z-i)/2)*Gamma((z+i)/2)/pi',domain='Meromorphic C; uncancelled pole at i, so fails current target-domain gate.',proof='Step2 recurrence and exact base0,1 establish integer identity. At i, prefactor exp(pi/2)-exp(-3*pi/2) nonzero; Gamma((z-i)/2) has simple pole.')}
 verification_seconds=time.time()-t0
