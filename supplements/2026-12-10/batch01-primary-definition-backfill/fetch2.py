from pathlib import Path
import urllib.request,concurrent.futures,time,json,hashlib
R=Path(__file__).parent;us={'tuscan':'https://www.moi.math.bas.bg/moiuser/~ACCT2012/b30.pdf','almost':'https://arxiv.org/pdf/0805.1259','mssmirror':'https://abcdocz.com/doc/1605070/metropolis--stein-and-stein--j.comb.-math-a-15--1973'}
def get(z):
 n,u=z;t=time.perf_counter()
 try:
  b=urllib.request.urlopen(u,timeout=25).read();(R/'primary'/n).write_bytes(b);return dict(name=n,url=u,bytes=len(b),sha256=hashlib.sha256(b).hexdigest(),seconds=time.perf_counter()-t,format='PDF' if b.startswith(b'%PDF') else 'other')
 except Exception as e:return dict(name=n,url=u,error=str(e),seconds=time.perf_counter()-t)
t=time.perf_counter();out=list(concurrent.futures.ThreadPoolExecutor(4).map(get,us.items()));json.dump(dict(entries=out,wall_seconds=time.perf_counter()-t),open(R/'retrieval2.json','w'),indent=2);print(out)
