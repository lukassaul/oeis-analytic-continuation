candidates.add(5685)
for n,p,div in [(5665,1,2),(5666,2,4)]:positive(n,f'(exp((z+{p})*log(1+sqrt(3)))-exp((z+{p})*(log(sqrt(3)-1)+i*pi)))/({div}*sqrt(3))-1','Entire C; positive root real log, negative root upper log log(sqrt3-1)+i*pi.','hanoi','Cyclic Hanoi affine Binet')
for n,sign,den in [(5667,'+', '2'),(5668,'-', '2*sqrt(10)')]:positive(n,f'(exp(z*log(3+sqrt(10))){sign}exp(z*(log(sqrt(10)-3)+i*pi)))/({den})','Entire C; negative base3-sqrt10 upper log log(sqrt10-3)+i*pi; positive base real log.','quadratic-binet','Quadratic convergent Binet with conventional seed')
G='G(w)=(1+cos(pi*w))/2*exp(w/2*log(2))+(1-cos(pi*w))/2*exp((w-1)/2*log(2))'
B='B(w)=(exp(w*log(phi))-exp(w*(-log(phi)+i*pi)))/sqrt(5), phi=(1+sqrt(5))/2'
for n,f in [(5672,'B(z+1)-G(z)'),(5673,'B(z+2)-G(z+1)-G(z)+1'),(5674,'exp((z-1)*log(2))+G(z)+G(z-1)-B(z+3)')]:positive(n,f+', '+G+', '+B,'Entire C; real log2/logphi, fixed upper negative Binet log. Cosine parity continuation, no floor at complex arguments.','fib-parity','Fibonacci / parity exponential polynomial')
Hs={5676:'(1-x)^3/((1-x)^4-x^5)',5682:'1/((x^3+x^2-1)*(x^3-x^2+2*x-1))',5683:'(1-x^2-x^3-x^4-x^5)/(1-2*x+x^4+x^6)',5684:'1/((x^2+x-1)*(x^2-x+1)*(x^4+x^2-1))',5686:'(x+x^2)/(1-x^2-x^5)',5687:'1/((1-x^2-x^5)*(1-2*x+x^2-x^5))',5688:'(1-x^2+x^3-2*x^5-x^6-x^7-x^8-x^9)/((1-x^2-x^5)*(1-2*x+x^2-x^5))',5689:'(1+x^2+x^3+x^4+x^5)/(1-2*x+x^2-x^6)',5690:'1/((x^3-x+1)*(x^3+x-1)*(x^6+x^2-1))',5691:'(1-x^2+x^3-2*x^6-x^7-x^8-x^9-x^10-x^11)/((x^3-x+1)*(x^3+x-1)*(x^6+x^2-1))'}
for n,H in Hs.items():
 if n in S:positive(n,f'R_H(z-{S[n]["start"]}), H(x)={H}; partial-fraction transform R_H explicitly defined in shared-proofs.md#rational','Entire C; fixed root logs Arg(-pi,pi], repeated poles retain polynomial binomials. Proper H after removing actual shift.','twopins-rational','Proper rational / shifted coefficient index')
positive(5698,'(1-cos(pi*z))/2*A((z+1)/2)+(1+cos(pi*z))/2*D(z/2), A(w)=(exp((3*w+3)*log(2))+exp(i*pi*w))/9, D(w)=(exp((3*w+5)*log(2))-5*exp(i*pi*w))/9','Entire C; real log2, upper log of-1 fixedi*pi. Requiredn>=1.','interleaving','Interleaved exponential families / parity')
positive(5700,'6*Gamma(2*z+1)*Gamma(2*z+3)/(Gamma(z+1)*Gamma(z+2)*Gamma(z+3)*Gamma(z+4))','Meromorphic C; holomorphic Re z>-1/2; standard Gamma. Includesa0=1.','catalan-determinant','Catalan determinant / Gamma quotient')
positive(5701,'(z+1)*(z+2)*(z+3)*(z+6)/12','Entire C; polynomial, includesa0=3.','polynomial','Quartic polynomial')
for n,d in S.items():
 ks=range(d['start'],d['start']+5)
 if n in(5665,5666):
  vals=[0,1 if n==5665 else 2]
  for j in range(3):vals.append(2*vals[-1]+2*vals[-2]+3)
  ck(n,vals)
 if n in(5667,5668):
  vals=[1,3] if n==5667 else [0,1]
  for j in range(3):vals.append(6*vals[-1]+vals[-2])
  ck(n,vals)
 if n==5672:ck(n,[fib(k+1)-2**(k//2) for k in ks])
 if n==5673:ck(n,[fib(k+2)-2**((k+1)//2)-2**(k//2)+1 for k in ks])
 if n==5674:ck(n,[Q(2)**(k-1)+Q(2)**(k//2)+Q(2)**((k-1)//2)-fib(k+3) for k in ks])
 if n in Hs:
  import sympy as sp
  x=sp.Symbol('x');h=sp.cancel(sp.sympify(Hs[n].replace('^','**')));num,den=sp.fraction(h);assert sp.degree(num,x)<sp.degree(den,x);assert den.subs(x,0)!=0
  ck(n,[int(sp.expand(sp.series(h,x,0,5).removeO()).coeff(x,k)) for k in range(5)])
 if n==5698:ck(n,[((2**(3*((k+1)//2)+3)+(-1)**((k+1)//2))//9) if k%2 else ((2**(3*(k//2)+5)-5*(-1)**(k//2))//9) for k in ks])
 if n==5700:ck(n,[cat(k)*cat(k+2)-cat(k+1)**2 for k in ks])
 if n==5701:ck(n,[Q((k+1)*(k+2)*(k+3)*(k+6),12) for k in ks])
