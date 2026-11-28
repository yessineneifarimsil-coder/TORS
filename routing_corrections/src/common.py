import hashlib,json,os,sys,shutil
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]
for p in [ROOT/'runtime',ROOT.parent/'.sumo_runtime']:
    if p.exists(): sys.path.insert(0,str(p))
POLICIES=['SP','DTT','ECO','TECO']
CRITERIA=['time_s','co2_g','p95_s']
def dump(path,obj):
    path=Path(path);path.parent.mkdir(parents=True,exist_ok=True)
    path.write_text(json.dumps(obj,indent=2,sort_keys=True,allow_nan=False)+'\n')
def read(path): return json.loads(Path(path).read_text())
def sha(path):return hashlib.sha256(Path(path).read_bytes()).hexdigest()
def objsha(obj):return hashlib.sha256(json.dumps(obj,sort_keys=True).encode()).hexdigest()
def binary(name):
    import sumo
    p=Path(sumo.__file__).parent/'bin'/name
    return str(p) if p.exists() else shutil.which(name)
def xml(root,path):
    import xml.etree.ElementTree as E
    E.indent(root);E.ElementTree(root).write(path,encoding='utf-8',xml_declaration=True)
