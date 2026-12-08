from pathlib import Path
import subprocess,concurrent.futures,time,json,os
os.environ['OMP_THREAD_LIMIT']='1'
R=Path(__file__).parent;t=time.perf_counter();jobs=[]
for name in ['steiner','beyer-letter','knight','muroga-table','groupread']:
 D=R/'primary'/name;D.mkdir(exist_ok=True);subprocess.run(['pdftoppm','-scale-to','1800','-png',str(R/'primary'/(name+'.pdf')),str(D/'p')],check=True,capture_output=True)
 jobs.extend(D.glob('*.png'))
def f(p):
 out=p.with_suffix('');subprocess.run(['tesseract',str(p),str(out),'--psm','3'],check=True,capture_output=True);return p.name
with concurrent.futures.ThreadPoolExecutor(max_workers=4) as ex:list(ex.map(f,jobs))
(R/'ocr-timing2.json').write_text(json.dumps(dict(pages=len(jobs),wall_seconds=time.perf_counter()-t))+'\n');print({'pages':len(jobs),'seconds':time.perf_counter()-t})
