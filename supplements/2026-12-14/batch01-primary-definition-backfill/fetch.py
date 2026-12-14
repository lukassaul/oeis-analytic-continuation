from pathlib import Path
import urllib.request,time,json,hashlib,concurrent.futures
R=Path(__file__).parent
urls={'conway':'https://www.researchgate.net/profile/Anthony-Guttmann/publication/231083348_Directed_animals_on_two-dimensional_lattices/links/02e7e514b5097c775d000000/Directed-animals-on-two-dimensional-lattices.pdf','dhar':'https://electronicsandbooks.com/edt/manual/Magazine/J/Journal%20of%20Physics%20A%20Mathematical%20and%20Theoretical/1982%20Volume%2015/0305-4470_15_6_006.pdf','loeb':'https://oeis.org/A007007/a007007.pdf','boe':'https://www-igm.univ-mlv.fr/~perrin/Livres/NewCodes/Fascicules/Exercises/NewExercises.pdf','humphries':'https://uamte.math.byu.edu/~steve/','reingold':'https://www.iit.edu/directory/people/edward-reingold'}
def go(k,u):
 t=time.perf_counter()
 try:
  b=urllib.request.urlopen(u,timeout=20).read();(R/'primary'/k).write_bytes(b);return dict(name=k,url=u,bytes=len(b),sha256=hashlib.sha256(b).hexdigest(),seconds=time.perf_counter()-t,pdf=b.startswith(b'%PDF'))
 except Exception as e:return dict(name=k,url=u,error=str(e),seconds=time.perf_counter()-t)
t=time.perf_counter()
with concurrent.futures.ThreadPoolExecutor(max_workers=4) as ex:out=list(ex.map(lambda kv:go(*kv),urls.items()))
(R/'retrieval.json').write_text(json.dumps(dict(entries=out,wall_seconds=time.perf_counter()-t),indent=2));print(out)
