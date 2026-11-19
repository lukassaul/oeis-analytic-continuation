# Shared finite spectral, exponential, moment and parity handlers; not enumeration.
candidates.update({5649,5656})
positive(5608,'ones^T * Sum_{lambda in{1,39-3*sqrt(129),39+3*sqrt(129)}} exp((z-1)*log(lambda))*P_lambda*v, M=[[1,0,0],[2,6,12],[0,6,72]], v=[3,186,540]^T, P_lambda=Product_{mu!=lambda}(M-mu*I)/(lambda-mu)','Entire C; eigenvalues distinct positive, all logarithms real. Actual required indices n>=1.','finite-matrix','Finite-state cascade spectral exponential polynomial')
positive(5609,'4*(4+5*exp(z*log(28)))/9','Entire C; positive-base real logarithm; actualoffset1.','affine-exponential','Affine exponential polynomial')
positive(5610,'2*(exp(z*log(6))-1)/5','Entire C; positive-base real logarithm; actualoffset1.','affine-exponential','Affine exponential polynomial')
positive(5612,'exp(z*log(2))*Sum_{k>=1}(exp(z*log(k))-z*exp((z-1)*log(k)))/2^k','Entire C; all logs positive-base real; geometric weights give locally uniform absolute convergence. Actual indices n>=1.','ordered-bell','Ordered-Bell moment difference / exceptional onset')
positive(5618,'(12*exp(z*log(6))+8)/5','Entire C; real log6, includesa0=4.','affine-exponential','Affine exponential polynomial')
positive(5619,'C1*exp((z+1)*log(alpha1))+C2*exp((z+1)*log(alpha2))+48/49, s=sqrt(11), alpha1=16+4*s, alpha2=16-4*s, C1=(-1202+363*s)/(1960*s), C2=(1202+363*s)/(1960*s)','Entire C; s positive, both alpha bases positive, real logs. Required n>=2.','algebraic-exponential','Two-root algebraic exponential polynomial')
positive(5647,'exp(-z*log(2))/4 * Integral_R ((t+1)^(2*z)+(t-1)^(2*z))/cosh(pi*t/2) dt','Holomorphic Re z>-1/2; on negative bases use log|base|+i*pi, positive bases real log; improper zero points integrable. Real log2.','salie','Signed shifted hyperbolic-secant moments')
positive(5654,'Gamma(2*z+1)/(4*Gamma(z+1)^2)+(1+cos(pi*z))*Gamma(z+1)/(8*Gamma(z/2+1)^2)+(1-cos(pi*z))*Gamma(z)/(4*Gamma((z+1)/2)^2), with removable value at0 filled','Meromorphic C; holomorphic Re z>-1/2 after removable value at0. Standard Gamma and cosine. Actualrequiredn>=1.','reversal-binomial','Reversal Burnside / parity Gamma')
for n,d in S.items():
 ks=range(d['start'],d['start']+5)
 if n==5608:
  v=[3,186,540];vals=[]
  for j in range(5):vals.append(sum(v));v=[v[0],2*v[0]+6*v[1]+12*v[2],6*v[1]+72*v[2]]
  ck(n,vals)
 if n==5609:ck(n,[Q(4*(4+5*28**k),9) for k in ks])
 if n==5610:ck(n,[Q(2*(6**k-1),5) for k in ks])
 if n==5618:ck(n,[Q(12*6**k+8,5) for k in ks])
 if n==5612:
  def stirl(n,k):
   row=[1]+[0]*n
   for m in range(1,n+1):row=[0]+[row[j-1]+j*row[j] for j in range(1,n+1)]
   return row[k]
  def Pn(n):return sum(factorial(j)*stirl(n,j) for j in range(n+1))
  ck(n,[2]+[2**(k+1)*(Pn(k)-k*Pn(k-1)) for k in range(2,6)])
 if n==5619:
  import sympy as sp
  s=sp.sqrt(11);c1=(-1202+363*s)/(1960*s);c2=(1202+363*s)/(1960*s)
  ck(n,[int(sp.simplify(c1*(16+4*s)**(k+1)+c2*(16-4*s)**(k+1)+sp.Rational(48,49))) for k in ks])
 if n==5647:
  import sympy as sp
  ck(n,[Q(sum(int((-1)**j*sp.euler(2*j))*comb(2*k,2*j) for j in range(k+1)),2**k) for k in ks])
 if n==5654:ck(n,[Q(comb(2*k-1,k)+comb(k-1,k//2),2) for k in ks])
