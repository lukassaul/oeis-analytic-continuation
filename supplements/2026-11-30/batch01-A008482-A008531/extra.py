x,z=s.symbols('x z')
for a,p in json.load(open(R/'positives.json')).items():
 a=int(a);add(a,p['formula'],p['domain'],p['proof'])

exec((R/'verify.py').read_text().split("if __name__==")[0]);checks.update(run())
