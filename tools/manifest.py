from pathlib import Path
import hashlib,json,re
p=Path(__file__).resolve().parents[1]
allowed=['.gitignore','.github','inputs','study','tools','results','site','evidence','README.md','READING_NOTES.md','PROTOCOL.md','FINDINGS.md','QUALITY.md','SOURCE_LEDGER.md','LICENSE']
files=[]
for name in allowed:
 f=p/name
 files.extend([f]if f.is_file()else sorted(z for z in f.rglob('*')if z.is_file()and'__pycache__'not in z.parts))
files=sorted(set(files));bad=[]
patterns=[r'gh[pousr]_[A-Za-z0-9]{20,}',r'github_pat_[A-Za-z0-9_]{20,}',r'AKIA[0-9A-Z]{16}',r'-----BEGIN [A-Z ]*PRIVATE KEY-----',r'sharing_token=',r'/Users/harshkashyap/',r'(?i)\b(?:api_key|access_token|client_secret)\s*[:=]\s*[\"\'][A-Za-z0-9_-]{15,}']
for f in files:
 if f.suffix=='.py'and f.name=='manifest.py':continue
 s=f.read_text(errors='replace')
 if any(re.search(pattern,s)for pattern in patterns):bad.append(str(f.relative_to(p)))
assert not bad,bad
x={'scope':'Reviewed public derivative. Original scientific inputs and results retained; source acquisitions, correspondence, browser harness and private execution history excluded.','prospective_root_commit':'e7be28b','self_excluded':'This manifest omits its own bytes to avoid a circular hash.','files':[{'path':str(f.relative_to(p)),'bytes':f.stat().st_size,'sha256':hashlib.sha256(f.read_bytes()).hexdigest()}for f in files]}
(p/'PUBLICATION_MANIFEST.json').write_text(json.dumps(x,indent=2)+'\n');print('Reviewed',len(files),'files; secret-pattern scan passed')
