import urllib.request,concurrent.futures,pathlib
r=pathlib.Path(__file__).parent
commit='22f61a38082e35fa4d80f1b8c92d0874238bd522'
def get(n):
 a=f'A{n:06}';p=r/'sources'/f'{a}.seq'
 try:
  p.write_bytes(urllib.request.urlopen(f'https://raw.githubusercontent.com/oeis/oeisdata/{commit}/seq/A005/{a}.seq',timeout=30).read());return a+' OK'
 except Exception as e:return a+' FAILED '+str(e)
with concurrent.futures.ThreadPoolExecutor(max_workers=4) as ex:
 for s in ex.map(get,range(5152,5172)):print(s,flush=True)
