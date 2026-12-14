from pathlib import Path
import urllib.request,time,json,hashlib,concurrent.futures,difflib,sys
R=Path(__file__).parent;pin=sys.argv[1];P=json.load(open(R/'inputs.json'))['pointer'];ids=[a for a in P['pending_definition_gaps_inherited_and_new']+P['historical_gap_backfill_pending'] if a not in ['A006861','A007006']];D=R/'refresh';D.mkdir(exist_ok=True)
def go(a):
 u=f'https://raw.githubusercontent.com/oeis/oeisdata/{pin}/seq/{a[:4]}/{a}.seq';t=time.perf_counter()
 try:
  b=urllib.request.urlopen(u,timeout=20).read();assert b.startswith(('%I '+a).encode());(D/(a+'.seq')).write_bytes(b);old=(R/'sources'/(a+'.seq')).read_bytes();changed=b!=old
  if changed:(D/(a+'.diff')).write_text(''.join(difflib.unified_diff(old.decode().splitlines(True),b.decode().splitlines(True),fromfile='prior',tofile=pin)))
  return dict(oeis=a,url=u,sha256=hashlib.sha256(b).hexdigest(),bytes=len(b),changed=changed,seconds=time.perf_counter()-t)
 except Exception as e:return dict(oeis=a,url=u,error=str(e),seconds=time.perf_counter()-t)
t=time.perf_counter()
with concurrent.futures.ThreadPoolExecutor(max_workers=4) as ex:out=list(ex.map(go,ids))
(R/'refresh-log.json').write_text(json.dumps(dict(pinned_commit=pin,entries=out,wall_seconds=time.perf_counter()-t,scope='Retrieval/change detection only. Unexamined rows remain PENDING.'),indent=2)+'\n');print(dict(retrieved=sum('error' not in e for e in out),failures=[e for e in out if 'error' in e],changed=[e['oeis'] for e in out if e.get('changed')],wall_seconds=time.perf_counter()-t))
