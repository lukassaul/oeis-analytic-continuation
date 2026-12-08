from pathlib import Path
import urllib.request,concurrent.futures,time,json,hashlib,subprocess
R=Path(__file__).parent;(R/'primary').mkdir(exist_ok=True)
urls={'knuth':'https://electronicsandbooks.com/edt/manual/Magazine/M/Mathematics%20of%20Computation/1960-2002/pdf/1970_v024_n112/2004628.pdf','domb':'https://oeis.org/A007239/a007239.pdf','robillard':'https://oeis.org/A001548/a001548.pdf','saw':'https://oeis.org/A002976/a002976.cpp.txt','grant':'https://link.springer.com/content/pdf/10.1007/BFb0057373.pdf','beyer':'https://www.sciencedirect.com/science/article/pii/0097316572900246/pdf','muroga':'https://oeis.org/A002077/a002077.pdf','berman':'https://oeis.org/A007153/a007153.pdf'}
def f(kv):
 k,u=kv;t=time.perf_counter()
 try:
  b=urllib.request.urlopen(urllib.request.Request(u,headers={'User-Agent':'OEIS research; bounded source recovery'}),timeout=25).read();ext='.pdf' if b.startswith(b'%PDF') else '.txt';p=R/'primary'/(k+ext);p.write_bytes(b)
  if ext=='.pdf':subprocess.run(['pdftotext','-layout',str(p),str(p.with_suffix('.txt'))],check=False,capture_output=True)
  return dict(name=k,url=u,bytes=len(b),sha256=hashlib.sha256(b).hexdigest(),seconds=time.perf_counter()-t,status='retrieved',file=str(p))
 except Exception as e:return dict(name=k,url=u,status='failed',error=str(e),seconds=time.perf_counter()-t)
t=time.perf_counter()
with concurrent.futures.ThreadPoolExecutor(max_workers=4) as ex:rows=list(ex.map(f,urls.items()))
(R/'primary-retrieval.json').write_text(json.dumps(dict(entries=rows,wall_seconds=time.perf_counter()-t),indent=2)+'\n');print(json.dumps(rows))
