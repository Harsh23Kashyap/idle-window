from pathlib import Path
import argparse,json,hashlib
ap=argparse.ArgumentParser();ap.add_argument('left');ap.add_argument('right');a=ap.parse_args();p,q=Path(a.left),Path(a.right)
fs=sorted(str(f.relative_to(p))for f in p.rglob('*')if f.is_file());gs=sorted(str(f.relative_to(q))for f in q.rglob('*')if f.is_file());assert fs==gs
bad=[f for f in fs if(p/f).read_bytes()!=(q/f).read_bytes()];assert not bad,bad
print(json.dumps({'files':len(fs),'all_bytes_equal':True,'left':a.left,'right':a.right}))
