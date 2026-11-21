if lo>=6232:
 candidates={6239,6240}&set(S);failed=set();pending_records=[];literature_overrides={};candidate_overrides={}
 for k,f,dom,proof in [(6234,'z*exp((z-4)*log(3))','Entire; log3 real.','elementary-exp'),(6235,'z/2*(-2+exp(z*log(2-sqrt(3)))+exp(z*log(2+sqrt(3))))','Entire; both positive roots use real logs.','source-exp'),(6236,'exp((z-2)*Log(z)+(z-1)*Log(z+2))','C minus(-infinity,0]; principal logarithms, includes actual n>=1 and i.','source-exp'),(6237,'exp((exp(z*log(2))-1-z)*log(2)+Sum(k=1..infinity, binomial(z,k)*log(k)))','Holomorphic Re(z)>-1; binomial polynomial product/k!, series ordered k increasing, logs positive integers real.','newton-log'),(6252,'Integral(t=0..infinity, exp(-t)*Gamma(t+1)/Gamma(t-z+1) dt)','Entire in z; ordinary Gamma and entire reciprocal Gamma, no branches.','exponential-factorial'),(6253,'(2*exp(i*pi*z)+exp((z+1)*log(2-sqrt(3)))+exp((z+1)*log(2+sqrt(3))))/6','Entire; upper parity log and real positive-base logs.','source-exp'),(6256,'Gamma(3*z+2)/(Gamma(z+1)*Gamma(2*z+2))*hypergeom([1,-z],[2*z+2],-2)','Holomorphic Re(z)>-1/2; Gauss2F1 principal analytic continuation in argument along negative axis to-2, away from[1,infinity); no Gamma numerator poles.','gauss-binomial')]:
  add(k,f,'routine structural function',dom,proof)
 if 6238 in S:
  q=x**4-15*x**3+32*x*x-15*x+1;assert s.gcd(q,s.diff(q,x))==1
  add(6238,'-Sum(rho: Q(rho)=0, rho*(1-rho^2)*exp(-z*Log(rho))/(rho*Qprime(rho))), Q(x)=x^4-15*x^3+32*x^2-15*x+1','proper rational spectral','Entire; fixed principal root logarithms, negative roots upper log.','proper-rational-numerator')
 for k,b in [(6242,'5+2*sqrt(6)'),(6243,'99+70*sqrt(2)')]:
  add(k,f'exp(exp((z-1)*log(3))*log({b}))+exp(-exp((z-1)*log(3))*log({b}))','Chebyshev cubic iteration','Entire nested exponential; log3 and algebraic base real positive.','cubic-iteration')
 if 6244 in S:
  rp=49+20*s.sqrt(6);rm=49-20*s.sqrt(6);c=s.Rational(1,16);u=1-c;v=91-c;C=s.simplify((v-rm*u)/(rp-rm));E=s.simplify((rp*u-v)/(rp-rm))
  add(6244,f'1/16+({C})*exp((z-1)*log(49+20*sqrt(6)))+({E})*exp((z-1)*log(49-20*sqrt(6)))','inhomogeneous Binet','Entire; positive reciprocal roots, real logarithms.','recurrence')
 # Small exact indexing diagnostics for new reused families.
 import math
 for k,f in [(6234,lambda j:s.Rational(j)*3**s.Integer(j-4)),(6237,lambda j:2**(2**j-1-j)*s.prod(s.Integer(k)**math.comb(j,k) for k in range(1,j+1))),(6256,lambda j:sum(2**k*math.comb(3*j+1,j-k) for k in range(j+1)))]:
  if k in S:
   for j,v in enumerate(S[k]['terms'][:5]):assert f(S[k]['start']+j)==v,(k,j)
   checks[k]=5
 verification_seconds=time.time()-t0
