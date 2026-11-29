for f in R.glob('audit-*.json'):
 for a,v in json.load(open(f)).items():
  if lo<=int(a)<=hi:checks[int(a)]=v['exact_diagnostic_terms']
add(8130,'Sum(r=0..2,((z-r)/3)*((z-r)/3+epsilon_r)*I_r(z)); epsilon_0=0,epsilon_1=epsilon_2=1,I_r(z)=Sum(j=0..2,exp(2*pi*i*j*(z-r)/3))/3','Entire polynomial Fourier; actualoffset0 includesorigin0.','floor-ceiling-three')
if lo<=8130<=hi:
 import sympy as sy
 for n in range(12):
  q,r=divmod(n,3);assert q*(q+(r!=0))==(n//3)*((n+2)//3)
 checks[8130]=12
add(8133,'Sum(r=0..2,((z-r)/3)*((z-r)/3+epsilon_r)*I_r(z)); epsilon_0=epsilon_1=0,epsilon_2=1,I_r(z)=Sum(j=0..2,exp(2*pi*i*j*(z-r)/3))/3','Entire polynomialFourier; origin0.','floor-floor-three')
if lo<=8133<=hi:
 for n in range(12):
  q,r=divmod(n,3);assert q*(q+(r==2))==(n//3)*((n+1)//3)
 checks[8133]=12
