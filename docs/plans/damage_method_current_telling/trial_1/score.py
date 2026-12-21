"""Score a flood curve for the test house against recorded coastal damage. Fixed before any build.
usage: score.py NAME=points.csv ...   (csv: depth_ft_above_ground,damage_ratio ; blank = withheld)"""
import json,sys,csv
import numpy as np
BINS=[0,.5,1,2,3,4,5,6,8,10]; FFH=.75
OCT={"0-0.5":(3871,.276),"0.5-1":(3732,.312),"1-2":(4937,.346),"2-3":(2713,.377),"3-4":(1534,.407),"4-5":(345,.44),"5-6":(124,.491),"6-8":(175,.517),"8-10":(31,.446)}
def load():
    R=json.load(open("cache/house.json"))
    R=[r for r in R if r.get("buildingDescriptionCode") in (1,None) and (r.get("buildingReplacementCost") or 0)>0 and str(r.get("causeOfDamage"))=="1" and not (r.get("ratedFloodZone") or "").startswith("V")]
    d=np.array([r["exteriorWaterDepth"]/12 for r in R]); y=np.clip([r["buildingDamageAmount"]/r["buildingReplacementCost"] for r in R],0,1)
    return R,d,np.array(y)
R,D,Y=load()
def bands(f):
    out=[]
    for a,b in zip(BINS,BINS[1:]):
        x=D-FFH; m=(x>=a)&(x<b); k=f"{a:g}-{b:g}"
        if m.sum()<20: continue
        c=f(D[m]); out.append((k,int(m.sum()),float(Y[m].mean()),float(np.nanmean(c)) if np.isfinite(c).any() else np.nan,float(np.isfinite(c).mean())))
    return out
def curve(px,py):
    px,py=np.array(px,float),np.array(py,float); ok=np.isfinite(py); px,py=px[ok],py[ok]
    return lambda d: np.where((d<px[0])|(d>px[-1]),np.nan,np.interp(d,px,py))
def score(f):
    """S = claims-weighted mean absolute gap by band, in points of damage ratio. Primary: October means and counts."""
    B=[b for b in bands(f) if np.isfinite(b[3])]
    s_oct=sum(OCT[k][0]*abs(c-OCT[k][1]) for k,_,_,c,_ in B)/sum(OCT[k][0] for k,*_ in B)*100
    s_now=sum(n*abs(c-m) for _,n,m,c,_ in B)/sum(n for _,n,*_ in B)*100
    bias=sum(OCT[k][0]*(c-OCT[k][1]) for k,_,_,c,_ in B)/sum(OCT[k][0] for k,*_ in B)*100
    return s_oct,s_now,bias
REF={"NACCS 5A":([-1,-.5,0,.5,1,2,3,5,7,10],[0,0,.01,.1,.18,.28,.33,.42,.55,.65]),
     "FEMA DF129":(list(range(-4,13)),[0,0,0,.03,.13,.23,.32,.4,.47,.53,.59,.63,.67,.71,.73,.75,.77])}
if __name__=="__main__":
    if len(sys.argv)==1:
        print(len(R),"coastal claims now; Gulf+FL share",round(np.mean([r["state"] in("TX","LA","MS","AL","FL") for r in R]),3))
        P={k:curve([x+FFH for x in a],b) for k,(a,b) in REF.items()}
        bs={k:bands(f) for k,f in P.items()}
        print("band   n_oct  n_now  mean_oct mean_now  NACCS  DF129")
        for i,(k,n,m,c,_) in enumerate(bs["NACCS 5A"]): print(f"{k:6}{OCT[k][0]:7}{n:7}{OCT[k][1]:9.3f}{m:9.3f}{c:8.3f}{bs['FEMA DF129'][i][3]:7.3f}")
        for k,f in P.items(): print(k,"S_oct %.1f  S_now %.1f  bias %.1f"%score(f))
    for a in sys.argv[1:]:
        n,p=a.split("=",1); q=[(float(r[0]),float(r[1]) if r[1].strip() else np.nan) for r in list(csv.reader(open(p)))[1:] if r]
        print(n,"S_oct %.1f  S_now %.1f  bias %.1f"%score(curve(*zip(*q))))
