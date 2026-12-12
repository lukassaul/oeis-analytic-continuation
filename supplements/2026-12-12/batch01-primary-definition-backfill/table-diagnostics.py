from pathlib import Path
import json,re,time
R=Path(__file__).parent;t=time.perf_counter();txt=(R/'primary/buellback.txt').read_text();positive=txt[txt.index('Appendix 2: Tables,'):];A=positive[positive.index('Table 2A'):positive.index('Table 2B')];B=positive[positive.index('Table 2B'):];tests=[]
for num,section in [(3647,A),(3648,B)]:
 rows=[(int(d),int(h),s) for d,h,s in re.findall(r'\b(\d+)\s+(\d+)\s*([+-])',section)];rows=[r for r in rows if r[0]<10000];raw=(R/'sources'/f'A{num:06}.seq').read_text();actual=[int(x) for l in raw.splitlines() if l[:2] in ['%S','%T','%U'] for x in l[11:].split(',') if x.strip()];pred=[row[1] for row in rows[:len(actual)]];print(num,len(actual),len(pred),next(((i+1,a,b,rows[i]) for i,(a,b) in enumerate(zip(actual,pred)) if a!=b),None));tests.append(dict(oeis=f'A{num:06}',actual=actual,expected=pred,discriminants=[r[0] for r in rows[:len(actual)]],unit_norm_sign=[r[2] for r in rows[:len(actual)]],scope='Primary Table2A/2B OCR, finite exact integer table comparison; not independent class-number computation.'))
(R/'table-diagnostics.json').write_text(json.dumps(dict(tests=tests,seconds=time.perf_counter()-t),indent=2)+'\n')
