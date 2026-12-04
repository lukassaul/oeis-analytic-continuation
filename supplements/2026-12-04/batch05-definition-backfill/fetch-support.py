from pathlib import Path
import urllib.request,concurrent.futures,time,json,hashlib
R=Path(__file__).parent;D=R/'support';D.mkdir(exist_ok=True);t=time.perf_counter();PIN='22f61a38082e35fa4d80f1b8c92d0874238bd522'
def get(n):
 a=f'A{n:06}';url=f'https://raw.githubusercontent.com/oeis/oeisdata/{PIN}/seq/{a[:4]}/{a}.seq';q=time.perf_counter();b=urllib.request.urlopen(url,timeout=25).read();(D/f'{a}.seq').write_bytes(b);return dict(oeis=a,url=url,sha256=hashlib.sha256(b).hexdigest(),seconds=time.perf_counter()-q)
with concurrent.futures.ThreadPoolExecutor(max_workers=4) as pool:out=list(pool.map(get,[293,294,334,335,390,391,416,417,427,428]))
(R/'support-retrieval.json').write_text(json.dumps(dict(files=out,wall_seconds=time.perf_counter()-t),indent=2)+'\n')
for p in sorted(D.glob('*')):
 print('\n###',p.name);print('\n'.join(l for l in p.read_text().splitlines() if l[1] in 'NOCF'))
