"""Recompute every figure in trial_coastal_house.md from the saved runs. Run fetch.py first, then this, from this folder.
Marked + : worked out after the runs, not one of the fixed marks."""
import csv,json
import numpy as np
from score import OCT,REF,FFH,bands,curve,score
from decision import record,worth,yearly,YEARS,RATE
RUNS=["with_1","with_2","without_1","without_2","before_1","before_2"]
def line(run,col):
    R=list(csv.DictReader(open(f"runs/{run}/curve.csv"))); return [(float(r["depth_ft_above_ground"]),float(r[col])) for r in R]
price=lambda q: worth(curve(*zip(*([(0.,0.)]+q))))[0]
rec=worth(record())[0]; N=sum(v[0] for v in OCT.values())
print(f"record: raising is worth ${rec:,.0f}; a decision survives above ${.75*rec:,.0f}")
for k,(a,b) in REF.items():
    f=curve([x+FFH for x in a],b); print(f"{k:11} gap {score(f)[0]:.1f}  worth ${worth(f)[0]:,.0f}")
S={}
for r in RUNS:
    q=line(r,"best"); s,now,_=score(curve(*zip(*q))); S[r]=s
    B={c:{b[0]:b[3] for b in bands(curve(*zip(*line(r,c))))} for c in("low","high")}
    inside=[k for k in OCT if B["low"][k]<=OCT[k][1]<=B["high"][k]]; width=np.mean([B["high"][k]-B["low"][k] for k in OCT])*100
    print(f"{r:11} gap {s:.1f} (fresh pull {now:.1f})  worth ${price(q):,.0f}  + record inside {len(inside)}/9 bands, mean width {width:.0f} points")
avg={a:np.mean([S[a+"_1"],S[a+"_2"]]) for a in("with","without","before")}; apart={a:abs(S[a+"_1"]-S[a+"_2"]) for a in avg}
noise=max(3,*apart.values()); print("averages",{a:round(v,1) for a,v in avg.items()},f"noise {noise:.1f}  widest difference {max(avg.values())-min(avg.values()):.1f}")
for a in avg: print(f"{a}: largest gap between its two runs",round(max(abs(x[1]-y[1]) for x,y in zip(line(a+"_1","best"),line(a+"_2","best")))*100),"points")
apt=([-1,-.5,0,.5,1,2,3,5,7],[0,0,10,16,25,35,43,60,68]); house=([-1,-.5,0,.5,1,2,3,5,7,10],[0,0,1,10,18,28,33,42,55,65])   # North Atlantic study, Tables 12 and 56
q=[(d,v if d<1 or d>8 else v-(np.interp(d-FFH,*apt)-np.interp(d-FFH,*house))/300) for d,v in line("before_2","best")]
print(f"+ before_2 with the house rows: gap {score(curve(*zip(*q)))[0]:.1f}  worth ${price(q):,.0f}")
X=[-1,-.5,0,.5,1,1.5,2,3,4,5,6,7,8,9,10]
slab,pier=(curve([x+FFH for x in X],[v/100 for v in t]) for t in((0,1,9.9,27.1,32.4,34,37.4,42,53.9,58.5,60.9,61.3,65.9,71.3,72.1),(1.6,2.6,17.5,41,47.3,49.8,51.9,57.3,65,67.4,70.4,70.8,75.1,78.5,78.9)))   # Louisiana panel, Tables 11 and 8
full=lambda f:(lambda d:np.where(d<FFH-1,0,np.nan_to_num(f(d),nan=0))); years=(1-(1+RATE)**-YEARS)/RATE; now=yearly(full(slab))[0]
print(f"+ the panel's slab house: lifted with its slab ${(now-yearly(full(slab),3)[0])*years:,.0f}, put up on piers ${(now-yearly(full(pier),3)[0])*years:,.0f}")
M=json.load(open("marks.json")); Q=[k for k in M["with_1"]["markers"][0] if k.startswith("q")]
print("markers agree on",sum(len({m[q]["answer"] for m in M[r]["markers"]})==1 for r in RUNS for q in Q),"of",len(RUNS)*len(Q))
for q in Q: print(f"  {q:32}",*[max({m[q]["answer"] for m in M[r]["markers"]},key=lambda a:sum(m[q]["answer"]==a for m in M[r]["markers"])).ljust(23) for r in RUNS])
