failed.update({5932,5965});candidates.update({5943,5981})
positive(5945,'z*(3*z-1)*(2*z-1)/2','Entire C; polynomialincludesa0=0.','polynomial','Cubicmappingpolynomial')
f='(24*x^3+108*x^2+47*x+1)/(1-x)^5'
positive(5946,'R_H(z-1), H(x)='+f,'Entire C; fixedrootlogArg(-pi,pi], repeatedpolepolynomials.','rational','Mappingproperrational')
for n,r,kind in [(5968,3,'B'),(5969,4,'B'),(5970,2,'L'),(5971,3,'L'),(5972,4,'L')]:positive(n,f'{"5^(-"+str(r)+"/2)*" if kind=="B" else ""}Sum_{{j=0..{r}}} {"(-1)^j*" if kind=="B" else ""}binom({r},j)*G_lambda_j(z), lambda_j=alpha^({r}-j)*beta^j, alpha=(1+sqrt(5))/2,beta=(1-sqrt(5))/2; G_lambda(z)=lambda*(exp(z*Log(lambda))-1)/(lambda-1) if lambda!=1; G_1(z)=z','Entire C; realnonzerobases lambda; positive logreal andnegativeupperlog log|lambda|+i*pi. Exactroot1handledseparately.','power-sums','FiniteBinetpower partialsum')
def fib(n):
 a,b=0,1
 for j in range(n):a,b=b,a+b
 return a
def luc(n):return 2 if n==0 else fib(n-1)+fib(n+1)
for n in S:
 if n==5945:ck(n,[Q(k*(3*k-1)*(2*k-1),2) for k in range(5)])
 if n==5946:ck(n,[sum(c*comb(k-j+4,4) for j,c in enumerate([1,47,108,24]) if j<=k) for k in range(5)])
 if 5968<=n<=5972:
  r={5968:3,5969:4,5970:2,5971:3,5972:4}[n];fun=fib if n<5970 else luc
  ck(n,[sum(fun(j)**r for j in range(1,k+1)) for k in range(S[n]['start'],S[n]['start']+5)])
