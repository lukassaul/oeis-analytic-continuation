from pathlib import Path
import urllib.request,time,json,hashlib,concurrent.futures
R=Path(__file__).parent;(R/'primary').mkdir(exist_ok=True)
urls={'ccd':'https://matthbeck.github.io/papers/ccd.pdf','siegal':'https://projecteuclid.org/journals/nagoya-mathematical-journal/volume-121/issue-none/Siegel-modular-forms-and-theta-series-attached-to-quaternion-algebras/nmj/1118782781.pdf','vote':'https://www.labri.fr/perso/loeb/vote.html','humphries':'https://uamte.math.byu.edu/~steve/'}
def go(k,u):
 t=time.perf_counter()
 try:
  b=urllib.request.urlopen(u,timeout=20).read();(R/'primary'/k).write_bytes(b);return dict(name=k,url=u,bytes=len(b),sha256=hashlib.sha256(b).hexdigest(),seconds=time.perf_counter()-t,pdf=b.startswith(b'%PDF'))
 except Exception as e:return dict(name=k,url=u,error=str(e),seconds=time.perf_counter()-t)
t=time.perf_counter()
with concurrent.futures.ThreadPoolExecutor(max_workers=3) as ex:out=list(ex.map(lambda kv:go(*kv),urls.items()))
(R/'retrieval3.json').write_text(json.dumps(dict(entries=out,wall_seconds=time.perf_counter()-t),indent=2));print(out)
