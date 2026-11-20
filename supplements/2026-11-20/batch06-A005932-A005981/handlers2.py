candidates.update({5802,5818})
# Rational source identities and exact recurrence handlers.
for n in [5783,5784,5785,5813]:
 if n in S:
  f=S[n]['F'].split('G.f.: ')[1].split('\n')[0].split('. -')[0].strip().rstrip('.');h=sp.sympify(f.replace('^','**'));num,den=sp.fraction(h);assert sp.degree(num,x)<sp.degree(den,x) and den.subs(x,0)!=0
  positive(n,'R_H(z), H(x)='+f,'Entire C; reciprocal-root logsArg(-pi,pi], repeated-pole polynomials retained.','rational','Proper rational Molien/cover coefficient transform')
  pp=sp.Poly(sp.expand(num),x);qq=sp.Poly(sp.expand(den),x);v=[]
  for k in range(5):v.append((pp.nth(k)-sum(qq.nth(j)*v[k-j] for j in range(1,k+1)))/qq.nth(0))
  ck(n,v)
for n,k in [(5789,3),(5790,4),(5791,5)]:positive(n,f'Product_{{j=0..{k-1}}} j! * Gamma({k}*z+1)/Product_{{j=0..{k-1}}} Gamma(z+j+1)',f'Meromorphic C; holomorphic Re z>-1/{k}; standard Gamma.','gamma','Fixed-dimensional Catalan Gamma quotient')
positive(5799,'Integral_R exp(z*log((1+t^2)/2))/(2*cosh(pi*t/2)) dt','Entire C; real positive-base logarithm, exponential measure tails.','secant','Positive shifted secant-square moments')
positive(5800,'Integral_R exp(z*log(t^2*(1+t^2)^2/36))/(2*cosh(pi*t/2)) dt','Holomorphic Re z>-1/2; real positive log except integrable quadraticzero att0.','secant','Polynomial secant moments')
positive(5803,'exp(z*log(2))-2*z','Entire C; real log2, includesa0=1.','exponential','Exponential polynomial')
positive(5807,'(5*z+4)*Gamma(2*z+1)/(Gamma(z+1)*Gamma(z+3))','Meromorphic C; holomorphic Re z>-1/2; standard Gamma.','gamma','Adjacent Catalan Gamma sum')
for n,k in [(5809,3),(5810,4)]:positive(n,f'Gamma({k}*z+1)/(Gamma(z+1)*Gamma({k-1}*z+1))',f'Meromorphic C; holomorphic Re z>-1/{k}, includesi; standard Gamma.','gamma','Scaled central binomial Gamma quotient')
positive(5817,'(1+cos(pi*z))/2*C(z/2)*C(z/2+1)+(1-cos(pi*z))/2*C((z+1)/2)^2, C(w)=Gamma(2*w+1)/(Gamma(w+1)*Gamma(w+2))','Meromorphic C; holomorphic Re z>-1; both paritysectors regular at0, standard Gamma.','catalan-parity','Catalan parity product')
more={5822:'x*(1-x^2)*(x^4+x^3-x^2+x+1)/(x^8-4*x^6-x^4-4*x^2+1)',5824:'-x*(2*x+1)*(x-1)/(1-5*x^2+2*x^4)'}
for n in [5825,5826,5827]:
 if n in S:
  q=1-5*x+10*x**3-4*x**4;p=sp.Poly(sp.expand(q*sum(v*x**j for j,v in enumerate(S[n]['terms'][:4]))),x);more[n]=str(sum(p.nth(j)*x**j for j in range(4))/q)
for n,f in more.items():
 if n in S:
  positive(n,'R_H(z), H(x)='+f,'Entire C; fixed Arg(-pi,pi] root logarithms; repeated-pole terms allowed.','recurrence','Defining finite recurrence / proper rational')
  h=sp.cancel(sp.sympify(f.replace('^','**')));num,den=sp.fraction(h);assert sp.degree(num,x)<sp.degree(den,x);p=sp.Poly(num,x);q=sp.Poly(den,x);v=[]
  for j in range(5):v.append((p.nth(j)-sum(q.nth(k)*v[j-k] for k in range(1,j+1)))/q.nth(0))
  ck(n,v)
positive(5828,'cosh(log(4+sqrt(15))*exp(z*log(2)))','Entire C; acosh4=log(4+sqrt15)>0, real log2.','chebyshev','Chebyshev nonlinear iteration')
def cat(k):return comb(2*k,k)//(k+1)
for n in S:
 if 5789<=n<=5791:
  k=n-5786;ck(n,[prod(factorial(j) for j in range(k))*factorial(k*m)//prod(factorial(m+j) for j in range(k)) for m in range(5)])
 if n in(5799,5800):
  ev=lambda j:int((-1)**j*sp.euler(2*j));ck(n,[Q(sum(comb(m,j)*ev(j) for j in range(m+1)),2**m) if n==5799 else Q(sum(comb(2*m,j)*ev(m+j) for j in range(2*m+1)),36**m) for m in range(5)])
 if n==5803:ck(n,[2**m-2*m for m in range(5)])
 if n==5807:ck(n,[cat(m)+cat(m+1) for m in range(5)])
 if n in(5809,5810):ck(n,[comb((n-5806)*m,m) for m in range(5)])
 if n==5817:ck(n,[cat((m+1)//2)*cat(m//2+1) for m in range(5)])
 if n==5828:
  v=[4]
  for j in range(4):v.append(2*v[-1]**2-1)
  ck(n,v)
