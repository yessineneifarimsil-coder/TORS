from .common import *
import numpy as np
def generate(c,seed):
    key=f'q{c["q"]}_b{c["bg"]}_s{seed}';dest=ROOT/'demand'/f'{key}.json'
    if dest.exists():return dest
    records=[]
    for i,(name,rate) in enumerate([('primary',c['q'])]+[(x,c['bg']) for x in ['NS1','SN1','NS2','SN2']]):
      rng=np.random.default_rng(np.random.SeedSequence([seed,i,2026]));t=0.;k=0
      while True:
       t+=rng.exponential(3600/rate)
       if t>=2400:break
       records.append({'id':f'{name}_{k:05}','request':int(t),'group':'primary' if name=='primary' else 'background','stream':name,'cohort':t>=600});k+=1
    records.sort(key=lambda x:(x['request'],x['id']));dump(dest,records);return dest
