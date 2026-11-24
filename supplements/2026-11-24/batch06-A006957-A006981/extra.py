add(6789,'<e1,exp(z*log(J))e1>=Integral(lambda>0,exp(z*log(lambda))dmu(lambda)); J_jj=j, J_(j,j+1)=J_(j+1,j)=1, selfadjoint on Dom(diag(j)); mu=e1 spectral measure','Entire; spectrum bounded below bydelta>0, real spectral log; all positive integer moments finite, negativepowers bounded.','jacobi-moment')
if lo<=6789<=hi:
 v=[1]+[0]*9;vals=[]
 for k in range(8):
  vals.append(v[0]);v=[(j+1)*v[j]+(v[j-1] if j else 0)+(v[j+1] if j+1<len(v) else 0) for j in range(len(v))]
 raw=(R/'sources'/'A006789.seq').read_text();terms=[int(t) for l in raw.splitlines() if l.startswith('%S') for t in l[11:].strip(',').split(',') if t];assert vals==terms[:8];checks[6789]=8
add(6846,'Integral(y=0..infinity,exp(2*z*log(y))*(sech(pi*(y-sqrt(3)/2))+sech(pi*(y+sqrt(3)/2))))','Holomorphic Re z>-1/2; logy real forpositivey.','secant-moment')
add(6849,'C(z)/2+(1-cos(pi*z))*C((z-1)/2)/4; C(w)=exp(w*log(3))*Gamma(2*w+1)/(Gamma(w+1)*Gamma(w+2))','Holomorphic C excluding {0,-1/2,-1,-3/2,...}; includesactualn>=1 andi; log3real.','gamma-parity')
add(6857,'binom_poly(z+4,4)*binom_poly(z+5,4)/5; binom_poly(w,k)=Product(j=0..k-1,w-j)/k!','Entire finite polynomial.','polynomial')
add(6858,'(z+1)*Product(j=0..4,2*z+4-j)/1440','Entire finite polynomial.','polynomial')
add(6859,'(z+1)*(z+2)^2*(z+3)^2*(z+4)*(2*z+3)*(2*z+5)*(2*z+7)/15120','Entire finite polynomial.','polynomial')
for n,num,q in [(6864,'x^2','1-2*x-2*x^2+2*x^3-x^4'),(6865,'x*(1+3*x)','1-11*x-2*x^3')]:
 add(n,f'Sum(r:Q(r)=0,-P(r)/(r*Qprime(r))*exp(-z*Log(r))); P(x)={num}, Q(x)={q}; all distinct roots used','Entire; nonzero simple roots, principal Log(r) fixed individually including upper negative-real log.','rational-simple')
add(6882,'exp(z*log(2)/2+sin(pi*z/2)^2*log(2/pi)/2)*Gamma(z/2+1)','Holomorphic Re z>-2; log2 andlog(2/pi) real.','double-factorial')
for n,sg in [(6896,-1),(6898,1)]:
 add(n,f'Integral(t in R,exp(z*log(1+exp(t)))*exp(-(t-({sg})*log(2)/2)^2/(2*log(2)))/sqrt(2*pi*log(2)) dt)','Entire; real t and positive1+exp(t) real logarithm.','lognormal-shift')
add(6902,'Gamma(2*z+1)/Gamma(z+1)*1F1(-z;z+1;1)','Holomorphic Re z>-1/2; lowerparameter z+1 nevernonpositiveinteger; no variablepowerbranch.','hypergeometric')
add(6904,'(7*exp((z-4)*log(2))+exp(i*pi*(z-4))*(3*(z-4)+2))/9','Entire; real log2 anduppernegative log=i*pi, actualoffset4.','shifted-binet')
if lo<=6857<=hi:
 x=s.symbols('x');z=s.symbols('z');forms={6857:s.prod(z+4-j for j in range(4))*s.prod(z+5-j for j in range(4))/(math.factorial(4)**2*5),6858:(z+1)*s.prod(2*z+4-j for j in range(5))/1440,6859:(z+1)*(z+2)**2*(z+3)**2*(z+4)*(2*z+3)*(2*z+5)*(2*z+7)/15120,6904:(7*2**(z-4)+(-1)**(z-4)*(3*(z-4)+2))/9}
 for n,p,q in [(6864,x*x,1-2*x-2*x*x+2*x**3-x**4),(6865,x*(1+3*x),1-11*x-2*x**3)]:
  assert s.gcd(q,s.diff(q,x))==1 and q.subs(x,0)!=0
  poly=s.series(p/q,x,0,12).removeO();forms[n]=lambda k,poly=poly:poly.coeff(x,k)
 for n in [6882,6896,6898,6902]:
  if n==6882:f=lambda k:s.factorial2(k) if k else 1
  elif n==6902:f=lambda k:s.factorial(2*k)*sum((-1)**j*s.binomial(k,j)/s.factorial(k+j) for j in range(k+1))
  else:f=lambda k,n=n:sum(s.binomial(k,j)*2**(j*(j+(-1 if n==6896 else 1))//2) for j in range(k+1))
  forms[n]=f
 for n,f in forms.items():
  raw=(R/'sources'/f'A{n:06}.seq').read_text();st=int(next(l[11:] for l in raw.splitlines() if l.startswith('%O')).split(',')[0]);vals=[int(t) for l in raw.splitlines() if l.startswith('%S') for t in l[11:].strip(',').split(',') if t][:6]
  for k,v in enumerate(vals,st):assert (f(k) if callable(f) else f.subs(z,k))==v,(n,k,v)
  checks[n]=len(vals)
add(6918,'(z+2)*(2*z*(z+4)-3*exp(i*pi*z)+3)/48','Entire finite exponentialpolynomial; log(-1)=i*pi.','cubic-parity')
if lo<=6918<=hi:
 vals=[0,1,2,5,8,14];assert [(k+2)*(2*k*(k+4)-3*(-1)**k+3)//48 for k in range(6)]==vals;checks[6918]=6
for n,m in [(6974,5),(6975,6),(6976,7)]:
 add(n,f'exp(z*log(2))*(binom_poly(z+{m-1},{m-1})-binom_poly(z+{m-2},{m-1})/2); binom_poly(w,k)=Product(j=0..k-1,w-j)/k!','Entire finite polynomial timesexp(zlog2); real log2.','repeated-two-pole')
for n,m in [(6979,5),(6980,6)]:
 add(n,f'Sum(r:Q(r)=0,-r^{m}/(r*Qprime(r))*exp(-z*Log(r))); Q(x)=(1-Sum(j=1..{m-1},x^j))*(1-Sum(j=1..{m},x^j))','Entire; distinct nonzero roots, eachprincipalLogfixed includinguppernegative-real branch.','rational-simple')
if lo<=6974<=hi:
 x=s.symbols('x');
 for n,m in [(6974,5),(6975,6),(6976,7),(6979,5),(6980,6)]:
  if n<6979:p=1-x;q=(1-2*x)**m
  else:p=x**m;q=(1-sum(x**j for j in range(1,m)))*(1-sum(x**j for j in range(1,m+1)));assert s.gcd(q,s.diff(q,x))==1 and q.subs(x,0)!=0
  poly=s.series(p/q,x,0,12).removeO();raw=(R/'sources'/f'A{n:06}.seq').read_text();st=int(next(l[11:] for l in raw.splitlines() if l.startswith('%O')).split(',')[0]);vals=[int(t) for l in raw.splitlines() if l.startswith('%S') for t in l[11:].strip(',').split(',') if t][:6]
  assert [poly.coeff(x,k) for k in range(st,st+6)]==vals;checks[n]=6
