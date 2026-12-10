from pathlib import Path
import urllib.request,concurrent.futures,time,json,hashlib
R=Path(__file__).parent;us={'broadcast':'https://www.cs.uoregon.edu/Reports/TR-1991-022.pdf','broadcast13':'https://arxiv.org/pdf/1312.1523','fishburn':'https://oeis.org/A005269/a005269.pdf','mss':'https://www.sciencedirect.com/science/article/pii/0097316573900332/pdf','cubicgreen':'https://royalsocietypublishing.org/doi/pdf/10.1098/rsta.1973.0009'}
def get(z):
 n,u=z;t=time.perf_counter()
 try:
  b=urllib.request.urlopen(u,timeout=25).read();(R/'primary'/n).write_bytes(b);return dict(name=n,url=u,bytes=len(b),sha256=hashlib.sha256(b).hexdigest(),seconds=time.perf_counter()-t,format='PDF' if b.startswith(b'%PDF') else 'other')
 except Exception as e:return dict(name=n,url=u,error=str(e),seconds=time.perf_counter()-t)
t=time.perf_counter();out=list(concurrent.futures.ThreadPoolExecutor(4).map(get,us.items()));json.dump(dict(entries=out,wall_seconds=time.perf_counter()-t),open(R/'retrieval.json','w'),indent=2);print(out)
