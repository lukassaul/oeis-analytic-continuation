from pathlib import Path
import sys,re
R=Path(__file__).parent
for n in range(int(sys.argv[1]),int(sys.argv[2])+1):
 p=R/'sources'/f'A{n:06}.seq'
 if not p.exists():continue
 ls=p.read_text().splitlines();f=lambda k:[l[11:] for l in ls if l[:2]=='%'+k]
 print('\n',n,' | '.join(f('N')),'OFFSET',f('O'),'FIRST',','.join(f('S')).split(',')[:8]);print('FORMULAS',f('F'));print('REFERENCES',[re.sub('<[^>]*>','',l)[:160] for l in f('D')+f('H')][:5]);print('PROGRAMS', f('t')+f('p')+f('o'));print('FLAGS',[l for l in f('C') if re.search('conject|err|except|initial|empir|offset',l,re.I)][:5])


