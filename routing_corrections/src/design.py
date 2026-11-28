from .common import *
import itertools,datetime
def build():
    p={'status':'reconstructed protocol v3 before new execution; previous unsaved batch unavailable',
       'created_utc':datetime.datetime.now(datetime.timezone.utc).isoformat(),
       'policies':POLICIES,'warmup_s':600,'request_end_s':2400,'ceiling_s':9000,
       'observer_window_s':60,'step_s':1,'restriction_start_s':600,'restriction_end_s':1200,
       'time_allowance':0.10,'emission_class':'HBEFA3/PC_G_EU4','route_assignment':'requested departure; pre-trip; no en-route rerouting',
       'tree':{'max_depth':3,'min_samples_leaf':8,'random_state':42,'criterion':'squared_error'},
       'profiles':{'Balanced':[1/3,1/3,1/3],'Time-heavy':[.6,.2,.2],'Environment-heavy':[.2,.6,.2],'Tail-heavy':[.2,.2,.6]},
       'p95_gate':{'drop_if_all':{'spearman_at_least':.95,'identical_rank_fraction_at_least':.95,'winner_change_fraction_below':.05}},
       'scales':'equal-weight mean of training context-policy criterion means',
       'bootstrap':'resample whole repetition-index blocks jointly across contexts and policies; 2000 draws; fixed model/scales; not population CI',
       'seed_families':{'train':[1,2,3,4,5],'validation':[101,102,103,104,105],'test':[1001,1002,1003,1004,1005]},
       'near_best_tolerance':.02,'engineering_gate':{'missing':0,'collision':0,'teleport':0,'emission_mass_relative_error_max':.01,'native_formula_relative_error_max':1e-4}}
    contexts=[];states=[('None',1.)]+list(itertools.product(['U','C','L'],[.35,.65]))
    for di,q in enumerate([720,960,1200,1440,1680]):
      for bi,b in enumerate([120,280]):
       for ri,(loc,ratio) in enumerate(states):
        for si,signal in enumerate(['Balanced','Arterial']):
         z=(di+bi+ri+2*si)%5;split='test' if z==4 else 'validation' if z==3 else 'train'
         contexts.append({'id':f'M{len(contexts)+1:03}','q':q,'bg':b,'location':loc,'ratio':ratio,'signal':signal,'split':split})
    eng=[]
    for q,loc,signal in itertools.product([720,1200,1680],['None','U','C','L'],['Balanced','Arterial']):
      eng.append({'id':f'E{len(eng)+1:03}','q':q,'bg':200,'location':loc,'ratio':1. if loc=='None' else .35,'signal':signal,'split':'engineering'})
    dump(ROOT/'config/protocol.json',p);dump(ROOT/'config/contexts.json',contexts);dump(ROOT/'config/engineering_contexts.json',eng)
    dump(ROOT/'config/recovery_provenance.json',{'status':'execution v3 independently reconstructed after transient runtime loss','preserved_pilot':'4092 files fingerprinted; originals read-only','prior_extension':'Prior extension source/raw files unavailable after restart. Historical engineering summaries in conversation are not final evidence. Entire new study will be rerun.','prior_unsaved_failure':'Native observer freshness assertions in reused workers; cause unestablished. Fresh process per run retained.','topology_and_design':'Reconstruct declared 3x4 mesh, four policies, 140 contexts and 5 repetitions; no prior held-out results available or used.'})
if __name__=='__main__':build()
