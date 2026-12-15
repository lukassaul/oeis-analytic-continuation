from pathlib import Path
import urllib.request,concurrent.futures,time,json,hashlib
R=Path(__file__).parent
U={'costas':'https://www.sfu.ca/~jed/Papers/Jedwab%20Wodlinger.%20Costas%20Structural.%202014.pdf','gould':'https://oeis.org/A002998/a002998.pdf','kubo':'https://oeis.org/A004001/a004001_5.pdf','thue':'https://oeis.org/A001285/a001285.pdf','wilson':'https://oeis.org/A007402/a007402.pdf'}
def go(k,u):
 t=time.perf_counter()
 try:
  b=urllib.request.urlopen(u,timeout=20).read();(R/'primary'/k).write_bytes(b);return dict(id=k,url=u,sha256=hashlib.sha256(b).hexdigest(),bytes=len(b),pdf=b.startswith(b'%PDF'),seconds=time.perf_counter()-t)
 except Exception as e:return dict(id=k,url=u,error=str(e),seconds=time.perf_counter()-t)
t=time.perf_counter()
with concurrent.futures.ThreadPoolExecutor(max_workers=4) as e:out=list(e.map(lambda v:go(*v),U.items()))
(R/'retrieval.json').write_text(json.dumps(dict(entries=out,wall_seconds=time.perf_counter()-t),indent=2)+'\n');print(out)
