from pathlib import Path
import sys,re
for n in range(int(sys.argv[1]),int(sys.argv[2])+1):
 p=Path(__file__).parent/'sources'/f'A{n:06}.seq'
 if not p.exists():continue
 ls=p.read_text().splitlines();print('\n'+p.stem)
 for l in ls:
  if l[:2] in ['%N','%O','%S']:print(l)
 print('FORMULAS:', '\n'.join(l[11:] for l in ls if l.startswith('%F')))
 print('REF TRAIL:', '; '.join(re.sub('<[^>]*>','',l[11:])[:100] for l in ls if l[:2] in ['%D','%H']))
 print('FLAGS:', '\n'.join(l for l in ls if l.startswith('%C') and re.search('conject|error|wrong|offset|initial|finite|leading|except|also|recurrence',l,re.I)))


