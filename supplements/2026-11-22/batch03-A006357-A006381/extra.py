pending.update({6312,6326,6329});candidates.update({6319,6355})
add(6318,'hypergeom([-z,z+1],[2],-1)','Entire in z; Gauss function continued in argument along negative axis from0 to-1, away from[1,infinity).','gauss')
polys={6322:'z*(z+1)*(5*z^2+5*z+2)/24',6323:'z*(z+1)*(7*z^2+7*z-2)/24',6324:'z*(z+1)*(2*z^2+2*z-1)/6',6325:'z*(z-1)*(z^2-z+1)/6',6331:'z*(z+1)*(2*z+1)/3',6332:'z*(z+1)^2*(z+2)*(2*z+1)*(2*z+3)/90',6333:'z*(z+1)^2*(z+2)^2*(z+3)*(2*z+1)*(2*z+3)*(2*z+5)/7560',6334:'z*(z+1)^2*(z+2)^2*(z+3)^2*(z+4)*(2*z+1)*(2*z+3)*(2*z+5)*(2*z+7)/1360800'}
for k,f in polys.items():add(k,f,'Entire polynomial.','polynomial')
add(6327,'(exp(z*log(phi))-exp(z*(log(1/phi)+i*pi)))/sqrt(5)-3; phi=(1+sqrt(5))/2','Entire; positive root log real, negative root upper log.','binet')
add(6335,'exp(z*log(4))*Gamma(3*z+1)/(Gamma(z+2)*Gamma(2*z+2))','Holomorphic Re(z)>-1/3, positive-base real log.','factorial')
add(6342,'3*exp(z*log(3))/8+1/4+3*exp(i*pi*z)/8','Entire; log3 real, upper parity log.','spectral')
add(6347,'Gamma(z+2)/2-GammaUpper(z+2,-1)/exp(1)','Holomorphic Re(z)>-2; upper incomplete Gamma at-1 via upper negative log +i*pi.','incomplete-gamma')
add(6348,'GammaUpper(z+3,-1)/exp(1)-Gamma(z+3)/3','Holomorphic Re(z)>-3; upper incomplete Gamma at-1 via upper negative log +i*pi.','incomplete-gamma')
x=s.symbols('x')
for k,N,Q in [(6328,x**3*(1+x)*(5-x-x*x),(1-x)*(1-x-x*x)*(1-2*x-x*x+x**3)),(6356,1+x-x*x,1-2*x-x*x+x**3)]:
 quotient,rem=s.div(N,Q,x);assert s.gcd(Q,s.diff(Q,x))==1 and Q.subs(x,0)!=0
 add(k,f'-Sum(rho:Q(rho)=0, N0(rho)*exp(-z*Log(rho))/(rho*Qprime(rho))); N0(x)={rem}; Q(x)={s.expand(Q)}','Entire; fixed principal pole logarithms, negative real poles upper Log. Polynomial part only affects unused n0 for6328.','spectral')
 if lo<=k<=hi:
  lines=(R/'sources'/f'A{k:06}.seq').read_text().splitlines();offset=int(next(l[11:] for l in lines if l.startswith('%O')).split(',')[0]);vs=[int(v) for l in lines if l.startswith('%S') for v in l[11:].split(',') if v][:5];e=s.series(N/Q,x,0,offset+5).removeO().expand();assert [e.coeff(x,offset+j) for j in range(5)]==vs;checks[k]=5
for k,f in polys.items():
 if lo<=k<=hi:
  lines=(R/'sources'/f'A{k:06}.seq').read_text().splitlines();offset=int(next(l[11:] for l in lines if l.startswith('%O')).split(',')[0]);vs=[int(v) for l in lines if l.startswith('%S') for v in l[11:].split(',') if v][:5];z=s.symbols('z');e=s.sympify(f.replace('^','**'));assert [e.subs(z,offset+j) for j in range(5)]==vs;checks[k]=5
candidates.update({6366})
for k,N,Q in [(6357,1+2*x-x*x-x**3,(1+x)*(1-3*x+x**3)),(6358,1+2*x-3*x*x-x**3+x**4,1-3*x-3*x*x+4*x**3+x**4-x**5),(6359,1+3*x-3*x*x-4*x**3+x**4+x**5,1-3*x-6*x*x+4*x**3+5*x**4-x**5-x**6)]:
 assert s.gcd(Q,s.diff(Q,x))==1
 add(k,f'-Sum(rho:Q(rho)=0,N(rho)*exp(-z*Log(rho))/(rho*Qprime(rho))); N(x)={N}; Q(x)={s.expand(Q)}','Entire; fixed principal pole logs, upper negative log.','spectral')
 if lo<=k<=hi:
  lines=(R/'sources'/f'A{k:06}.seq').read_text().splitlines();vs=[int(v) for l in lines if l.startswith('%S') for v in l[11:].split(',') if v][:5];e=s.series(N/Q,x,0,5).removeO().expand();assert [e.coeff(x,j) for j in range(5)]==vs;checks[k]=5
for k,desc,m in [(6360,'[2] x [2] x [3]',12),(6361,'[2] x [2] x [4]',16),(6362,'[2] x [2] x [5]',20),(6363,'Boolean lattice B_4',16)]:
 add(k,f'Sum(sigma in LinearExtensions(P), binomial(z+{m}-des(sigma),{m})); P={desc}, naturally labeled in lexicographic/rank order; binomial is falling-factorial polynomial/{m}!, des counts adjacent label descents','Entire polynomial; no branches, all actual n>=0.','order-polynomial')
for k,N,Q in [(6367,(1-x)**2,(1-x-x*x)**2),(6380,1-x+x*x+x**4+x**6-x**7+x**8,(1-x)**8*(1+x)**2*(1+x*x)*(1+x+x*x)**2),(6381,(1/(1-x)**8+13/(1-x*x)**4+6/(1-x)**4/(1-x*x)**2+12/(1-x**4)**2+8/(1-x)**2/(1-x**3)**2+8/(1-x*x)/(1-x**6))/48,1)]:
 expr=s.cancel(N/Q);nn,dd=s.fraction(expr);assert s.degree(nn,x)<s.degree(dd,x)
 add(k,f'Sum(rho:Q(rho)=0,Sum(j=1..m_rho,c(rho,j)*binomial(z+j-1,j-1)*exp(-z*Log(rho)))); R(x)=({nn})/({dd}); m_rho=multiplicity of rho; H_rho(x)=(1-x/rho)^m_rho*R(x); c(rho,j)=(-rho)^(m_rho-j)*H_rho^(m_rho-j)(rho)/(m_rho-j)!','Entire; fixed principal pole logs, Log(negative real)=log(abs)+i*pi; binomial finite polynomial.','rational')
add(6368,'3*z*(3+cos(pi*z))/8+sin(pi*z/2)/4','Entire finite Fourier polynomial.','fourier')
add(6369,'Sum(r=0..2,p_r(z)/3*Sum(j=0..2,exp(2*pi*i*j*(z-r)/3))); p_0(z)=2*z/3,p_1(z)=(4*z-1)/3,p_2(z)=(4*z+1)/3','Entire finite Fourier polynomial.','fourier')
add(6370,'(7*z+2-(5*z+2)*cos(pi*z))/4','Entire finite Fourier polynomial.','fourier')
