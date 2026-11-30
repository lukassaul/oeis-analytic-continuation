from pathlib import Path
import sympy as s,json
R=Path(__file__).parent
def terms(n):
 t=(R/'sources'/f'A{n:06}.seq').read_text().splitlines(); start=int(next(l[11:] for l in t if l.startswith('%O')).split(',')[0]);v=[int(v) for l in t if l[:2] in ['%S','%T','%U'] for v in l[11:].split(',') if v];return start,v
def diagnostic(n,fn,count=8):
 start,v=terms(n)
 for k,b in enumerate(v[:count],start):assert s.simplify(fn(k)-b)==0,(n,k,fn(k),b)
 return min(count,len(v))
def run():
 c={}
 for n,d in [(8496,3),(8497,2)]:c[n]=diagnostic(n,lambda k:s.prod((k//5)+((k%5+j)//5) for j in range(d)))
 for n in range(8498,8507):
  m=n-8493;c[n]=diagnostic(n,lambda k:s.binomial(k+m,m)-s.binomial(k,m))
 for n,d in [(8511,4),(8512,5),(8513,6)]:c[n]=diagnostic(n,lambda k:(k+1)**d-(k-1)**d)
 for n,d in [(8514,4),(8515,5),(8516,6)]:c[n]=diagnostic(n,lambda k:k**d+(k+1)**d)
 for n in range(8487,8496):
  m=n-8482;c[n]=diagnostic(n,lambda k:s.binomial(k+m-1,m-1)-(s.binomial(k-1,m-1) if k>=m else 0))
 for n,m,b in [(8542,6,1),(8543,6,5),(8544,3,2),(8545,4,3),(8546,5,4),(8548,5,1)]:c[n]=diagnostic(n,lambda k:s.prod(m*j+b for j in range(k)))
 c[8549]=diagnostic(8549,lambda k:4**k-s.binomial(2*k+1,k))
 c[8577]=diagnostic(8577,lambda k:(4*(k*k+k+1))//3)
 xx=s.symbols('xx');gg=1/s.prod(1-xx**d for d in [1,2,3,4,5,7]);vv=s.series(gg,xx,0,8).removeO();c[8581]=diagnostic(8581,lambda k:vv.coeff(xx,k))
 for n in range(8585,8608):c[n]=diagnostic(n,lambda k:(n-8582)*k)
 c[8611]=diagnostic(8611,lambda k:(k//3)+[1,0,1][k%3])
 c[8615]=diagnostic(8615,lambda k:k//2-k//3)
 for n,m in [(8619,2),(8620,3),(8621,4)]:c[n]=diagnostic(n,lambda k:1+k//m)
 for nn,g in json.load(open(R/'rational-gfs.json')).items():
  xx=s.symbols('x');aa,bb=s.fraction(s.cancel(s.sympify(g)));pa,pb=s.Poly(aa,xx),s.Poly(bb,xx);vv=[]
  for k in range(8):vv.append(s.cancel((pa.nth(k)-sum(pb.nth(j)*vv[k-j] for j in range(1,k+1)))/pb.nth(0)))
  c[int(nn)]=diagnostic(int(nn),lambda k:vv[k])
 c[8720]=diagnostic(8720,lambda k:(k*k+k*(9+5*(-1)**k)+23*(-1)**k+26)//40)
 c[8724]=diagnostic(8724,lambda k:k*k//12)
 def ml(k):
  yy=1+(k-1)//12;mm=(k-1)%12;return [31,28+int(yy%4==0 and(yy%100!=0 or yy%400==0)),31,30,31,30,31,31,30,31,30,31][mm]
 c[8685]=diagnostic(8685,ml,60)
 c[8767]=diagnostic(8767,lambda k:(k//7)*((k+6)//7))
 c[8776]=diagnostic(8776,lambda k:2*3**k)
 c[8778]=diagnostic(8778,lambda k:s.Rational((k+1)*(k*k+8*k+6),6))
 c[8779]=diagnostic(8779,lambda k:s.Rational((k+1)*(k**3+21*k*k+38*k+24),24))
 for nn,cc in [(8785,4),(8786,5),(8787,6)]:c[nn]=diagnostic(nn,lambda k:(k+cc)**k)
 c[8793]=diagnostic(8793,lambda k:s.prod(s.factorial(j)*s.factorial(j+2*k)/s.factorial(j+k)**2 for j in range(k)))
 c[8794]=diagnostic(8794,lambda k:(k//2)**2)
 c[8827]=diagnostic(8827,lambda k:s.bell(k)-2)
 for nn,mm in [(8838,8),(8857,9)]:c[nn]=diagnostic(nn,lambda k:(k//mm)*((k+mm-1)//mm))
 for nn,ini,cc in [(8843,[1,49],16),(8844,[1,25],-8),(8845,[0,48],48)]:
  vv=ini[:]
  while len(vv)<8:vv.append(34*vv[-1]-vv[-2]+cc)
  c[nn]=diagnostic(nn,lambda k:vv[k])
 c[8851]=diagnostic(8851,lambda k:s.Rational(10*k-13-3*(-1)**k,4))
 for nn,mod,rs,power in [(8852,100,[0,1,25,76],2),(8853,1000,[0,1,376,625],2),(8854,5,[0,1,4],None),(8856,100,[0,1,24,25,49,51,75,76,99],3)]:
  if power:assert [rr for rr in range(mod) if (rr**power-rr)%mod==0]==rs
  c[nn]=diagnostic(nn,lambda k:mod*((k-1)//len(rs))+rs[(k-1)%len(rs)])
 for nn,dd in [(8859,6),(8860,7),(8861,8),(8862,9),(8863,10)]:c[nn]=diagnostic(nn,lambda k:sum(s.binomial(k,j) for j in range(dd+1)))
 c[8865]=diagnostic(8865,lambda k:k*k-2)
 c[8881]=diagnostic(8881,lambda k:s.prod((k+j)//6 for j in range(6)))
 c[8893]=diagnostic(8893,lambda k:s.Rational(k*(k+1)*(7*k*k+7*k+2),4))
 return c
if __name__=='__main__':print(json.dumps(run()))
