add(6789,'<e1,exp(z*log(J))e1>=Integral(lambda>0,exp(z*log(lambda))dmu(lambda)); J_jj=j, J_(j,j+1)=J_(j+1,j)=1, selfadjoint on Dom(diag(j)); mu=e1 spectral measure','Entire; spectrum bounded below bydelta>0, real spectral log; all positive integer moments finite, negativepowers bounded.','jacobi-moment')
if lo<=6789<=hi:
 v=[1]+[0]*9;vals=[]
 for k in range(8):
  vals.append(v[0]);v=[(j+1)*v[j]+(v[j-1] if j else 0)+(v[j+1] if j+1<len(v) else 0) for j in range(len(v))]
 raw=(R/'sources'/'A006789.seq').read_text();terms=[int(t) for l in raw.splitlines() if l.startswith('%S') for t in l[11:].strip(',').split(',') if t];assert vals==terms[:8];checks[6789]=8
