from pathlib import Path
import urllib.request,concurrent.futures,time,json,hashlib,subprocess
R=Path(__file__).parent;(R/'primary').mkdir(exist_ok=True)
urls={'steiner':'https://oeis.org/A006181/a006181.pdf','knuth':'https://www.ams.org/journals/mcom/1970-24-112/S0025-5718-1970-0277401-7/S0025-5718-1970-0277401-7.pdf','beyer-letter':'https://oeis.org/A005208/a005208.pdf','knight':'https://oeis.org/A007077/a007077.pdf','muroga-table':'https://oeis.org/A000371/a000371.pdf','maps':'https://www.sciencedirect.com/science/article/pii/0095895672900494/pdf','groupread':'https://oeis.org/A000684/a000684_1.pdf','rubik':'https://oeis.org/A003633/a003633_1.pdf'}
def f(kv):
 k,u=kv;t=time.perf_counter()
 try:
  b=urllib.request.urlopen(urllib.request.Request(u,headers={'User-Agent':'OEIS research; bounded source recovery'}),timeout=25).read();ext='.pdf' if b.startswith(b'%PDF') else '.txt';p=R/'primary'/(k+ext);p.write_bytes(b)
  if ext=='.pdf':subprocess.run(['pdftotext','-layout',str(p),str(p.with_suffix('.txt'))],check=False,capture_output=True)
  return dict(name=k,url=u,bytes=len(b),sha256=hashlib.sha256(b).hexdigest(),seconds=time.perf_counter()-t,status='retrieved',file=str(p))
 except Exception as e:return dict(name=k,url=u,status='failed',error=str(e),seconds=time.perf_counter()-t)
t=time.perf_counter()
with concurrent.futures.ThreadPoolExecutor(max_workers=4) as ex:rows=list(ex.map(f,urls.items()))
(R/'primary-retrieval2.json').write_text(json.dumps(dict(entries=rows,wall_seconds=time.perf_counter()-t),indent=2)+'\n');print(json.dumps(rows))
