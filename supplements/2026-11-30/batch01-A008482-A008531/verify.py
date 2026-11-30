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
 return c
if __name__=='__main__':print(json.dumps(run()))
