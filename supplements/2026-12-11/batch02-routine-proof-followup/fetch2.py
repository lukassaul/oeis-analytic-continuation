from pathlib import Path
import urllib.request,time,json,hashlib,concurrent.futures
R=Path(__file__).parent;(R/'primary').mkdir(exist_ok=True)
urls={'nonrep':'https://oeis.org/A001285/a001285.pdf','necklace':'https://oeis.org/A003322/a003322.pdf','switch':'https://oeis.org/A000684/a000684_1.pdf','triangle':'https://oeis.org/A007402/a007402.pdf','cut':'https://oeis.org/A002887/a002887.pdf','cutfull':'https://deepblue.lib.umich.edu/bitstream/2027.42/33655/1/0000164.pdf'}
def go(k,u):
 t=time.perf_counter()
 try:
  b=urllib.request.urlopen(u,timeout=20).read();(R/'primary'/k).write_bytes(b);return dict(name=k,url=u,bytes=len(b),sha256=hashlib.sha256(b).hexdigest(),seconds=time.perf_counter()-t,pdf=b.startswith(b'%PDF'))
 except Exception as e:return dict(name=k,url=u,error=str(e),seconds=time.perf_counter()-t)
t=time.perf_counter()
with concurrent.futures.ThreadPoolExecutor(max_workers=3) as ex:out=list(ex.map(lambda kv:go(*kv),urls.items()))
(R/'retrieval2.json').write_text(json.dumps(dict(entries=out,wall_seconds=time.perf_counter()-t),indent=2));print(out)
