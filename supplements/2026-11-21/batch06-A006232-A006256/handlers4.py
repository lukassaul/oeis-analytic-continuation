if lo>=6132:
 candidates={6152,6153,6154}&set(S);failed={6140}&set(S)
 pending={6142,6143,6144}&set(S)
 pending_records=[dict(oeis=S[k]['a'],review_status='PENDING',reason='Definition says only certain self-avoiding walks; precise Table I sector definition not available in pinned export. Primary Beyer-Wells DOI10.1016/0097-3165(72)90024-6 publisher page403; no mathematical screen counted.',actual_offset=S[k]['offset'],first_terms=S[k]['terms'][:8],source_path='sources/'+S[k]['a']+'.seq') for k in sorted(pending)]
 for k in pending:del S[k]
 add(6134,'(1/pi)*Integral(theta=0..pi, ((4*cos(theta)^2)^(z+1)-1)/(4*cos(theta)^2-1) dtheta), value at4*cos(theta)^2=1 defined as z+1','compact geometric-sum moment','Holomorphic Re(z)>-1; positive base uses real log; removable base1; base0 measure zero.','compact-moments')
 add(6137,'1+z/2+9*z^2/2','polynomial','Entire, no branches.','defining-polynomial')
 add(6138,'((2-rminus)*exp(z*log(rplus))+(rplus-2)*exp(z*(log(-rminus)+i*pi)))/sqrt(13), rplus=(1+sqrt(13))/2, rminus=(1-sqrt(13))/2','Binet','Entire; upper negative logarithm, positive root real log.','generalized-initials')
 add(6139,'(1/pi)*Integral(theta=0..pi, exp(z*L(2+2*sqrt(2)*cos(theta))) dtheta), L(y)=log(y) for y>0, log(-y)+i*pi for y<0','signed compact moment','Holomorphic Re(z)>-1; fixed upper negative log; omit simple-zero points of measure zero.','compact-moments')
 if 6148 in S:
  numerator='x^20-x^19+4*x^18+9*x^17+23*x^16+39*x^15+90*x^14+131*x^13+204*x^12+238*x^11+252*x^10+238*x^9+204*x^8+131*x^7+90*x^6+39*x^5+23*x^4+9*x^3+4*x^2-x+1'
  add(6148,f'Sum(lambda in {{1,-1,exp(2*pi*i/3),exp(-2*pi*i/3),i,-i}}, Sum(j=1..m_lambda, c(lambda,j)*Product(h=1..j-1,(z+h))/(j-1)!*exp(z*Log(lambda)))); R(x)=({numerator})/((1-x^4)^3*(1-x^3)^4*(1-x^2)^3*(1-x)^6); m=(16,6,4,4,3,3) in above order; H_lambda(x)=(1-lambda*x)^m_lambda*R(x); c(lambda,j)=(-1/lambda)^(m_lambda-j)*H_lambda^({{m_lambda-j}})(1/lambda)/(m_lambda-j)!','proper rational repeated poles','Entire; fixed principal logs of roots of unity, Log(-1)=i*pi. H evaluated by removable limit.','repeated-rational')
 for k,m,C in [(6149,3,720),(6150,4,3628800),(6151,5,1316818944000)]:
  add(k,f'{C}*Product(j=0..{m-1},Gamma(2*z+2*j+1))/Product(j=0..{2*m-1},Gamma(z+j+1))','Gamma factorial product','Holomorphic Re(z)>-1/2; meromorphic globally, no branches.','dyck-gamma')
  if k in S:
   import math
   for n0,v in enumerate(S[k]['terms'][:5]):
    val=s.Integer(C)
    for j in range(m):val*=math.factorial(2*n0+2*j)
    for j in range(2*m):val/=math.factorial(n0+j)
    assert val==v,(k,n0)
   checks[k]=5
 add(6155,'Sum(k=0..infinity, Integral(t=0..infinity, exp(-2*t)*t^k*(t+k)^z/k! dt))','positive continuous Mellin mixture','Holomorphic Re(z)>-1; t+k positive except zero endpoint, real logarithm.','laplace-mixture')
 add(6157,'(2*z-1)*Gamma(z+1)/6','Gamma factorial','Holomorphic Re(z)>-1; no branches, actual offset2.','gamma')
 add(6172,'1+(exp((2*z+1)*log(phi))-exp((2*z+1)*(log(1/phi)+i*pi)))/sqrt(5)+exp(i*pi*z)*(exp(z*log(phi))+exp(z*(log(1/phi)+i*pi))), phi=(1+sqrt(5))/2','nested Binet','Entire; all occurrences of negative golden root fixed upper Log(-1/phi)=log(1/phi)+i*pi.','nested-binet')
 verification_seconds=time.time()-t0
