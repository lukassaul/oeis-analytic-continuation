from pathlib import Path
import urllib.request,concurrent.futures,time,json,hashlib,subprocess
R=Path(__file__).parent;(R/'primary').mkdir(exist_ok=True)
urls={'lattice':'https://neilsloane.com/doc/Me220.pdf','holtonmckay':'https://users.cecs.anu.edu.au/~bdm/papers/HoltonMcKay.pdf','meanders':'https://oeis.org/A005316/a005316_1.pdf','hofri':'https://oeis.org/A007411/a007411.pdf','loebvote':'https://arxiv.org/pdf/math/9502223','kocay':'https://www.combinatorialmath.ca/G&G/articles/Reconstruction.pdf','qorders':'https://oeis.org/A006870/a006870.pdf','repfigit':'https://oeis.org/A007791/a007791.pdf'}
def f(kv):
 k,u=kv;t=time.perf_counter()
 try:
  b=urllib.request.urlopen(urllib.request.Request(u,headers={'User-Agent':'OEIS research; bounded source recovery'}),timeout=25).read();ext='.pdf' if b.startswith(b'%PDF') else '.txt';p=R/'primary'/(k+ext);p.write_bytes(b)
  if ext=='.pdf':subprocess.run(['pdftotext','-layout',str(p),str(p.with_suffix('.txt'))],check=False,capture_output=True)
  return dict(name=k,url=u,bytes=len(b),sha256=hashlib.sha256(b).hexdigest(),seconds=time.perf_counter()-t,status='retrieved',file=str(p))
 except Exception as e:return dict(name=k,url=u,status='failed',error=str(e),seconds=time.perf_counter()-t)
t=time.perf_counter()
with concurrent.futures.ThreadPoolExecutor(max_workers=4) as ex:rows=list(ex.map(f,urls.items()))
(R/'primary-retrieval4.json').write_text(json.dumps(dict(entries=rows,wall_seconds=time.perf_counter()-t),indent=2)+'\n');print(json.dumps(rows))
