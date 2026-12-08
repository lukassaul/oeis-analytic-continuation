from pathlib import Path
import subprocess,os,concurrent.futures,time,json
os.environ['OMP_THREAD_LIMIT']='1';R=Path(__file__).parent;t=time.perf_counter();jobs=[]
for name,ps in [('tournaments',[1,2,29,30]),('ffree',[4,5,7])]:
 D=R/'primary'/name;D.mkdir(exist_ok=True)
 for p in ps:
  o=D/('p'+str(p));subprocess.run(['pdftoppm','-f',str(p),'-l',str(p),'-scale-to','1800','-singlefile','-png',str(R/'primary'/(name+'.pdf')),str(o)],check=True,capture_output=True);jobs.append(o)
def f(p):subprocess.run(['tesseract',str(p)+'.png',str(p),'--psm','3'],check=True,capture_output=True)
with concurrent.futures.ThreadPoolExecutor(max_workers=4) as ex:list(ex.map(f,jobs))
(R/'ocr-selected-timing.json').write_text(json.dumps(dict(pages=len(jobs),wall_seconds=time.perf_counter()-t))+'\n')
