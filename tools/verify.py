from pathlib import Path
import hashlib,json,re,subprocess
p=Path(__file__).resolve().parents[1]
for f,sha in json.loads((p/'inputs/seal.json').read_text())['files'].items():assert hashlib.sha256((p/f).read_bytes()).hexdigest()==sha,f
files=sorted(f for f in(p/'results').rglob('*')if f.is_file());assert len(files)==1156
for f in files:assert f.read_bytes()==(p/'site/data'/f.relative_to(p/'results')).read_bytes()
for n in ['PROTOCOL.md','FINDINGS.md','READING_NOTES.md','QUALITY.md','SOURCE_LEDGER.md']:assert(p/n).read_bytes()==(p/'site'/n).read_bytes()
idx=json.loads((p/'results/index.json').read_text());assert len(idx)==1152
for r in idx:assert hashlib.sha256((p/'results'/r['path']).read_bytes()).hexdigest()==r['sha256']
subprocess.run(['node','--check',str(p/'site/app.js')],check=True)
html=(p/'site/index.html').read_text();ids=re.findall(r'\bid="([^"]+)"',html);assert len(ids)==len(set(ids))
assert 'What happens<br> between' in html
print(json.dumps({'input_seals_valid':True,'scientific_files':len(files),'all_site_scientific_bytes_equal':True,'case_hashes':len(idx),'javascript_syntax':True,'unique_dom_ids':len(ids)}))
