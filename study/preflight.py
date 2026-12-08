"""Boundary and invalid-input checks, separate from the evaluation cohort."""
import copy,json
from fractions import Fraction as F
from itertools import product
from run import validate,decide,cost
x=json.load(open('inputs/cohort.json'));invalid=[]
for k in range(10):
 y=copy.deepcopy(x)
 if k==0:y['schema']=2
 elif k==1:y['wake_mj'][0]=['2','1']
 elif k==2:y['wake_s'][0]=['-1','1']
 elif k==3:y['off_mw']=['0']
 elif k==4:y['timeout_s']='0'
 elif k==5:y['extra_delay_budget_s']='-1'
 elif k==6:y['traces'][1]['id']=y['traces'][0]['id']
 elif k==7:y['traces'][0]['gaps_s'][0]='0'
 elif k==8:y['traces'][0]['gaps_s'].pop()
 else:y['hardware'][0]['idle_mw']=['0','0.001']
 try:validate(y)
 except (ValueError,KeyError):invalid.append(k)
 else:raise AssertionError('invalid fixture accepted')
# Degenerate intervals give analytically known decisions. Strict equality stays warm.
fixtures=[('saving','2','1','0','1','0','cold'),('equal','1','1','0','1','0','warm'),('loss','0.5','1','0','1','0','warm'),('wake too long','1','10','0','0.1','2','warm'),('wake exactly fits','1','10','0','0.1','1','cold'),('leak dominates','1','1','0.9','0.2','0','warm'),('zero wake cost','2','1','0','0','0','cold'),('zero sleep time','1','1','0.5','0.2','1','cold')]
analytic=[]
for label,g,p,o,e,w,expected in fixtures:
 vals=list(map(F,[g,p,o,e,w]));g,p,o,e,w=vals
 got,_=decide('certified',g,(p,p),(o,o),(e,e),(w,w),F(1),F('0.5'));assert got==expected
 # Exhaust the full eight-gap schedule space against hand-derived scalar warm/cold costs.
 costs=[]
 for bits in product([False,True],repeat=8):
  if any(bits)and w>g:continue
  costs.append(sum((e+o*(g-w))if b else p*g for b in bits))
 expectation=8*min(p*g,e+o*(g-w))if g>=w else 8*p*g
 assert min(costs)==expectation
 action,tau=decide('oracle',g,(p,p),(o,o),(e,e),(w,w),F(1),F('0.5'))
 actual,delay,ok=cost(action,tau,g,p,o,e,w);assert ok and actual*8==expectation and delay==0
 analytic.append({'label':label,'expected_certificate_action':expected,'oracle_energy_8_gaps_mj':str(expectation),'schedules_examined':256})
print(json.dumps({'passed':True,'invalid_rejected':invalid,'analytic':analytic,'scope':'development verification fixtures; not extra evaluation contexts'},indent=2))
