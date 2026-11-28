from .common import *
import xml.etree.ElementTree as E
class Observer:
    """Causal reader of completed native SUMO meandata intervals, never tripinfo."""
    def __init__(self,path):self.path=path;self.offset=0;self.buffer='';self.latest={};self.end=-1;self.audit=[]
    def update(self,t):
      with open(self.path) as f:f.seek(self.offset);self.buffer+=f.read();self.offset=f.tell()
      while '</interval>' in self.buffer:
       start=self.buffer.index('<interval ');stop=self.buffer.index('</interval>')+len('</interval>')
       n=E.fromstring(self.buffer[start:stop]);end=float(n.get('end'))
       assert end<=t,('future observer',t,end)
       self.latest={x.get('id'):{k:float(v) for k,v in x.attrib.items() if k!='id'} for x in n.findall('edge')};self.end=end;self.buffer=self.buffer[stop:]
      assert self.end==t,('observer freshness',t,self.end)
    def costs(self,routes,t):
      assert self.end==t
      out={}
      for r,meta in routes.items():
       if not meta['primary']:continue
       vals=[self.latest[e] for e in meta['cost_edges']]
       out[r]={'time_s':sum(x['traveltime'] for x in vals),'co2_g':sum(x['CO2_perVeh'] for x in vals)/1000,'length_m':meta['length_m'],'defaults':sum(x['sampledSeconds']==0 for x in vals),'links':len(vals)}
      return out
def choose(policy,costs,allowance=.1):
    ids=sorted(costs)
    if policy=='SP':return min(ids,key=lambda r:(costs[r]['length_m'],r))
    if policy=='DTT':return min(ids,key=lambda r:(costs[r]['time_s'],r))
    eligible=ids if policy=='ECO' else [r for r in ids if costs[r]['time_s']<=(1+allowance)*min(costs[x]['time_s'] for x in ids)+1e-9]
    return min(eligible,key=lambda r:(costs[r]['co2_g'],r))
