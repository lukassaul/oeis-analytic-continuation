import urllib.request,concurrent.futures,pathlib
r=pathlib.Path(__file__).parent
pin="22f61a38082e35fa4d80f1b8c92d0874238bd522"
def get(n):
 a=f"A{n:06}";p=r/"sources"/(a+".seq")
 p.write_bytes(urllib.request.urlopen(f"https://raw.githubusercontent.com/oeis/oeisdata/{pin}/seq/A005/{a}.seq",timeout=30).read());return a
with concurrent.futures.ThreadPoolExecutor(max_workers=4) as ex:
 for a in ex.map(get,range(5172,5192)):print(a,flush=True)
