import urllib.request,time,hashlib,json,concurrent.futures,pathlib
R=pathlib.Path(__file__).parent;(R/'primary').mkdir(exist_ok=True)
urls={'dutour':'https://oeis.org/A007193/a007193.pdf','song':'https://coding.yonsei.ac.kr/publications/international_conference/pdf/inter_conf_2.pdf','buchmann':'https://www.ams.org/journals/mcom/1987-48-177/S0025-5718-1987-0866097-1/S0025-5718-1987-0866097-1.pdf','cameron':'https://cs.uwaterloo.ca/journals/JIS/VOL3/groups.html','shanks':'https://oeis.org/A003419/a003419.pdf'}
def get(z):
 n,u=z;t=time.perf_counter()
 try:
  b=urllib.request.urlopen(u,timeout=30).read();(R/'primary'/n).write_bytes(b);return dict(name=n,url=u,bytes=len(b),sha256=hashlib.sha256(b).hexdigest(),seconds=time.perf_counter()-t,format='PDF' if b.startswith(b'%PDF') else 'text')
 except Exception as e:return dict(name=n,url=u,error=str(e),seconds=time.perf_counter()-t)
t=time.perf_counter();out=list(concurrent.futures.ThreadPoolExecutor(4).map(get,urls.items()));json.dump(dict(entries=out,wall_seconds=time.perf_counter()-t),open(R/'retrieval.json','w'),indent=2);print(out)
