from pathlib import Path
import urllib.request,concurrent.futures,time,json
R=Path(__file__).parent;PIN='22f61a38082e35fa4d80f1b8c92d0874238bd522'
def get(n):
 a=f'A{n:06}';p=R/'sources'/(a+'.seq');t=time.time()
 try:
  if not p.exists():p.write_bytes(urllib.request.urlopen(f'https://raw.githubusercontent.com/oeis/oeisdata/{PIN}/seq/{a[:4]}/{a}.seq',timeout=30).read())
  return {'oeis':a,'seconds':time.time()-t,'status':'retrieved'}
 except Exception as e:return {'oeis':a,'seconds':time.time()-t,'status':'failed','error':str(e)}
t=time.time()
with concurrent.futures.ThreadPoolExecutor(max_workers=4) as ex:res=list(ex.map(get,[int(e['oeis_id'][1:]) for e in json.load(open(R/'historical-gaps.json'))]))
(R/'retrieval-gaps.json').write_text(json.dumps({'wall_seconds':time.time()-t,'files':res},indent=2));print('retrieved',sum(v['status']=='retrieved' for v in res),'seconds',time.time()-t)


