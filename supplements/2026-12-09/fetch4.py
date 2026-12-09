import urllib.request,time,hashlib,json,concurrent.futures,pathlib
R=pathlib.Path(__file__).parent;(R/'primary').mkdir(exist_ok=True)
urls={'knuthmirror':'https://electronicsandbooks.com/edt/manual/Magazine/M/Mathematics%20of%20Computation/1960-2002/pdf/1970_v024_n112/2004628.pdf','twographs':'https://research.tue.nl/files/2498383/252951.pdf'}
def get(z):
 n,u=z;t=time.perf_counter()
 try:
  b=urllib.request.urlopen(u,timeout=30).read();(R/'primary'/n).write_bytes(b);return dict(name=n,url=u,bytes=len(b),sha256=hashlib.sha256(b).hexdigest(),seconds=time.perf_counter()-t,format='PDF' if b.startswith(b'%PDF') else 'text')
 except Exception as e:return dict(name=n,url=u,error=str(e),seconds=time.perf_counter()-t)
t=time.perf_counter();out=list(concurrent.futures.ThreadPoolExecutor(4).map(get,urls.items()));json.dump(dict(entries=out,wall_seconds=time.perf_counter()-t),open(R/'retrieval4.json','w'),indent=2);print(out)
