exec(open('run-2026-12-10/fetch2.py').read().split('t=time.perf_counter();out=')[0])
us={'ising':'https://www.lpthe.jussieu.fr/~zuber/MesPapiers/ipz_NP83.pdf','keith':'https://cadaeic.net/keithnum.htm','best':'https://neilsloane.com/doc/Me185.pdf','reingold':'https://epubs.siam.org/doi/pdf/10.1137/0220010'}
t=time.perf_counter();out=list(concurrent.futures.ThreadPoolExecutor(4).map(get,us.items()));json.dump(dict(entries=out,wall_seconds=time.perf_counter()-t),open(R/'retrieval6.json','w'),indent=2);print(out)
