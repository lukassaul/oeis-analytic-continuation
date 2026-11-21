from pathlib import Path
exec((Path(__file__).parent/'header.py').read_text())
exec((R/'handlers2.py').read_text())
exec((R/'handlers3.py').read_text())
pending_records=[]
exec((R/'handlers4.py').read_text())
literature_overrides={};candidate_overrides={}
exec((R/'handlers5.py').read_text())
exec((R/'handlers6.py').read_text())
exec((R/'tail.py').read_text())

