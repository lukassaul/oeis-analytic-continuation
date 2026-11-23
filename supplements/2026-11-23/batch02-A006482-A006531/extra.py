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
