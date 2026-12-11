from pathlib import Path
import urllib.request,time,json,hashlib,concurrent.futures
R=Path(__file__).parent;(R/'primary').mkdir(exist_ok=True)
urls={'potts3':'https://electronicsandbooks.com/edt/manual/Magazine/J/Journal%20of%20Physics%20A%20Mathematical%20and%20Theoretical/1979%20Volume%2012/0305-4470_12_9_026.pdf','siegalcam':'https://www.cambridge.org/core/services/aop-cambridge-core/content/view/2F4A3BBE8A6237461BAEE99D233A5757/S0027763000003391a.pdf/div-class-title-siegel-modular-forms-and-theta-series-attached-to-quaternion-algebras-div.pdf'}
def go(k,u):
 t=time.perf_counter()
 try:
  b=urllib.request.urlopen(u,timeout=20).read();(R/'primary'/k).write_bytes(b);return dict(name=k,url=u,bytes=len(b),sha256=hashlib.sha256(b).hexdigest(),seconds=time.perf_counter()-t,pdf=b.startswith(b'%PDF'))
 except Exception as e:return dict(name=k,url=u,error=str(e),seconds=time.perf_counter()-t)
t=time.perf_counter()
with concurrent.futures.ThreadPoolExecutor(max_workers=3) as ex:out=list(ex.map(lambda kv:go(*kv),urls.items()))
(R/'retrieval4.json').write_text(json.dumps(dict(entries=out,wall_seconds=time.perf_counter()-t),indent=2));print(out)
