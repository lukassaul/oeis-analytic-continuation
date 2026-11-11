import concurrent.futures,urllib.request,pathlib
root=pathlib.Path(__file__).parent
commit='22f61a38082e35fa4d80f1b8c92d0874238bd522'
def get(n):
 aid=f'A{n:06}';p=root/'sources'/f'{aid}.seq'
 try:
  p.write_bytes(urllib.request.urlopen(f'https://raw.githubusercontent.com/oeis/oeisdata/{commit}/seq/A005/{aid}.seq',timeout=30).read());return aid+' OK'
 except Exception as e:return aid+' FAILED '+str(e)
with concurrent.futures.ThreadPoolExecutor(max_workers=4) as ex:
 for s in ex.map(get,range(5112,5132)):print(s,flush=True)
