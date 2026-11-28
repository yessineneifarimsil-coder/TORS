from .common import *
import xml.etree.ElementTree as E,subprocess,itertools
def build():
    import sumolib
    out=ROOT/'network';nodes=E.Element('nodes');edges=E.Element('edges')
    coords={f'{r}{i}':(400*i,y) for r,y in [('U',300),('C',0),('L',-300)] for i in range(4)}
    coords.update({'O':(-1500,0),'D':(1650,0)})
    for i in [1,2]:coords.update({f'N{i}':(400*i,900),f'S{i}':(400*i,-900)})
    for r,y in [('U',300),('C',0),('L',-300)]:coords[r+'R']=(550,y)
    for n,(x,y) in coords.items():E.SubElement(nodes,'node',id=n,x=str(x),y=str(y),type='traffic_light' if len(n)==2 and n[0] in 'UCL' and n[1].isdigit() else 'priority')
    metadata={};adj={f'{r}{i}':[] for r in 'UCL' for i in range(4)};macro={}
    def edge(a,b,length,lanes,speed,eid=None):
      eid=eid or a+'_'+b
      E.SubElement(edges,'edge',id=eid,**{'from':a,'to':b},length=str(length),numLanes=str(lanes),speed=str(speed/3.6),priority='3')
      metadata[eid]={'from':a,'to':b,'requested_length_m':length,'lanes':lanes,'speed_kmh':speed}
      return eid
    for r,lanes,speed in [('U',1,40),('C',1,50),('L',2,60)]:
     for i in range(3):
      a,b=f'{r}{i}',f'{r}{i+1}'
      macro[a,b]=[edge(a,r+'R',150,lanes,speed),edge(r+'R',b,250,lanes,speed)] if i==1 else [edge(a,b,400,lanes,speed)]
      macro[b,a]=[edge(b,a,400,lanes,speed)];adj[a].append(b);adj[b].append(a)
    for i in range(4):
     for r,s in [('U','C'),('C','L')]:
      a,b=f'{r}{i}',f'{s}{i}'
      macro[a,b]=[edge(a,b,300,1,40)];macro[b,a]=[edge(b,a,300,1,40)];adj[a].append(b);adj[b].append(a)
    edge('O','C0',1500,3,50,'source');edge('C3','D',450,3,50,'sink')
    bg={}
    for i in [1,2]:
      for a,b in [(f'N{i}',f'U{i}'),(f'U{i}',f'N{i}'),(f'S{i}',f'L{i}'),(f'L{i}',f'S{i}')]:edge(a,b,600,1,40)
      bg[f'NS{i}']=[f'N{i}_U{i}',f'U{i}_C{i}',f'C{i}_L{i}',f'L{i}_S{i}']
      bg[f'SN{i}']=[f'S{i}_L{i}',f'L{i}_C{i}',f'C{i}_U{i}',f'U{i}_N{i}']
    xml(nodes,out/'network.nod.xml');xml(edges,out/'network.edg.xml')
    cmd=[binary('netconvert'),'--node-files',str(out/'network.nod.xml'),'--edge-files',str(out/'network.edg.xml'),'--output-file',str(out/'network.net.xml'),'--no-turnarounds','true']
    z=subprocess.run(cmd,capture_output=True,text=True,check=True);(out/'build.log').write_text(z.stdout+z.stderr)
    root=E.parse(out/'network.net.xml').getroot();signals={}
    for tl in root.findall('tlLogic'):
      tid=tl.get('id');cs=[c for c in root.findall('connection') if c.get('tl')==tid];n=max(int(c.get('linkIndex')) for c in cs)+1
      def state(axis):
       st=['r']*n
       for c in cs:
        m=metadata[c.get('from')];a,b=coords[m['from']],coords[m['to']];ax='EW' if abs(a[0]-b[0])>abs(a[1]-b[1]) else 'NS'
        if ax==axis:st[int(c.get('linkIndex'))]='g' if c.get('dir')=='l' else 'G'
       return ''.join(st)
      ew,ns=state('EW'),state('NS');red='r'*n
      phases=[(26,ew),(3,''.join('y' if a in 'gG' else 'r' for a in ew)),(1,red),(26,ns),(3,''.join('y' if a in 'gG' else 'r' for a in ns)),(1,red)]
      for a in list(tl):tl.remove(a)
      tl.set('programID','fixed');tl.set('offset','0')
      for t,s in phases:E.SubElement(tl,'phase',duration=str(t),state=s)
      signals[tid]={'phases':phases,'connections':[c.attrib for c in cs]}
    xml(root,out/'network.net.xml');net=sumolib.net.readNet(str(out/'network.net.xml'),withInternal=True)
    paths=[]
    def dfs(a,seq):
      if a=='C3':paths.append(seq);return
      for b in sorted(adj[a]):
       if b not in seq:dfs(b,seq+[b])
    dfs('C0',['C0']);routes={f'P{i+1:02}':['source']+sum([macro[a,b] for a,b in zip(seq,seq[1:])],[])+['sink'] for i,seq in enumerate(paths)}
    routes.update(bg);details={}
    for rid,seq in routes.items():
      costedges=[]
      for a,b in zip(seq,seq[1:]):
       assert net.getEdge(b) in net.getEdge(a).getOutgoing(),(rid,a,b)
       choices=[]
       for c in net.getEdge(a).getConnections(net.getEdge(b)):
        chain=[];via=c.getViaLaneID()
        while via:
         lane=net.getLane(via);chain.append(lane.getEdge().getID());outs=lane.getOutgoing();via=outs[0].getViaLaneID() if outs else ''
        choices.append(chain)
       chain=min(choices,key=lambda x:(sum(net.getEdge(e).getLength() for e in x),x))
       costedges.extend([a]+chain)
      costedges.append(seq[-1]);details[rid]={'edges':seq,'cost_edges':costedges,'length_m':sum(net.getEdge(e).getLength() for e in costedges),'primary':rid.startswith('P')}
    types=E.Element('routes');E.SubElement(types,'vType',id='DEFAULT_VEHTYPE',accel='2.6',decel='4.5',emergencyDecel='9',sigma='0',tau='1',length='5',minGap='2.5',maxSpeed='30',speedFactor='1',speedDev='0',emissionClass='HBEFA3/PC_G_EU4',carFollowModel='Krauss')
    for rid,seq in routes.items():E.SubElement(types,'route',id=rid,edges=' '.join(seq))
    xml(types,out/'routes.rou.xml')
    # Protected greens may not conflict; permissive left turns yield to foes.
    conflict=[]
    for tid,si in signals.items():
      j=root.find(f"junction[@id='{tid}']");req={int(x.get('index')):x.get('foes')[::-1] for x in j.findall('request')}
      for _,st in si['phases']:
       for a,b in itertools.combinations([i for i,c in enumerate(st) if c=='G'],2):
        if req.get(a,'')[b:b+1]=='1':conflict.append([tid,a,b])
    assert not conflict,conflict
    dump(out/'routes.json',details);dump(out/'metadata.json',{'nodes':coords,'edges':metadata,'signals':signals,'restriction_edges':{r:r+'1_'+r+'R' for r in 'UCL'},'routes':len(paths),'primary_od':['C0','C3'],'internal_edge_count':sum(e.getFunction()=='internal' for e in net.getEdges(withInternal=True))})
    dump(out/'validation.json',{'legal_paths':True,'primary_paths':len(paths),'signalized_junctions':len(signals),'protected_conflicts':conflict,'cycle_s':60,'signal_offsets_s':0,'connector_assumption':'shortest legal internal connector where lane-level alternatives exist'})
    print('Network:',len(paths),'primary paths;',len(signals),'signals')
if __name__=='__main__':build()
