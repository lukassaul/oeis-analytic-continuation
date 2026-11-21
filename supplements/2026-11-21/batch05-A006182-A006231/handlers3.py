if lo>=6082:
 candidates={6083,6084,6085}&set(S);failed={6123}&set(S)
 add(6088,'exp(log(2)*z*(z+1)/2)*QPochhammer(-1,1/2,infinity)/QPochhammer(-exp(-z*log(2)),1/2,infinity)','q-product','Holomorphic strip |Im(z)|<pi/log(2), hence all actual n>=0 and i; log2 real.','q-products')
 if 6090 in S:
  Q=(1+x)**6-x**6;assert s.gcd(Q,s.diff(Q,x))==1 and Q.subs(x,0)!=0
  add(6090,'-Sum(rho: (1+rho)^6-rho^6=0, exp(-z*Log(rho))/(rho*6*((1+rho)^5-rho^5)))','proper rational spectral','Entire; fixed principal Log(rho), negative real roots take upper argument+pi.','proper-rational')
 add(6091,'exp(z*Log(z))-z+1','self power','Principal slit plane C minus (-infinity,0], Log argument(-pi,pi); contains i and every actual n>=1.','self-power')
 fixed={6095:(2,2),6096:(2,3),6097:(2,4),6100:(3,2),6101:(3,3),6102:(3,4),6105:(4,2),6106:(4,3),6107:(4,4),6110:(2,5),6111:(5,2),6112:(5,3),6113:(5,4)}
 def gaussian(N,K,Q):
  out=s.Integer(1)
  for j in range(K):out*=s.Rational(Q**(N-j)-1,Q**(K-j)-1)
  return out
 for k,(q,m) in fixed.items():
  add(k,f'Product(j=0..{m-1}, (exp((z-j)*log({q}))-1)/({q}^({m}-j)-1))','fixed Gaussian binomial','Entire; fixed positive base uses real logarithm.','gaussian-binomial')
  if k in S:
   for j,v in enumerate(S[k]['terms'][:5]):assert gaussian(S[k]['start']+j,m,q)==v,(k,j)
   checks[k]=5
 for k,q in [(6098,2),(6103,3),(6108,4),(6114,5)]:
  add(k,f'exp(log({q})*z^2)*QPochhammer(exp(-(z+1)*log({q})),1/{q},infinity)^2/(QPochhammer(1/{q},1/{q},infinity)*QPochhammer(exp(-(2*z+1)*log({q})),1/{q},infinity))','central Gaussian q-product','Holomorphic Re(z)>-1/2, positive-base real logarithm; denominator zero-free.','q-products')
  if k in S:
   for j,v in enumerate(S[k]['terms'][:5]):assert gaussian(2*j,j,q)==v
   checks[k]=5
 for k,q in [(6099,2),(6104,3),(6109,4),(6115,5)]:
  E=f'exp(log({q})*z^2/4)*QPochhammer(exp(-(z/2+1)*log({q})),1/{q},infinity)^2/(QPochhammer(1/{q},1/{q},infinity)*QPochhammer(exp(-(z+1)*log({q})),1/{q},infinity))'
  O=f'exp(log({q})*(z^2-1)/4)*QPochhammer(exp(-(z+1)*log({q})/2),1/{q},infinity)*QPochhammer(exp(-(z+3)*log({q})/2),1/{q},infinity)/(QPochhammer(1/{q},1/{q},infinity)*QPochhammer(exp(-(z+1)*log({q})),1/{q},infinity))'
  add(k,f'(1+cos(pi*z))/2*({E})+(1-cos(pi*z))/2*({O})','parity Gaussian q-product','Holomorphic Re(z)>-1; both sectors regular at0, positive-base real logs.','q-products')
  if k in S:
   for j,v in enumerate(S[k]['terms'][:5]):assert gaussian(j,j//2,q)==v
   checks[k]=5
 add(6124,'3+z/2+7*z^2/2','polynomial','Entire, no branches.','defining-polynomial')
 add(6125,'exp(log(2)*z*(z-1)/2)','quadratic exponential','Entire; log2 real.','self-power')
 add(6127,'exp(z*log(2))+z','exponential polynomial','Entire; log2 real.','self-power')
 add(6129,'Integral(t=-infinity..infinity, exp(-(t+log(2)/2)^2/(2*log(2)))/sqrt(2*pi*log(2))*exp(z*L(exp(t)-1)) dt), L(y)=log(y) for y>0, log(-y)+i*pi for y<0','signed lognormal Mellin','Holomorphic Re(z)>-1; split integral at t0, fixed upper negative log, singleton t0 omitted (measure zero).','signed-lognormal')
 for k,c in [(6130,3),(6131,4)]:
  d=1+4*c
  add(k,f'(exp((z+1)*log((1+sqrt({d}))/2))-exp((z+1)*(log((sqrt({d})-1)/2)+i*pi)))/sqrt({d})','Binet','Entire; positive root log real, negative root upper logarithm.','generalized-binet')
 verification_seconds=time.time()-t0
