x=s.symbols('x');z=s.symbols('z')
# Full proper rational coefficient handler, including repeated poles.
def rat(n,N,Q,shift=0):
 N=s.sympify(N,locals={'x':x});Q=s.sympify(Q,locals={'x':x});assert s.degree(N,x)<s.degree(Q,x)
 f=f'Sum(r: Q(r)=0, Sum(j=1..m_r, c(r,j)*binomial(z-{shift}+j-1,j-1)*exp(-(z-{shift})*Log(r)))); Q(x)={Q}; N(x)={N}; H_r(x)=(1-x/r)^m_r*N(x)/Q(x); c(r,j)=(-r)^(m_r-j)*H_r^(m_r-j)(r)/(m_r-j)!'
 add(n,f,'Entire; binomial has fixed nonnegative lower index; Log(r)=log|r|+i*Arg(r), Arg in(-pi,pi], including upper negative log.','rational')
 # Recurrence expansion exact sample diagnostics only.
 raw=(R/'sources'/f'A{n:06}.seq').read_text().splitlines();vals=[int(t) for l in raw if l[:2] in ['%S','%T','%U'] for t in l[11:].strip(',').split(',') if t];off=int(next(l[11:] for l in raw if l.startswith('%O')).split(',')[0]);k=6;nn=s.Poly(N,x);qq=s.Poly(Q,x);v=[]
 for i in range(max(0,off-shift)+k):v.append(s.cancel((nn.nth(i)-sum(qq.nth(j)*v[i-j] for j in range(1,min(i,qq.degree())+1)))/qq.nth(0)))
 assert v[off-shift:off-shift+k]==vals[:k],(n,v,vals[:k]);checks[n]=k
for n,N,Q in [(6451,'x*(-2-3*x+2*x**2+x**3)','(x-1)*(x**2+2*x-1)*(x**2-2*x-1)'),(6452,'1+x-4*x**2-2*x**3','(1-2*x-x**2)*(1+2*x-x**2)'),(6458,'x*(6*x**4+2*x**3+x+2)+1','(x-1)**2*(3*x-1)*(2*x**2*(x+1)-1)'),(6478,'x**3','(1-x)*(1-x-x**2)**2')]:rat(n,N,Q)
for n,c,g in [(6438,4,True),(6442,5,False)]:add(n,('Gamma(z+1)*' if g else '')+f'Integral(theta=0..pi, exp(z*log({c}+sqrt({c*c-1})*cos(theta))))/pi','Moment factor entire by positive base bounded away from0; log real; '+('exclude z=-1,-2,... for Gamma; domain contains all n>=0 and i.' if g else 'domain C.'),'legendre-moment')
add(6446,'Sum(r=1..3, E_r(z)*k_r(z)*(k_r(z)+r-1)); E_r(z)=Sum(j=0..2,exp(2*pi*i*j*(z-r)/3))/3; k_r(z)=(z+3-r)/3','Entire; finite Fourier polynomials.','triple-block')
add(6454,'B(z)*(B(z)+1)/2; B is continuation in A006451 of this batch','Entire, fixed branches inherited from6451.','composition')
add(6457,'(1+cos(pi*z))/2*(14*exp(z*log(2))-34*exp(z*log(2)/2)+4*z+21)+(1-cos(pi*z))/2*(14*exp(z*log(2))-48*exp((z-1)*log(2)/2)+4*z+21)','Entire; log2 real.','parity')
for n,f in [(6468,'z*(z+1)*(z+2)*(2*z**3+33*z**2+142*z+123)/360'),(6469,'z*(474+1247*z+1215*z**2+545*z**3+111*z**4+8*z**5)/360'),(6470,'z*(z+1)**2*(z+2)*(z+3)/24'),(6471,'z*(z+2)**2*(3240+10158*z+11777*z**2+6400*z**3+1770*z**4+242*z**5+13*z**6)/60480')]:
 add(n,f,'Entire polynomial.','polynomial'); raw=(R/'sources'/f'A{n:06}.seq').read_text();vals=[int(v) for l in raw.splitlines() if l.startswith('%S') for v in l[11:].strip(',').split(',') if v];assert [s.sympify(f).subs(z,j) for j in range(1,7)]==vals[:6];checks[n]=6
add(6472,'Gamma(z+1)*Gamma(z)*exp((1-z)*log(2))','Holomorphic C excluding nonpositive integers; contains actual n>=1 and i; real log2.','gamma')
add(6473,'Gamma(z*(z-1)/2+1)/Gamma(z+1)','Holomorphic C excluding {z:z*(z-1)/2+1 in {0,-1,-2,...}}; reciprocal Gamma entire; i is not excluded.','gamma')
add(6480,'Gamma(3*z+1)/Gamma(z+1)**3','Holomorphic Re z>-1/3; includes a0=1 and i; no branches.','gamma')
F='F(w)=(exp(w*log((1+sqrt(5))/2))-exp(w*(log((sqrt(5)-1)/2)+i*pi)))/sqrt(5)'
for n,f in [(6483,'exp(z*log(2))*F(z)+1; '+F),(6485,'(exp((exp(z*log(2))+1)*log(2))+1)/3'),(6490,'z*F(z-2); '+F),(6495,'(exp(z*Log(1+2*i))+exp(z*Log(1-2*i)))/2'),(6496,'(exp(z*Log(1+2*i))-exp(z*Log(1-2*i)))/(2*i)'),(6497,'exp(z*log((3+sqrt(13))/2))+exp(z*(log((sqrt(13)-3)/2)+i*pi))'),(6516,'(exp(z*log(4))-exp(z*log(2)))/2')]:add(n,f,'Entire; positive logs real, Log(1±2i) principal, negative base upper log i*pi.','binet')
for n,f in [(6484,'z*(z+1)*(z**2-3*z+5)/6'),(6503,'z*(z+1)*(z+8)/6'),(6504,'z*(z+1)*(z+3)*(z+14)/24'),(6522,'(z**4-6*z**3+23*z**2-42*z+24)/24'),(6527,'(z**3+2*z)/3'),(6528,'(z**4+z**2+2*z)/4'),(6529,'(25*z**4-120*z**3+209*z**2-108*z)/6')]:add(n,f,'Entire polynomial.','polynomial')
for n,N,Q,h in [(6491,'x*(1-x)*(1-2*x+2*x**2)','(1-x-x**2)**3',0),(6492,'(1-x)**2*(1-2*x+2*x**2)','(1-x-x**2)**4',3),(6498,'1','(1+x**2)*(1-x-x**2)',0),(6499,'1+2*x+6*x**2+2*x**3','(1+x**2)*(1-x-x**2)',0),(6500,'-(x**7+2*x**6+x**5-x**4-3*x**3-x**2-x-1)','x**8+x**7-x**6-x**5-x**4+x**3-x**2-x+1',0),(6501,'1+x**2','(1-x)**2*(1-x**3)**2',0)]:rat(n,N,Q,h)
add(6523,'2*Gamma(4*z-2)','Holomorphic C excluding z=(2-k)/4 for k>=0 integer; actual n>=1 and i included.','gamma')
add(6533,'(z**4-6*z**3+23*z**2-18*z+24)/24+E(2,z)*(-5*z**3+42*z**2-40*z-48)/48-3*z*E(4,z)/4+E(6,z)*(-53*z**2+310*z)/12+z*(49*E(12,z)/2+32*E(18,z)+19*E(24,z)-36*E(30,z)-50*E(42,z)-190*E(60,z)-78*E(84,z)-48*E(90,z)-78*E(120,z)-48*E(210,z)); E(m,z)=Sum(j=0..m-1,exp(2*pi*i*j*z/m))/m','Entire finite Fourier polynomial, allactual n>=1.','finite-fourier')
add(6542,'z*(z-1)**2*(z-2)**2*(z-3)/144','Entire polynomial, actualn>=4.','polynomial')
J='J(w)=Integral(t=0..infinity, exp(-t)*(1-exp(w*Log(1-2*t**2)))/t); split at1/sqrt(2), upper negative Log=log(abs(1-2*t**2))+i*pi; value at split immaterial.'
add(6547,'J(z); '+J,'Holomorphic Re z>-1, contains all n>=0 and i.','binomial-moment')
add(6563,'Gamma(2*z+1)-J(z); '+J,'Holomorphic Re z>-1/2, contains all n>=0 and i.','binomial-moment')
add(6548,'(2*z-1+cos(pi*z))*Gamma(2*z)','Holomorphic C excluding {0,-1/2,-1,-3/2,...}; actualn>=1 and i included.','gamma')
for n,f in [(6564,'z*(5*z**2-5*z+2)/2'),(6565,'(z**6+z**3+2*z**2+2*z)/6'),(6566,'z*(3*z-1)*(3*z-2)/2'),(6578,'(6*z**2+4*z-1+cos(pi*z))/8')]:add(n,f,'Entire polynomial or finite Fourier polynomial.','polynomial')
for n,f in [(6584,'z*(2*z**2-5-3*cos(pi*z))/24'),(6589,'(z+3)*exp(z*log(2))-1'),(6592,'10*z**3-6*z**2'),(6597,'z**2*(5*z-3)/2')]:add(n,f,'Entire; real log2, finite parity cosine.','polynomial')
for n,scale in [(6587,3),(6588,1)]:add(n,f'{scale}*exp(z*log(4))*Gamma(3*z+1)/(Gamma(2*z+1)*Gamma(z+1))','Holomorphic Re z>-1/3, target i and actual n>=0 included; log4 real.','gamma')
add(6595,'Gamma(z+3)/4+Gamma(z+1)/2','Holomorphic Re z>-1; actual n>=0 and i included.','gamma')
add(6629,'2*Gamma(3*z+4)/((z+2)*Gamma(z+1)*Gamma(2*z+4))','Holomorphic Re z>-1; allactual n>=0 and i included.','gamma')
add(6630,'2*Gamma(3*z+7)/((z+2)*Gamma(z+1)*Gamma(2*z+7))','Holomorphic Re z>-1; allactual n>=0 and i included.','gamma')
add(6631,'8*Gamma(3*z+8)/(Gamma(z+1)*Gamma(2*z+9))','Holomorphic Re z>-1; allactual n>=0 and i included.','gamma')
add(6632,'Gamma(4*z-1)/(Gamma(z+1)*Gamma(3*z))','Holomorphic C excluding z=(1-k)/4, k>=0 integer; contains actual n>=1 and i.','gamma')
for n,c,b in [(6633,2,5),(6634,3,8),(6635,4,11)]:add(n,f'{c}*Gamma(4*z+{b+1})/((z+{c})*Gamma(z+1)*Gamma(3*z+{b+1}))','Holomorphic Re z>-1; allactual n>=0 and i included.','gamma')
add(6636,'(z+1)*(z+2)*(z+4)*(z+8)*(z+15)/120','Entire polynomial.','polynomial')
add(6637,'Sum(k=0..4,binomial(4,k)*binomial(z+k+3,k+3))','Entire polynomial; binomial fixed lower finite product.','polynomial')
rat(6645,'x**2','(1-2*x-x**2)**2')
add(6646,'(exp(z*log(2+sqrt(8)))+exp(z*(log(sqrt(8)-2)+i*pi))-2*exp(z*log(2)))/8','Entire; positive real logs and upper negative log.','binet')
add(6659,'2*Gamma(2*z+3)/(Gamma(z)*Gamma(z+4))','Holomorphic Re z>-3/2; actualn>=1 andi included.','gamma')
add(6668,'(exp(z*log(2+sqrt(8)))+exp(z*(log(sqrt(8)-2)+i*pi))-2*exp(z*log(2)))/16','Entire; positive logs real, upper negative log.','binet')
add(6675,'z*Gamma(z+1)*(digamma(z+1)+EulerGamma-1)','Holomorphic Re z>-1; actualn>=0 andi included.','gamma')
add(6677,'-sqrt(3)*Sum(k>=1,binomial(1/2,k)*(-2/3)^k*exp(z*log(k)))','Entire; log(k) real; geometric absolutecompactuniform convergence. Actualn>=1.','geometric-moments')
add(6681,'1+sqrt(3)*Sum(k>=1,binomial(3/2,k)*(-2/3)^k*exp(z*log(k)))','Entire; log(k) real; geometric absolutecompactuniform convergence. Actualn>=2.','geometric-moments')
add(6684,'P(z)-F(z); P(w)=(exp(w*log(1+sqrt(2)))-exp(w*(log(sqrt(2)-1)+i*pi)))/(2*sqrt(2)); F(w)=(exp(w*log((1+sqrt(5))/2))-exp(w*(log((sqrt(5)-1)/2)+i*pi)))/sqrt(5)','Entire fixed positive/upper-negative logs.','binet')
add(6695,'(1+cos(pi*z))/2*cosh(exp(z*log(2)/2)*acosh(2))+(1-cos(pi*z))/2*(2*cosh(exp((z-1)*log(2)/2)*acosh(2))-1)','Entire; acosh(2)=log(2+sqrt(3)) positive real, log2real.','parity')
