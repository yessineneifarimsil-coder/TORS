"""Development only. No main scenarios or ML fitting are invoked."""
from src.common import *
from src.demand import generate
from src.simulation import safe_execute
import argparse,concurrent.futures,multiprocessing,datetime,time
def prepare():
    contexts=read(ROOT/'config/engineering_contexts.json');tasks=[]
    for src in contexts:
      base={**src,'id':src['id'].replace('E','D'),'base_context':src['id'].replace('E','D'),'split':'development'}
      for seed in [8101,8102,8103]:
       for policy in ['SP','DTT','ECO']:
        c={**base,'allowance':.1};generate(c,seed);tasks.append((c,seed,policy,'development','libsumo'))
       for allowance in [.05,.10,.15]:
        c={**base,'id':base['id']+f'_a{int(allowance*100):02}','allowance':allowance};generate(c,seed);tasks.append((c,seed,'TECO','development','libsumo'))
    registration={'utc':datetime.datetime.now(datetime.timezone.utc).isoformat(),'status':'DEVELOPMENT ONLY; main run and ML fitting blocked pending scientific gates','contexts':24,'seeds':[8101,8102,8103],'routing_settings':6,'runs':len(tasks),'topology':'existing 3x4 engineering candidate, unchanged; not winner-selected','allowances':[.05,.10,.15],'comparison':'same causal observer and paired manifest; TECO allowances are sensitivity settings, not six proposed final policies','validation_targets':['assigned route predicted CO2 versus realized in-network trip CO2','assigned route predicted in-network time versus actual duration','TECO predicted constraint feasibility; realized duration relative to predicted bound, not an unobserved realized-fastest counterfactual'],'gates':{'accounting':'complete cohorts; no collision/teleport; native mass discrepancy <=1%; native estimator algebra error <=1e-4','predictive_screen':'Research tolerance, not a literature standard: CO2 WAPE <=25%, absolute signed aggregate bias <=10%, each demand stratum WAPE <=35%. Also compare to causal free-flow default forecast. Passing is necessary, not sufficient; counterfactual route-order validation still needed.','headroom':'Development only: report mean/max oracle gap and near-best sweeps 0.01/0.02/0.05 fixed-reference cost units. No economically meaningful threshold is claimed without preferences. No model fitted unless observer gate passes and reproducible non-negligible gaps exist.','next_stage':'A failed predictive screen triggers MODIFY; do not launch the main matrix or train ML.'},'code_hashes':{str(f.relative_to(ROOT)):sha(f) for f in (ROOT/'src').glob('*.py')},'network_sha256':sha(ROOT/'network/network.net.xml'),'tasks_sha256':objsha(tasks)}
    dump(ROOT/'config/development_registration.json',registration);dump(ROOT/'config/development_tasks.json',tasks);return tasks
def main():
    ap=argparse.ArgumentParser();ap.add_argument('--workers',type=int,default=6);a=ap.parse_args()
    tasks=prepare();start=time.perf_counter();done=[]
    with concurrent.futures.ProcessPoolExecutor(max_workers=a.workers,mp_context=multiprocessing.get_context('spawn'),max_tasks_per_child=1) as pool:
      for i,r in enumerate(pool.map(safe_execute,tasks),1):
       done.append({'context':r['context']['id'],'seed':r['seed'],'policy':r['policy'],'valid':r['valid'],'error':r.get('error')})
       if i%24==0:print(i,len(tasks),'valid',sum(x['valid'] for x in done),flush=True)
    dump(ROOT/'analysis/development_execution.json',{'utc':datetime.datetime.now(datetime.timezone.utc).isoformat(),'wall_s':time.perf_counter()-start,'runs':len(done),'valid':sum(x['valid'] for x in done),'run_manifest':done})
    assert all(x['valid'] for x in done),'Preserved failed cases; no automatic reuse as evidence'
if __name__=='__main__':main()
