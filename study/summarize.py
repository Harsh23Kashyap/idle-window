from pathlib import Path
from fractions import Fraction as F
import json
import argparse
ap=argparse.ArgumentParser();ap.add_argument('--out',default='results');args=ap.parse_args();p=Path.cwd();out=Path(args.out);idx=json.loads((out/'index.json').read_text());groups={};witnesses={};allcases=[]
for r in idx:
 c=json.loads((out/r['path']).read_text());m=c['methods'];b=F(m['resident']['nominal_mj']);ce=F(m['certified']['nominal_mj']);o=F(m['oracle']['nominal_mj']);g=groups.setdefault(c['hardware'],{'contexts':0,'certificate_better_than_resident':0,'certificate_ties_resident':0,'certificate_matches_oracle':0,'certificate_trails_oracle':0,'resident_sum_mj':F(0),'certificate_sum_mj':F(0),'oracle_sum_mj':F(0),'timeout1_vs_certificate':{'lower':0,'equal':0,'higher':0},'break_even_vs_certificate':{'lower':0,'equal':0,'higher':0},'nominal_oracle_infeasible_corner_contexts':0,'certified_off_intervals':0,'nominal_oracle_off_intervals':0})
 g['contexts']+=1;g['certificate_better_than_resident']+=ce<b;g['certificate_ties_resident']+=ce==b;g['certificate_matches_oracle']+=ce==o;g['certificate_trails_oracle']+=ce>o;g['resident_sum_mj']+=b;g['certificate_sum_mj']+=ce;g['oracle_sum_mj']+=o;g['nominal_oracle_infeasible_corner_contexts']+=any(x is None for x in m['oracle']['corner_totals_mj']);g['certified_off_intervals']+=m['certified']['wake_count'];g['nominal_oracle_off_intervals']+=m['oracle']['wake_count']
 for key in ['timeout1','break_even']:
  en=F(m[key]['nominal_mj']);g[key+'_vs_certificate']['lower'if en<ce else'equal'if en==ce else'higher']+=1
 if ce>o and 'missed_benefit'not in witnesses:witnesses['missed_benefit']=c['id']
 if ce<b and 'certified_saving'not in witnesses:witnesses['certified_saving']=c['id']
 if any(x is None for x in m['oracle']['corner_totals_mj'])and'oracle_timing_risk'not in witnesses:witnesses['oracle_timing_risk']=c['id']
 if F(m['timeout1']['nominal_mj'])>b and 'timeout_loss'not in witnesses:witnesses['timeout_loss']=c['id']
 if F(m['break_even']['nominal_mj'])<ce and 'online_lower_but_delayed'not in witnesses:witnesses['online_lower_but_delayed']=c['id']
for g in groups.values():
 for k,v in list(g.items()):
  if isinstance(v,F):g[k]=str(v)
report={'groups':groups,'witnesses':witnesses,'note':'Sums describe this finite authored cohort; no random-workload estimate. Online controls permit 0.5 seconds extra delay, offline controls require no added delay. The offline oracle is a lower bound only for the no-added-delay warm/cold feasible choices.'}
(out/'utility.json').write_text(json.dumps(report,indent=2)+'\n');print(json.dumps(report,indent=2))
