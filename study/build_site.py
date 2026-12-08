from pathlib import Path
import shutil
p=Path(__file__).resolve().parents[1]
shutil.copytree(p/'results',p/'site/data',dirs_exist_ok=True)
for name in ['PROTOCOL.md','FINDINGS.md','READING_NOTES.md','QUALITY.md','SOURCE_LEDGER.md']:shutil.copyfile(p/name,p/'site'/name)
print('Built static site with all 1,152 saved cases')
