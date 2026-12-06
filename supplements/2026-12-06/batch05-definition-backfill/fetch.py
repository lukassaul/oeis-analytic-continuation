from pathlib import Path
import urllib.request,json,time,hashlib,concurrent.futures,sys
R=Path(__file__).parent;D=R/'java';D.mkdir(exist_ok=True);PIN=sys.argv[1];ids=json.load(open(R/(sys.argv[2] if len(sys.argv)>2 else 'coord-selected.json')));t=time.perf_counter()
def get(a):
 path=f'src/irvine/oeis/a{a[1:4]}/{a}.java' if a.startswith('A') else 'src/irvine/oeis/recur/'+a+'.java';url=f'https://raw.githubusercontent.com/archmageirvine/joeis/{PIN}/{path}';q=time.perf_counter()
 try:
  b=urllib.request.urlopen(url,timeout=25).read();(D/(a+'.java')).write_bytes(b);return dict(name=a,url=url,status='retrieved',sha256=hashlib.sha256(b).hexdigest(),seconds=time.perf_counter()-q)
 except Exception as e:return dict(name=a,url=url,status='pending',error=str(e),seconds=time.perf_counter()-q)
with concurrent.futures.ThreadPoolExecutor(max_workers=4) as pool:out=list(pool.map(get,ids+['CoordinationSequence','GeneratingFunctionSequence']))
(R/(sys.argv[3] if len(sys.argv)>3 else 'java-retrieval.json')).write_text(json.dumps(dict(commit=PIN,files=out,wall_seconds=time.perf_counter()-t),indent=2)+'\n');print({'retrieved':sum(z['status']=='retrieved' for z in out),'failed':[z['name'] for z in out if z['status']!='retrieved'],'seconds':time.perf_counter()-t})
