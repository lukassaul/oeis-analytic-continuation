for a,p in json.load(open(R/'positives.json')).items():add(int(a),p['formula'],p['domain'],p['proof'])
