from pathlib import Path
import urllib.request,time,json,hashlib,concurrent.futures
R=Path(__file__).parent;(R/'primary').mkdir(exist_ok=True)
urls={'animals':'https://www.researchgate.net/publication/profile/Deepak-Dhar/publication/230992951_Enumeration_of_directed_site_animals_on_two-dimensional_lattices/links/580c367508aecba93500d32c/Enumeration-of-directed-site-animals-on-two-dimensional-lattices.pdf','ias':'https://repository.ias.ac.in/view/fellows/Dhar=3ADeepak=3A=3A.html'}
def go(k,u):
 t=time.perf_counter()
 try:
  b=urllib.request.urlopen(u,timeout=20).read();(R/'primary'/k).write_bytes(b);return dict(name=k,url=u,bytes=len(b),sha256=hashlib.sha256(b).hexdigest(),seconds=time.perf_counter()-t,pdf=b.startswith(b'%PDF'))
 except Exception as e:return dict(name=k,url=u,error=str(e),seconds=time.perf_counter()-t)
t=time.perf_counter()
with concurrent.futures.ThreadPoolExecutor(max_workers=3) as ex:out=list(ex.map(lambda kv:go(*kv),urls.items()))
(R/'retrieval6.json').write_text(json.dumps(dict(entries=out,wall_seconds=time.perf_counter()-t),indent=2));print(out)
