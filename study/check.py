"""Independent reconstruction; does not import the producer."""
from pathlib import Path
from fractions import Fraction
from itertools import product
import json,hashlib,argparse,copy
R=Fraction

def reconstruct_traces():
 a=['0.25','0.5','1','2','3','5','8','12','20','40','90'];rows=[]
 for k in range(8):rows.append(('constant',[a[k]]*8))
 for k in range(8):rows.append(('alternating',[a[k]if j%2==0 else a[-1]for j in range(8)]))
 for k in range(16):rows.append(('burst',[a[(j+k//8)%5]if j!=k%8 else a[7+k//8]for j in range(8)]))
 for k in range(16):
  b=hashlib.sha256(('idle-window-evaluation-'+str(k)).encode()).digest();rows.append(('hashed',[a[z%11]for z in b[:8]]))
 return [{'family':f,'gaps_s':g,'id':i+1}for i,(f,g)in enumerate(rows)]

def check_case(c,h,t,es,ws,off,timeout,budget):
 P=list(map(R,h['idle_mw']));O=list(map(R,off));E=list(map(R,es));W=list(map(R,ws));mean=lambda v:(v[0]+v[1])/2;p,o,e,w=map(mean,[P,O,E,W]);corners=list(product(P,O,E,W));checks=bad=0
 assert c['trace_id']==t['id'] and c['family']==t['family'] and c['hardware']==h['id']
 assert c['assumptions']=={'idle_mw':list(map(str,P)),'off_mw':list(map(str,O)),'wake_mj':list(map(str,E)),'wake_s':list(map(str,W)),'extra_delay_budget_s':str(budget)}
 for name,m in c['methods'].items():
  assert name in ['resident','oracle','certified','timeout1','break_even'];assert len(m['intervals'])==8
  expected=[];ct=[R(0)for _ in corners];cd=[R(0)for _ in corners];cv=[True]*16;total=R(0);wakes=0
  for j,(gs,row)in enumerate(zip(t['gaps_s'],m['intervals']),1):
   g=R(gs);tau=R(0);mode='warm'
   if name=='certified':
    # Solve strict saving inequality and timing feasibility at the adverse box ends.
    if P[0]*g-E[1]-O[1]*g+O[1]*W[0]>0 and g-W[1]>=0:mode='cold'
   elif name=='oracle':
    opts=[(p*g,'warm')]
    if w<=g:opts.append((e+o*g-o*w,'cold'))
    mode=sorted(opts,key=lambda v:(v[0],v[1]!='warm'))[0][1]
   elif name in ['timeout1','break_even']:
    threshold=timeout if name=='timeout1'else e/(p-o)
    if max(W)<=budget and threshold<g:mode='timeout';tau=threshold
   assert row['action']==mode and R(row['timeout_s'])==tau
   vals=[]
   for k,(pp,oo,ee,ww)in enumerate(corners+[ (p,o,e,w) ]):
    if mode=='warm':energy=pp*g;delay=R(0);ok=True
    elif mode=='timeout':energy=ee+oo*g+(pp-oo)*tau;delay=ww;ok=True
    elif ww<=g:energy=ee+oo*g-oo*ww;delay=R(0);ok=True
    else:energy=None;delay=ww-g;ok=False
    if k==16:
     assert ok and R(row['nominal_mj'])==energy and R(row['nominal_delay_s'])==delay;total+=energy
    else:
     cv[k]=cv[k]and ok;cd[k]=max(cd[k],delay)
     if ok:ct[k]+=energy;vals.append(energy)
     if name=='certified' and mode=='cold':checks+=1;bad+=int(not ok or energy>pp*g)
   assert row['interval']==j and row['gap_s']==gs
   assert row['infeasible_corners']==16-len(vals)
   assert R(row['corner_min_mj'])==min(vals) and R(row['corner_max_mj'])==max(vals)
   if mode!='warm':wakes+=1
  assert total==R(m['nominal_mj']) and m['wake_count']==wakes
  assert m['corner_totals_mj']==[str(v)if ok else None for v,ok in zip(ct,cv)]
  assert list(map(R,m['corner_max_delays_s']))==cd
 assert len(c['methods'])==5 and c['certified_corner_checks']==checks and c['false_certificate_corner_checks']==bad
 return checks,bad

def main(root,out):
 x=json.loads((root/'inputs/cohort.json').read_text());assert x['traces']==reconstruct_traces()
 for f,sha in json.loads((root/'inputs/seal.json').read_text())['files'].items():assert hashlib.sha256((root/f).read_bytes()).hexdigest()==sha
 idx=json.loads((out/'index.json').read_text());assert len(idx)==48*4*3*2
 totals={'contexts':0,'intervals':0,'certified_off':0,'false_certificate_corner_checks':0,'certified_corner_checks':0,'hardware':{}};specs=list(product(x['hardware'],x['traces'],range(4),range(3)));loaded=[]
 for cid,(entry,spec)in enumerate(zip(idx,specs),1):
  h,t,ei,wi=spec;b=(out/entry['path']).read_bytes();assert hashlib.sha256(b).hexdigest()==entry['sha256'];c=json.loads(b)
  assert entry['id']==cid==c['id'] and c['wake_energy_profile']==ei and c['wake_time_profile']==wi
  check,bad=check_case(c,h,t,x['wake_mj'][ei],x['wake_s'][wi],x['off_mw'],R(x['timeout_s']),R(x['extra_delay_budget_s']))
  for k in ['trace_id','family','hardware','wake_energy_profile','wake_time_profile']:assert entry[k]==c[k]
  for key,method in [('resident_mj','resident'),('certified_mj','certified'),('oracle_mj','oracle')]:assert entry[key]==c['methods'][method]['nominal_mj']
  assert entry['certified_off']==c['methods']['certified']['wake_count']
  for d in [totals,totals['hardware'].setdefault(h['id'],{k:0 for k in ['contexts','intervals','certified_off','false_certificate_corner_checks','certified_corner_checks']})]:
   d['contexts']+=1;d['intervals']+=8;d['certified_off']+=entry['certified_off'];d['false_certificate_corner_checks']+=bad;d['certified_corner_checks']+=check
  loaded.append((c,spec))
 assert totals==json.loads((out/'summary.json').read_text())
 periodic=json.loads((out/'periodic.json').read_text());assert len(periodic)==40
 for y,(s,period)in zip(periodic,product(x['periodic_rows'],x['periods_s'])):
  assert y=={'label':s['label'],'period_s':period,'feasible':R(s['execution_s'])<=R(period),'resident_mj':str(R(s['dynamic_mj'])+R(s['idle_mw'])*R(period)),'execution_mj':str(R(s['dynamic_mj'])+R(s['idle_mw'])*R(s['execution_s']))}
 # Descriptive utility is reconstructed from records whose arithmetic was checked above.
 utility=json.loads((out/'utility.json').read_text())
 for hw in ['hyvox','bcres']:
  group=[c for c,_ in loaded if c['hardware']==hw];u=utility['groups'][hw]
  assert u['contexts']==len(group)
  triples=[tuple(R(c['methods'][key]['nominal_mj'])for key in ['resident','certified','oracle'])for c in group]
  expected={'certificate_better_than_resident':sum(b>a for b,a,o in triples),'certificate_ties_resident':sum(b==a for b,a,o in triples),'certificate_matches_oracle':sum(a==o for b,a,o in triples),'certificate_trails_oracle':sum(a>o for b,a,o in triples),'resident_sum_mj':str(sum(v[0]for v in triples)),'certificate_sum_mj':str(sum(v[1]for v in triples)),'oracle_sum_mj':str(sum(v[2]for v in triples)),'nominal_oracle_infeasible_corner_contexts':sum(any(v is None for v in c['methods']['oracle']['corner_totals_mj'])for c in group),'certified_off_intervals':sum(c['methods']['certified']['wake_count']for c in group),'nominal_oracle_off_intervals':sum(c['methods']['oracle']['wake_count']for c in group)}
  for key,value in expected.items():assert u[key]==value,(hw,key)
  for method in ['timeout1','break_even']:
   differences=[R(c['methods'][method]['nominal_mj'])-R(c['methods']['certified']['nominal_mj'])for c in group]
   assert u[method+'_vs_certificate']=={'lower':sum(v<0 for v in differences),'equal':sum(v==0 for v in differences),'higher':sum(v>0 for v in differences)}
 # Additional saved-case checks: positions chosen after scoring, without changing inputs or endpoints.
 exhaustive=[]
 for n in [0,1,11,23,287,575,863,1151]:
  c,(h,t,ei,wi)=loaded[n];p=sum(map(R,h['idle_mw']))/2;o=sum(map(R,x['off_mw']))/2;e=sum(map(R,x['wake_mj'][ei]))/2;w=sum(map(R,x['wake_s'][wi]))/2;energies=[]
  for bits in product([0,1],repeat=8):
   if any(bit and R(g)<w for bit,g in zip(bits,t['gaps_s'])):continue
   energies.append(sum((e+o*(R(g)-w))if bit else p*R(g)for bit,g in zip(bits,t['gaps_s'])))
  assert min(energies)==R(c['methods']['oracle']['nominal_mj']);exhaustive.append({'case':n+1,'schedules_examined':256,'feasible':len(energies)})
 # Eight independent output mutations must be rejected by semantic checks.
 base,spec=loaded[23];h,t,ei,wi=spec;mutants=[]
 for k in range(8):
  c=copy.deepcopy(base)
  if k==0:c['trace_id']+=1
  elif k==1:c['methods']['certified']['intervals'][0]['action']='nonsense'
  elif k==2:c['methods']['resident']['intervals'][0]['nominal_mj']='0'
  elif k==3:c['methods']['oracle']['corner_totals_mj'][0]='0'
  elif k==4:c['methods']['break_even']['corner_max_delays_s'][0]='999'
  elif k==5:c['methods']['certified']['wake_count']+=1
  elif k==6:c['methods']['timeout1']['intervals'][0]['timeout_s']='999'
  else:c['false_certificate_corner_checks']+=1
  try:check_case(c,h,t,x['wake_mj'][ei],x['wake_s'][wi],x['off_mw'],R(x['timeout_s']),R(x['extra_delay_budget_s']))
  except (AssertionError,ValueError):mutants.append(k)
  else:raise AssertionError('mutation survived')
 report={'passed':True,'contexts':len(idx),'method_interval_records':len(idx)*5*8,'corner_method_interval_checks':len(idx)*5*8*16,'totals':totals,'oracle_exhaustive':exhaustive,'mutants_rejected':mutants,'scope':'exact conditional energy accounting; no hardware, natural workload, recognition or physical uncertainty validation'}
 print(json.dumps(report,indent=2))
if __name__=='__main__':
 ap=argparse.ArgumentParser();ap.add_argument('--out',default='results');a=ap.parse_args();main(Path.cwd(),Path(a.out))
