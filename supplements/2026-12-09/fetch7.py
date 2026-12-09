import urllib.request,time,hashlib,json,concurrent.futures,pathlib
R=pathlib.Path(__file__).parent;(R/'primary').mkdir(exist_ok=True)
urls={'harer':'https://people.mpim-bonn.mpg.de/zagier/files/doi/10.1007/BF01390325/fulltext.pdf','orchard421':'https://neilsloane.com/doc/ORCHARD/scan_635201518_1.jpg','orchard422':'https://neilsloane.com/doc/ORCHARD/scan_635202623_1.jpg'}
def get(z):
 n,u=z;t=time.perf_counter()
 try:
  b=urllib.request.urlopen(u,timeout=30).read();(R/'primary'/n).write_bytes(b);return dict(name=n,url=u,bytes=len(b),sha256=hashlib.sha256(b).hexdigest(),seconds=time.perf_counter()-t,format='PDF' if b.startswith(b'%PDF') else 'text')
 except Exception as e:return dict(name=n,url=u,error=str(e),seconds=time.perf_counter()-t)
t=time.perf_counter();out=list(concurrent.futures.ThreadPoolExecutor(4).map(get,urls.items()));json.dump(dict(entries=out,wall_seconds=time.perf_counter()-t),open(R/'retrieval7.json','w'),indent=2);print(out)
