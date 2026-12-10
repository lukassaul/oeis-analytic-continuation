exec(open('run-2026-12-10/fetch2.py').read().split('t=time.perf_counter();out=')[0])
us={'twographs':'https://research.tue.nl/files/2498383/252951.pdf','bersani':'https://www.maths.tcd.ie/EMIS/journals/INTEGERS/papers/kg1/kg1.pdf','bersani2':'https://www.sbai.uniroma1.it/~alberto.bersani/REVISED_38.pdf'}
t=time.perf_counter();out=list(concurrent.futures.ThreadPoolExecutor(4).map(get,us.items()));json.dump(dict(entries=out,wall_seconds=time.perf_counter()-t),open(R/'retrieval5.json','w'),indent=2);print(out)
