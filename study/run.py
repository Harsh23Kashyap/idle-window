"""Replay a finite conditional energy model using exact decimal rationals."""
from pathlib import Path
from fractions import Fraction as F
from itertools import product
import argparse, hashlib, json, time, platform, sys

METHODS=['resident','oracle','certified','timeout1','break_even']
def pair(x):
 if not isinstance(x,list) or len(x)!=2:raise ValueError('interval must have two endpoints')
 a,b=map(F,x)
 if a<0 or b<a:raise ValueError('invalid nonnegative interval')
 return a,b

def validate(x):
 if x.get('schema')!=1:raise ValueError('unknown schema')
 for key in ['wake_mj','wake_s']:
  if not x[key]:raise ValueError('empty profiles')
  for q in x[key]:pair(q)
 off=pair(x['off_mw'])
 if F(x['timeout_s'])<=0 or F(x['extra_delay_budget_s'])<0:raise ValueError('invalid timer or delay budget')
 seen=set()
 for h in x['hardware']:
  a,b=pair(h['idle_mw'])
  if a<=off[1]:raise ValueError('idle power must exceed off leakage')
 if not x['traces'] or not x['hardware']:raise ValueError('empty traces or hardware')
 for t in x['traces']:
  if t['id'] in seen:raise ValueError('duplicate trace id')
  seen.add(t['id'])
  if len(t['gaps_s'])!=8 or any(F(g)<=0 for g in t['gaps_s']):raise ValueError('eight positive gaps required')
 return x

def decide(method,g,p,o,e,w,timer,budget):
 pm,om,em,wm=[sum(q,F(0))/2 for q in [p,o,e,w]]
 if method=='resident':return 'warm',F(0)
 if method=='certified':return ('cold',F(0)) if g>=w[1] and e[1]+o[1]*(g-w[0])<p[0]*g else ('warm',F(0))
 if method=='oracle':return ('cold',F(0)) if g>=wm and em+om*(g-wm)<pm*g else ('warm',F(0))
 timeout=timer if method=='timeout1' else em/(pm-om)
 return ('timeout',timeout) if w[1]<=budget and g>timeout else ('warm',F(0))

def cost(action,timeout,g,p,o,e,w):
 if action=='warm':return p*g,F(0),True
 if action=='cold':return (e+o*(g-w),F(0),True) if g>=w else (None,w-g,False)
 return p*timeout+o*(g-timeout)+e,w,True

def qs(v):return str(v) if v is not None else None

def run(x,out):
 validate(x);out.mkdir(parents=True,exist_ok=False);(out/'cases').mkdir()
 index=[];aggregate={'contexts':0,'intervals':0,'certified_off':0,'false_certificate_corner_checks':0,'certified_corner_checks':0,'hardware':{}}
 for h,t,ei,wi in product(x['hardware'],x['traces'],range(len(x['wake_mj'])),range(len(x['wake_s']))):
  p=pair(h['idle_mw']);o=pair(x['off_mw']);e=pair(x['wake_mj'][ei]);w=pair(x['wake_s'][wi]);timer=F(x['timeout_s']);budget=F(x['extra_delay_budget_s']);corners=list(product(p,o,e,w));mid=tuple(sum(q,F(0))/2 for q in [p,o,e,w]);methods={};false=0;checks=0
  for method in METHODS:
   rows=[];sums=[F(0)]*16;valid=[True]*16;delays=[F(0)]*16;total=F(0)
   for j,gs in enumerate(t['gaps_s'],1):
    g=F(gs);action,timeout=decide(method,g,p,o,e,w,timer,budget);mc,md,mv=cost(action,timeout,g,*mid);assert mv
    values=[]
    for k,corner in enumerate(corners):
     c,d,ok=cost(action,timeout,g,*corner);valid[k]&=ok;delays[k]=max(delays[k],d)
     if c is not None:values.append(c);sums[k]+=c
     if method=='certified' and action=='cold':
      checks+=1;false+=int(not ok or c>corner[0]*g)
    total+=mc
    rows.append({'interval':j,'gap_s':gs,'action':action,'timeout_s':qs(timeout),'nominal_mj':qs(mc),'nominal_delay_s':qs(md),'corner_min_mj':qs(min(values)) if values else None,'corner_max_mj':qs(max(values)) if values else None,'infeasible_corners':16-len(values)})
   methods[method]={'intervals':rows,'nominal_mj':qs(total),'corner_totals_mj':[qs(s) if ok else None for s,ok in zip(sums,valid)],'corner_max_delays_s':list(map(qs,delays)),'wake_count':sum(r['action']!='warm'for r in rows)}
  assert F(methods['oracle']['nominal_mj'])<=F(methods['certified']['nominal_mj'])<=F(methods['resident']['nominal_mj'])
  cid=len(index)+1;item={'schema':1,'id':cid,'trace_id':t['id'],'family':t['family'],'hardware':h['id'],'wake_energy_profile':ei,'wake_time_profile':wi,'assumptions':{'idle_mw':list(map(qs,p)),'off_mw':list(map(qs,o)),'wake_mj':list(map(qs,e)),'wake_s':list(map(qs,w)),'extra_delay_budget_s':qs(budget)},'methods':methods,'certified_corner_checks':checks,'false_certificate_corner_checks':false}
  data=(json.dumps(item,indent=2)+'\n').encode();f=f'cases/{cid:04}.json';(out/f).write_bytes(data)
  idx={k:item[k]for k in ['id','trace_id','family','hardware','wake_energy_profile','wake_time_profile']};idx.update({'path':f,'sha256':hashlib.sha256(data).hexdigest(),'certified_off':methods['certified']['wake_count'],'resident_mj':methods['resident']['nominal_mj'],'certified_mj':methods['certified']['nominal_mj'],'oracle_mj':methods['oracle']['nominal_mj']});index.append(idx)
  for a in [aggregate,aggregate['hardware'].setdefault(h['id'],{'contexts':0,'intervals':0,'certified_off':0,'false_certificate_corner_checks':0,'certified_corner_checks':0})]:
   a['contexts']+=1;a['intervals']+=8;a['certified_off']+=methods['certified']['wake_count'];a['false_certificate_corner_checks']+=false;a['certified_corner_checks']+=checks
 periodic=[]
 for r,gs in product(x['periodic_rows'],x['periods_s']):
  g=F(gs);periodic.append({'label':r['label'],'period_s':gs,'feasible':F(r['execution_s'])<=g,'resident_mj':qs(F(r['dynamic_mj'])+F(r['idle_mw'])*g),'execution_mj':qs(F(r['dynamic_mj'])+F(r['idle_mw'])*F(r['execution_s']))})
 for name,v in [('index',index),('summary',aggregate),('periodic',periodic)]: (out/f'{name}.json').write_text(json.dumps(v,indent=2)+'\n')
 return aggregate

if __name__=='__main__':
 ap=argparse.ArgumentParser();ap.add_argument('--input',default='inputs/cohort.json');ap.add_argument('--out',default='results');a=ap.parse_args();start=time.perf_counter();x=json.loads(Path(a.input).read_text());s=run(x,Path(a.out));print(json.dumps({'summary':s,'elapsed_seconds':time.perf_counter()-start,'python':sys.version,'platform':platform.platform()},indent=2))
