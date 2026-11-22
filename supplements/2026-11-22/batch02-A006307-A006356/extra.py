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
