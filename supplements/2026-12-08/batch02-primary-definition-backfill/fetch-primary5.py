from pathlib import Path
import urllib.request,concurrent.futures,time,json,hashlib,subprocess
R=Path(__file__).parent;(R/'primary').mkdir(exist_ok=True)
urls={'ffree':'https://fpsac-archive.github.io/FPSAC92/POSTERS/Bouchard_proc.pdf','holton38':'https://users.cecs.anu.edu.au/~bdm/papers/HoltonCubic38.pdf','holtonbipartite':'https://users.cecs.anu.edu.au/~bdm/papers/HoltonCubicBipartite.pdf','tournaments':'https://oeis.org/A003505/a003505.pdf','loebvote2':'https://arxiv.org/pdf/math/9502224','knuth2':'https://cs.stanford.edu/~knuth/papers/solid.pdf'}
def f(kv):
 k,u=kv;t=time.perf_counter()
 try:
  b=urllib.request.urlopen(urllib.request.Request(u,headers={'User-Agent':'OEIS research; bounded source recovery'}),timeout=25).read();ext='.pdf' if b.startswith(b'%PDF') else '.txt';p=R/'primary'/(k+ext);p.write_bytes(b)
  if ext=='.pdf':subprocess.run(['pdftotext','-layout',str(p),str(p.with_suffix('.txt'))],check=False,capture_output=True)
  return dict(name=k,url=u,bytes=len(b),sha256=hashlib.sha256(b).hexdigest(),seconds=time.perf_counter()-t,status='retrieved',file=str(p))
 except Exception as e:return dict(name=k,url=u,status='failed',error=str(e),seconds=time.perf_counter()-t)
t=time.perf_counter()
with concurrent.futures.ThreadPoolExecutor(max_workers=4) as ex:rows=list(ex.map(f,urls.items()))
(R/'primary-retrieval5.json').write_text(json.dumps(dict(entries=rows,wall_seconds=time.perf_counter()-t),indent=2)+'\n');print(json.dumps(rows))
