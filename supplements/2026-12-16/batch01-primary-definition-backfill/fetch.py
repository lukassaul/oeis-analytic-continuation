from pathlib import Path
import urllib.request,concurrent.futures,json,time,hashlib
R=Path(__file__).parent;U={'poly':'https://arxiv.org/pdf/hep-lat/9212032v1','harary':'https://oeis.org/A002887/a002887_1.pdf','twographs':'https://research.tue.nl/files/2498383/252951.pdf','buchmann':'https://www.ams.org/journals/mcom/1987-48-177/S0025-5718-1987-0866097-1/S0025-5718-1987-0866097-1.pdf','grant':'https://link.springer.com/content/pdf/10.1007/BFb0057373.pdf'}
def go(k,u):
 t=time.perf_counter()
 try:
  b=urllib.request.urlopen(u,timeout=20).read();(R/'primary'/k).write_bytes(b);return dict(id=k,url=u,sha256=hashlib.sha256(b).hexdigest(),bytes=len(b),pdf=b.startswith(b'%PDF'),seconds=time.perf_counter()-t)
 except Exception as e:return dict(id=k,url=u,error=str(e),seconds=time.perf_counter()-t)
t=time.perf_counter()
with concurrent.futures.ThreadPoolExecutor(max_workers=4) as e:out=list(e.map(lambda v:go(*v),U.items()))
(R/'retrieval.json').write_text(json.dumps(dict(entries=out,wall_seconds=time.perf_counter()-t),indent=2)+'\n');print(out)
