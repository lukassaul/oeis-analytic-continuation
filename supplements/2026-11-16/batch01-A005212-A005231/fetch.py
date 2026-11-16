import pathlib,urllib.request,concurrent.futures
r=pathlib.Path(__file__).parent;pin='22f61a38082e35fa4d80f1b8c92d0874238bd522';(r/'sources').mkdir(exist_ok=True)
def get(n):
 a=f'A{n:06}';(r/'sources'/(a+'.seq')).write_bytes(urllib.request.urlopen(f'https://raw.githubusercontent.com/oeis/oeisdata/{pin}/seq/{a[:4]}/{a}.seq',timeout=30).read());return a
with concurrent.futures.ThreadPoolExecutor(max_workers=4) as ex:
 for a in ex.map(get,[*range(5212,5232),638]):print(a,flush=True)
