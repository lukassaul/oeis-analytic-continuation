from pathlib import Path
import json,time
R=Path(__file__).parent;t=time.perf_counter();tests=[]
for n,v in json.load(open(R/'published-prefixes.json')).items():
 a=f'A{int(n):06}';raw=(R/'sources'/f'{a}.seq').read_text();ts=[int(x)for l in raw.splitlines()if l[1]in'STU'for x in l[11:].split(',')if x.strip()];o=int(next(l[11:]for l in raw.splitlines()if l[1]=='O').split(',')[0]);m=[{'index':o+i,'oeis':ts[i],'primary':b}for i,b in enumerate(v)if ts[i]!=b];tests.append(dict(oeis=a,actual=ts[:len(v)],published=v,mismatches=m))
assert sum(len(z['mismatches'])for z in tests)==1
json.dump(dict(tests=tests,exact_small_comparisons=sum(len(z['actual'])for z in tests),seconds=time.perf_counter()-t,scope='Published prefix/index diagnostics, not proof or independent enumeration.'),open(R/'diagnostics.json','w'),indent=2);print(sum(len(z['actual'])for z in tests))
