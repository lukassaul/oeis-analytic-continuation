from pathlib import Path
import urllib.request,time,json,hashlib,concurrent.futures
R=Path(__file__).parent;(R/'primary').mkdir(exist_ok=True)
urls={'cycleindex':'https://www.cs.uga.edu/~rwr/publications/cycleindex.pdf','walsh':'https://www.sciencedirect.com/science/article/pii/0095895682900727/pdf','loebbook':'https://uat-library.msri.org/books/Book29/files/loeb.pdf','azarian':'https://www.ijpam.eu/contents/2007-36-2/9/9.pdf'}
def go(k,u):
 t=time.perf_counter()
 try:
  b=urllib.request.urlopen(u,timeout=20).read();(R/'primary'/k).write_bytes(b);return dict(name=k,url=u,bytes=len(b),sha256=hashlib.sha256(b).hexdigest(),seconds=time.perf_counter()-t,pdf=b.startswith(b'%PDF'))
 except Exception as e:return dict(name=k,url=u,error=str(e),seconds=time.perf_counter()-t)
t=time.perf_counter()
with concurrent.futures.ThreadPoolExecutor(max_workers=4) as ex:out=list(ex.map(lambda kv:go(*kv),urls.items()))
(R/'retrieval3.json').write_text(json.dumps(dict(entries=out,wall_seconds=time.perf_counter()-t),indent=2));print(out)
