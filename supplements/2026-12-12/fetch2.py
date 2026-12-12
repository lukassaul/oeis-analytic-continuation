from pathlib import Path
import urllib.request,time,json,hashlib,concurrent.futures
R=Path(__file__).parent;(R/'primary').mkdir(exist_ok=True)
urls={'twoGraph':'https://research.tue.nl/files/2498383/252951.pdf','cameron2002':'https://www.combinatorics.org/ojs/index.php/eljc/article/download/v9i2r2/pdf/','buchmann':'https://www.ams.org/journals/mcom/1987-48-177/S0025-5718-1987-0866097-1/S0025-5718-1987-0866097-1.pdf','vote':'https://www.sciencedirect.com/science/article/pii/S0097316500931030/pdf'}
def go(k,u):
 t=time.perf_counter()
 try:
  b=urllib.request.urlopen(u,timeout=20).read();(R/'primary'/k).write_bytes(b);return dict(name=k,url=u,bytes=len(b),sha256=hashlib.sha256(b).hexdigest(),seconds=time.perf_counter()-t,pdf=b.startswith(b'%PDF'))
 except Exception as e:return dict(name=k,url=u,error=str(e),seconds=time.perf_counter()-t)
t=time.perf_counter()
with concurrent.futures.ThreadPoolExecutor(max_workers=4) as ex:out=list(ex.map(lambda kv:go(*kv),urls.items()))
(R/'retrieval2.json').write_text(json.dumps(dict(entries=out,wall_seconds=time.perf_counter()-t),indent=2));print(out)
