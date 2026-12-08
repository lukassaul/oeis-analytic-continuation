from pathlib import Path
import urllib.request,concurrent.futures,time,json,hashlib,subprocess
R=Path(__file__).parent;(R/'primary').mkdir(exist_ok=True)
urls={'potts':'https://arxiv.org/pdf/hep-lat/9312083','vohwinkel':'https://arxiv.org/pdf/hep-lat/9211052','blease':'https://iopscience.iop.org/article/10.1088/0022-3719/10/7/003/pdf','debell':'https://iopscience.iop.org/article/10.1088/0305-4470/16/13/040/pdf','watson':'https://www.sciencedirect.com/science/article/pii/S106279010860555X/pdf','cycles':'https://oeis.org/A006188/a006188.pdf','kimberling':'https://link.springer.com/content/pdf/10.1007/978-94-011-2058-6_39.pdf','canonical':'https://arxiv.org/pdf/math/0205301'}
def f(kv):
 k,u=kv;t=time.perf_counter()
 try:
  b=urllib.request.urlopen(urllib.request.Request(u,headers={'User-Agent':'OEIS research; bounded source recovery'}),timeout=25).read();ext='.pdf' if b.startswith(b'%PDF') else '.txt';p=R/'primary'/(k+ext);p.write_bytes(b)
  if ext=='.pdf':subprocess.run(['pdftotext','-layout',str(p),str(p.with_suffix('.txt'))],check=False,capture_output=True)
  return dict(name=k,url=u,bytes=len(b),sha256=hashlib.sha256(b).hexdigest(),seconds=time.perf_counter()-t,status='retrieved',file=str(p))
 except Exception as e:return dict(name=k,url=u,status='failed',error=str(e),seconds=time.perf_counter()-t)
t=time.perf_counter()
with concurrent.futures.ThreadPoolExecutor(max_workers=4) as ex:rows=list(ex.map(f,urls.items()))
(R/'primary-retrieval3.json').write_text(json.dumps(dict(entries=rows,wall_seconds=time.perf_counter()-t),indent=2)+'\n');print(json.dumps(rows))
