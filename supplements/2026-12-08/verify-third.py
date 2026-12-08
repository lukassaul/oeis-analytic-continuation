from pathlib import Path
import json
R=Path(__file__).parent
d=json.load(open(R/"diagnostics-third.json"))
assert sum(len(t["actual"]) for t in d["tests"])==74
for t in d["tests"]:
 if "expected" in t: assert t["actual"]==t["expected"]
print("74 retained indexing comparisons; not all-index proof")
