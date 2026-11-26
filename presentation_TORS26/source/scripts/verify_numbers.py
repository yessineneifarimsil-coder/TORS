"""Recompute every number shown in the TORS'26 deck from the archived run table.
Input: data/runs.csv (copy of routing_regime_study/analysis/runs.csv, 432 runs).
Selector logic follows routing_regime_study/analysis/results.py exactly
(demand/1000 feature, DecisionTreeRegressor(max_depth=3, min_samples_leaf=2, random_state=0),
6 targets scaled by training-fold grand means, 0.5/0.5 cost, argmin tie order SP,DTT,TECO10).
Writes data/numbers.json."""
import csv, json, math, statistics as st, sys
from collections import defaultdict
import numpy as np
from sklearn.tree import DecisionTreeRegressor
HERE = sys.argv[1] if len(sys.argv) > 1 else "."
R = list(csv.DictReader(open(f"{HERE}/data/runs.csv")))
for r in R:
    for k in ("time","co2","dist","ins","n","stopped"): r[k] = float(r[k])
    r["demand"] = int(r["demand"])
POL = ["SP","DTT","TECO10"]; ALLP = ["SP","DTT","ECO","TECO05","TECO10","TECO15"]
RES = ["None","U","C","L"]; SEEDS = ["8101","8102","8103"]
META = {r["ctx"]:(r["demand"],r["restr"],r["signal"]) for r in R}
CT = sorted(META)
def cm(key,pols,seeds=SEEDS):
    g=defaultdict(list)
    for r in R:
        if r["policy"] in pols and r["seed"] in seeds: g[(r["ctx"],r["policy"])].append(r[key])
    return {k:st.mean(v) for k,v in g.items()}
T=cm("time",POL); C=cm("co2",POL)
aT=st.mean(T[(c,p)] for c in CT for p in POL); aC=st.mean(C[(c,p)] for c in CT for p in POL)
COST={c:{p:0.5*T[(c,p)]/aT+0.5*C[(c,p)]/aC for p in POL} for c in CT}
HB={c:min(COST[c].values()) for c in CT}
O={"n_runs":len(R),"n_contexts":len(CT),"settings":sorted({r["policy"] for r in R}),
   "seeds":sorted({r["seed"] for r in R}),"ref_time":aT,"ref_co2":aC}
O["context_table"]={c:dict(demand=META[c][0],restr=META[c][1],signal=META[c][2],
    time={p:T[(c,p)] for p in POL},co2={p:C[(c,p)] for p in POL},cost=COST[c]) for c in CT}
# winners with ties (exact equality to 1e-12)
win={}; ties={}
for c in CT:
    m=HB[c]; w=[p for p in POL if abs(COST[c][p]-m)<1e-12]; win[c]=w
    if len(w)>1: ties[c]=w
O["winners"]=win; O["ties"]=ties
by={q:defaultdict(int) for q in (720,1200,1680)}
for c in CT:
    q=META[c][0]; key="+".join(win[c]); by[q][key]+=1
O["winners_by_demand"]={str(q):dict(v) for q,v in by.items()}
# insertion delay at 1680 by policy (mean over all runs at that level) and SP-DTT journey diff at 720
O["insertion_mean_by_demand_policy"]={f"{q}|{p}":st.mean(r["ins"] for r in R if r["demand"]==q and r["policy"]==p) for q in (720,1200,1680) for p in POL}
O["journey_SP_minus_DTT_720"]=st.mean(T[(c,"SP")]-T[(c,"DTT")] for c in CT if META[c][0]==720)
# seed-level paired margins SP-DTT
SM={}
for r in R:
    if r["policy"] in POL: SM[(r["ctx"],r["policy"],r["seed"])]=0.5*r["time"]/aT+0.5*r["co2"]/aC
marg={}
for c in CT:
    d=[SM[(c,"SP",s)]-SM[(c,"DTT",s)] for s in SEEDS]; m=st.mean(d); se=st.stdev(d)/math.sqrt(3)
    marg[c]=dict(margin=m,se=se,resolved=abs(m)>2*se)
O["margins"]=marg
br={}
for sig in ("Balanced","Arterial"):
    for rs in RES:
        cs=[[c for c in CT if META[c]==(q,rs,sig)][0] for q in (720,1200,1680)]
        ms=[marg[c]["margin"] for c in cs]; b=None
        for i in range(2):
            if ms[i]<0<=ms[i+1]: b=[(720,1200,1680)[i],(720,1200,1680)[i+1]]; ends=(cs[i],cs[i+1])
        br[f"{sig}|{rs}"]=dict(bracket=b,endpoints_resolved=all(marg[e]["resolved"] for e in ends),contexts=cs)
O["brackets"]=br; O["n_brackets_fully_resolved"]=sum(v["endpoints_resolved"] for v in br.values())
# selectors
def feats(c): d,r,s=META[c]; return [d/1000.0]+[1.0 if r==k else 0.0 for k in RES]+[1.0 if s=="Balanced" else 0.0]
def tree(tr,te,depth):
    a1=st.mean(T[(c,p)] for c in tr for p in POL); a2=st.mean(C[(c,p)] for c in tr for p in POL)
    m=DecisionTreeRegressor(max_depth=depth,min_samples_leaf=2,random_state=0).fit(
        np.array([feats(c) for c in tr]),np.array([[T[(c,p)]/a1 for p in POL]+[C[(c,p)]/a2 for p in POL] for c in tr]))
    out={}
    for c in te:
        y=m.predict(np.array([feats(c)]))[0]; out[c]=POL[int(np.argmin([0.5*y[i]+0.5*y[i+3] for i in range(3)]))]
    return out
def trcost(tr):
    a1=st.mean(T[(c,p)] for c in tr for p in POL); a2=st.mean(C[(c,p)] for c in tr for p in POL)
    return {c:{p:0.5*T[(c,p)]/a1+0.5*C[(c,p)]/a2 for p in POL} for c in tr}
def sbs(tr):
    cc=trcost(tr); return min(POL,key=lambda p:st.mean(cc[c][p]-min(cc[c].values()) for c in tr))
def thr(tr,by_signal):
    cc=trcost(tr); out={}
    groups={"all":tr} if not by_signal else {s:[c for c in tr if META[c][2]==s] for s in ("Balanced","Arterial")}
    for g,sub in groups.items():
        lv=sorted({META[c][0] for c in sub})+[10**9]; grid=[0]+[(a+b)/2 for a,b in zip(lv,lv[1:])]
        out[g]=min(grid,key=lambda t:st.mean(cc[c]["SP" if META[c][0]<=t else "DTT"]-min(cc[c].values()) for c in sub))
    return out
def rule(tr,te,by_signal):
    t=thr(tr,by_signal); return {c:("SP" if META[c][0]<=t["all" if not by_signal else META[c][2]] else "DTT") for c in te}, t
lad={k:{} for k in ("R0","R1","R2","R3","R4","R5")}; thr_seen={"R1":set(),"R2":set()}
for t in CT:
    tr=[c for c in CT if c!=t]
    lad["R0"][t]=sbs(tr)
    ch,th=rule(tr,[t],False); lad["R1"].update(ch); thr_seen["R1"].add(json.dumps(th))
    ch,th=rule(tr,[t],True); lad["R2"].update(ch); thr_seen["R2"].add(json.dumps(th,sort_keys=True))
    lad["R3"].update(tree(tr,[t],1)); lad["R4"].update(tree(tr,[t],3))
    lad["R5"][t]=min(COST[t],key=lambda p:COST[t][p])
base=st.mean(COST[c]["DTT"]-HB[c] for c in CT)
L={}
for k,ch in lad.items():
    reg=[COST[c][ch[c]]-HB[c] for c in CT]
    L[k]=dict(mean=st.mean(reg),max=max(reg),lowest=sum(1 for x in reg if x<1e-12),
              captured=(base-st.mean(reg))/base*100,choices=ch,set_of_choices=sorted(set(ch.values())))
O["ladder"]=L; O["thresholds_seen"]={k:sorted(v) for k,v in thr_seen.items()}
O["R2_R4_equal_cost_contexts"]=sum(1 for c in CT if abs(COST[c][lad["R2"][c]]-COST[c][lad["R4"][c]])<1e-12)
O["R2_R4_name_differences"]={c:(lad["R2"][c],lad["R4"][c]) for c in CT if lad["R2"][c]!=lad["R4"][c]}
O["R4_misses"]={c:dict(chosen=lad["R4"][c],best=win[c],regret=COST[c][lad["R4"][c]]-HB[c]) for c in CT if COST[c][lad["R4"][c]]-HB[c]>1e-12}
# physical
s=lad["R4"]
O["physical"]=dict(sel_time=st.mean(T[(c,s[c])] for c in CT),dtt_time=st.mean(T[(c,"DTT")] for c in CT),
    sel_co2=st.mean(C[(c,s[c])] for c in CT),dtt_co2=st.mean(C[(c,"DTT")] for c in CT),
    hb_time=st.mean(T[(c,lad["R5"][c])] for c in CT),hb_co2=st.mean(C[(c,lad["R5"][c])] for c in CT))
P=O["physical"]; P["d_time"]=P["dtt_time"]-P["sel_time"]; P["d_co2"]=P["dtt_co2"]-P["sel_co2"]
P["d_time_pct"]=P["d_time"]/P["dtt_time"]*100; P["d_co2_pct"]=P["d_co2"]/P["dtt_co2"]*100
# LODO
lodo={}; pr=[];pd_=[];ps=[]
for q in (720,1200,1680):
    tr=[c for c in CT if META[c][0]!=q]; te=[c for c in CT if META[c][0]==q]
    ch=tree(tr,te,3); f=sbs(tr)
    r=[COST[c][ch[c]]-HB[c] for c in te]; d=[COST[c]["DTT"]-HB[c] for c in te]; sb=[COST[c][f]-HB[c] for c in te]
    lodo[str(q)]=dict(tree=st.mean(r),dtt=st.mean(d),fold_sbs=f,fold_sbs_regret=st.mean(sb),
                      tree_choices={c:ch[c] for c in te},n_teco10=sum(1 for c in te if ch[c]=="TECO10"))
    pr+=r; pd_+=d; ps+=sb
O["lodo"]=lodo; O["lodo_pooled"]=dict(tree=st.mean(pr),dtt=st.mean(pd_),fold_sbs=st.mean(ps))
# held-out prediction MAE (LOCO, depth 3)
aet=[];aec=[]
for t in CT:
    tr=[c for c in CT if c!=t]; a1=st.mean(T[(c,p)] for c in tr for p in POL); a2=st.mean(C[(c,p)] for c in tr for p in POL)
    m=DecisionTreeRegressor(max_depth=3,min_samples_leaf=2,random_state=0).fit(np.array([feats(c) for c in tr]),
        np.array([[T[(c,p)]/a1 for p in POL]+[C[(c,p)]/a2 for p in POL] for c in tr]))
    y=m.predict(np.array([feats(t)]))[0]
    for i,p in enumerate(POL): aet.append(abs(y[i]*a1-T[(t,p)])); aec.append(abs(y[i+3]*a2-C[(t,p)]))
O["mae_time"]=st.mean(aet); O["mae_co2"]=st.mean(aec)
# ECO identical to SP
T6=cm("time",ALLP); C6=cm("co2",ALLP)
O["eco_identical_sp"]=sum(1 for c in CT if abs(T6[(c,"SP")]-T6[(c,"ECO")])<1e-9 and abs(C6[(c,"SP")]-C6[(c,"ECO")])<1e-9)
O["cohort_n_identical_across_settings"]=sum(1 for c in CT for s in SEEDS if len({r["n"] for r in R if r["ctx"]==c and r["seed"]==s})==1)
json.dump(O,open(f"{HERE}/data/numbers.json","w"),indent=1,default=str)
# ---- print summary
print("runs",O["n_runs"],"ctx",O["n_contexts"],"refs %.3f %.3f"%(aT,aC))
print("winners by demand",O["winners_by_demand"]); print("ties",ties)
print("ins 1680 SP %.1f DTT %.1f ; SP-DTT journey at 720 %.1f"%(O["insertion_mean_by_demand_policy"]["1680|SP"],O["insertion_mean_by_demand_policy"]["1680|DTT"],O["journey_SP_minus_DTT_720"]))
print("unresolved",[c for c in CT if not marg[c]["resolved"]],"brackets fully resolved",O["n_brackets_fully_resolved"])
for k,v in br.items(): print("  ",k,v["bracket"],v["endpoints_resolved"])
for k,v in L.items(): print(k,"%.5f"%v["mean"],"%d/24"%v["lowest"],"%.1f%%"%v["captured"],v["set_of_choices"])
print("thresholds",O["thresholds_seen"]); print("R2=R4 cost",O["R2_R4_equal_cost_contexts"],"names differ",O["R2_R4_name_differences"]); print("R4 misses",O["R4_misses"])
print("physical",{k:round(v,3) for k,v in P.items()})
print("lodo",{q:(round(v["tree"],5),round(v["dtt"],5),v["fold_sbs"],round(v["fold_sbs_regret"],5),v["n_teco10"]) for q,v in lodo.items()},{k:round(v,5) for k,v in O["lodo_pooled"].items()})
print("MAE %.1f %.1f ECO=SP %d cohort-identical %d/72"%(O["mae_time"],O["mae_co2"],O["eco_identical_sp"],O["cohort_n_identical_across_settings"]))
d="D009"; print(d,{p:(round(T[(d,p)],3),round(C[(d,p)],3),round(COST[d][p],5)) for p in POL},"R2",lad["R2"][d],"R4",lad["R4"][d],"gap %.5f"%(COST[d]["DTT"]-COST[d]["TECO10"]))
