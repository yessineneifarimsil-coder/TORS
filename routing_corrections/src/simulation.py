from .common import *
from .demand import generate
from .observer import Observer,choose
import csv,gzip,math,time,traceback,xml.etree.ElementTree as E,collections,resource,tempfile
import numpy as np
def execute(task):
    global WORKDIR
    c,seed,policy,batch,api=task;rid=f'{c["id"]}__s{seed}__{policy}';final=ROOT/'results'/batch/rid;final.mkdir(parents=True,exist_ok=True)
    if (final/'summary.json').exists():return read(final/'summary.json')
    out=Path(tempfile.mkdtemp(prefix='routing_'+rid+'_'));WORKDIR=out
    t0=time.perf_counter();p=read(ROOT/'config/protocol.json');routes=read(ROOT/'network/routes.json');net=read(ROOT/'network/metadata.json')
    manifest=generate(c,seed);requests=read(manifest);bytime=collections.defaultdict(list)
    for a in requests:bytime[a['request']].append(a)
    dump(out/'input.json',{'context':c,'seed':seed,'policy':policy,'demand_sha256':sha(manifest),'network_sha256':sha(ROOT/'network/network.net.xml'),'protocol_sha256':sha(ROOT/'config/protocol.json')})
    additional=E.Element('additional')
    E.SubElement(additional,'edgeData',id='eco',type='emissions',file=str(out/'edge_emissions.xml'),period='60',withInternal='true',excludeEmpty='defaults',maxTraveltime='100000')
    E.SubElement(additional,'edgeData',id='traffic',file=str(out/'edge_traffic.xml'),period='60',withInternal='true',excludeEmpty='defaults',maxTraveltime='100000')
    xml(additional,out/'additional.xml')
    args=[binary('sumo'),'-n',str(ROOT/'network/network.net.xml'),'-r',str(ROOT/'network/routes.rou.xml'),'-a',str(out/'additional.xml'),'--seed',str(seed),'--step-length','1','--no-step-log','true','--duration-log.disable','true','--time-to-teleport','-1','--tripinfo-output',str(out/'tripinfo.xml'),'--device.emissions.probability','1','--precision','8','--emission-output.precision','8','--log',str(out/'sumo.log'),'--error-log',str(out/'warnings.log')]
    if api=='libsumo':import libsumo as sim
    else:import traci as sim
    sim.start(args)
    if c['signal']=='Arterial':
      for tid in sim.trafficlight.getIDList():
       logic=sim.trafficlight.getAllProgramLogics(tid)[0];logic.phases[0].duration=36;logic.phases[3].duration=16
       sim.trafficlight.setProgramLogic(tid,logic);sim.trafficlight.setPhase(tid,0)
    observer=Observer(out/'edge_emissions.xml');costs={r:{'length_m':m['length_m'],'time_s':0,'co2_g':0} for r,m in routes.items() if m['primary']};short=choose('SP',costs)
    tele=collision=peak_pending=peak_active=0;assignments=[];costlog=[];routecounts=collections.Counter();decision_default=decision_links=0
    restricted=net['restriction_edges'].get(c['location']);originalspeed=sim.lane.getMaxSpeed(restricted+'_0') if restricted else None
    t=0
    while t<p['ceiling_s']:
      if t>0 and t%60==0:
       observer.update(t)
       if t<2400:
        costs=observer.costs(routes,t)
        for r,v in costs.items():costlog.append({'time':t,'route':r,**v,'observer_end':observer.end})
       peak_pending=max(peak_pending,len(sim.simulation.getPendingVehicles()));peak_active=max(peak_active,sim.vehicle.getIDCount())
      if restricted and t==600:sim.edge.setMaxSpeed(restricted,originalspeed*c['ratio'])
      if restricted and t==1200:sim.edge.setMaxSpeed(restricted,originalspeed)
      for req in bytime[t]:
       route=short if req['group']=='primary' and t<600 else choose(policy,costs,c.get('allowance',.1)) if req['group']=='primary' else req['stream']
       sim.vehicle.add(req['id'],route,typeID='DEFAULT_VEHTYPE',depart=str(t),departLane='best',departSpeed='max')
       assignments.append({**req,'route':route,'policy':policy,'observer_end':observer.end if t>=600 else -1})
       if req['group']=='primary' and t>=600:routecounts[route]+=1;decision_default+=costs[route]['defaults'];decision_links+=costs[route]['links']
      sim.simulationStep();t+=1
      tele+=sim.simulation.getStartingTeleportNumber();collision+=sim.simulation.getCollidingVehiclesNumber()
      if t>=2400 and sim.simulation.getMinExpectedNumber()==0:break
    sim.close()
    info={a['id']:a for a in assignments};trips=[]
    for x in E.parse(out/'tripinfo.xml').getroot().findall('tripinfo'):
      rec=info[x.get('id')];em=x.find('emissions')
      trips.append({**rec,'duration_s':float(x.get('duration')),'insertion_s':float(x.get('departDelay')),'journey_s':float(x.get('duration'))+float(x.get('departDelay')),'co2_g':float(em.get('CO2_abs'))/1000,'waiting_s':float(x.get('waitingTime')),'time_loss_s':float(x.get('timeLoss')),'route_length_m':float(x.get('routeLength')),'arrival_s':float(x.get('arrival'))})
    assert len({a['id'] for a in trips})==len(trips)
    missing=sorted(set(info)-{a['id'] for a in trips});formula_errors=[];edge_mass=0;default_count=capcount=0;obs_count=0
    for _,node in E.iterparse(out/'edge_emissions.xml',events=['end']):
      if node.tag=='edge':
       a=node.attrib;mass=float(a.get('CO2_abs',0));edge_mass+=mass;ss=float(a.get('sampledSeconds',0));tt=float(a.get('traveltime',0));val=float(a.get('CO2_perVeh',0));obs_count+=1
       if ss>1e-5:formula_errors.append(abs(mass/ss*tt-val)/max(val,1e-9))
       else:default_count+=1
       capcount+=tt>=99999.99;node.clear()
    tripmass=sum(a['co2_g'] for a in trips)*1000;masserror=abs(edge_mass-tripmass)/max(tripmass,1)
    queue=0.
    for _,node in E.iterparse(out/'edge_traffic.xml',events=['end']):
      if node.tag=='edge':queue+=float(node.get('waitingTime',0));node.clear()
    def metrics(items):
      assert items
      return {'n':len(items),'time_s':float(np.mean([x['journey_s'] for x in items])),'p95_s':float(np.quantile([x['journey_s'] for x in items],.95,method='linear')),'co2_g':float(np.mean([x['co2_g'] for x in items])),'co2_total_g':float(sum(x['co2_g'] for x in items)),'journey_total_s':float(sum(x['journey_s'] for x in items)),'insertion_mean_s':float(np.mean([x['insertion_s'] for x in items])),'insertion_max_s':float(max(x['insertion_s'] for x in items)),'waiting_mean_s':float(np.mean([x['waiting_s'] for x in items]))}
    primary=[x for x in trips if x['cohort'] and x['group']=='primary'];background=[x for x in trips if x['cohort'] and x['group']=='background']
    valid=not missing and tele==0 and collision==0 and masserror<.01 and max(formula_errors,default=0)<1e-4 and all(math.isfinite(a['co2_g']) and a['co2_g']>=0 for a in trips)
    result={'id':rid,'context':c,'seed':seed,'policy':policy,'batch':batch,'api':api,'valid':valid,'missing':missing,'teleports':tele,'collisions':collision,'all_requests':len(requests),'all_completed':len(trips),'primary':metrics(primary),'background':metrics(background),'network_cohort':metrics(primary+background),'all_vehicles':metrics(trips),'route_counts':dict(routecounts),'observer':{'max_formula_relative_error':max(formula_errors,default=0),'mass_relative_error':masserror,'empty_fraction_all_links':default_count/max(obs_count,1),'assignment_default_fraction':decision_default/max(decision_links,1),'caps':capcount},'peak_pending':peak_pending,'peak_active':peak_active,'queue_vehicle_seconds_all':queue,'end_time_s':t,'elapsed_s':time.perf_counter()-t0,'max_rss_kb':resource.getrusage(resource.RUSAGE_SELF).ru_maxrss,'demand_sha256':sha(manifest)}
    def csvfile(name,rows,gz=False):
      opener=gzip.open if gz else open
      with opener(out/name,'wt',newline='') as f:
       w=csv.DictWriter(f,fieldnames=list(rows[0]));w.writeheader();w.writerows(rows)
    csvfile('trips.csv.gz',trips,True);csvfile('assignments.csv',assignments);csvfile('route_costs.csv.gz',costlog,True)
    for name in ['tripinfo.xml','edge_emissions.xml','edge_traffic.xml']:
      with open(out/name,'rb') as a,gzip.open(out/(name+'.gz'),'wb') as b:shutil.copyfileobj(a,b)
      (out/name).unlink()
    dump(out/'summary.json',result)
    shutil.copytree(out,final,dirs_exist_ok=True)
    for src in out.iterdir():
      if src.is_file():assert sha(src)==sha(final/src.name),('archive copy mismatch',src.name)
    shutil.rmtree(out);WORKDIR=None
    return result
def safe_execute(task):
    try:return execute(task)
    except Exception:
      c,seed,policy,batch,api=task;out=ROOT/'results'/batch/f'{c["id"]}__s{seed}__{policy}';out.mkdir(parents=True,exist_ok=True)
      result={'context':c,'seed':seed,'policy':policy,'valid':False,'error':traceback.format_exc()}
      if globals().get('WORKDIR') and WORKDIR.exists():shutil.copytree(WORKDIR,out,dirs_exist_ok=True);shutil.rmtree(WORKDIR)
      dump(out/'failure.json',result);return result
