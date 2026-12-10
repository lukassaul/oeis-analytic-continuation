exec(open('run-2026-12-10/fetch2.py').read().split('t=time.perf_counter();out=')[0].replace("us={'tuscan'", "us={'tuscan'"))
us={'codata':'https://physics.nist.gov/cuu/pdf/all.pdf','mckeon':'https://oeis.org/A003609/a003609_1.pdf','mckeonletter':'https://oeis.org/A003609/a003609.pdf','enting1992':'https://onlinelibrary.wiley.com/doi/pdf/10.1002/rsa.3240030407'}
t=time.perf_counter();out=list(concurrent.futures.ThreadPoolExecutor(4).map(get,us.items()));json.dump(dict(entries=out,wall_seconds=time.perf_counter()-t),open(R/'retrieval3.json','w'),indent=2);print(out)
