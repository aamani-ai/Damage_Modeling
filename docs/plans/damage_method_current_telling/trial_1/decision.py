"""What each curve says it is worth paying to raise the house 3 ft. Flood chances are invented and the same for all."""
import sys,csv
import numpy as np
from score import curve,REF,FFH,OCT,BINS
DEP=np.array([0,1,2,3,4,5,6,8,10,12]); P=np.array([.06,.04,.025,.015,.010,.0065,.004,.002,.001,.0004])
VALUE,LIFT,YEARS,RATE=300_000,3,30,.04

def yearly(f,shift=0):
    """Average yearly damage in dollars, and the chance of a year beyond the curve (counted as nothing, and shown)."""
    d=np.linspace(0,12,2401); p=np.exp(np.interp(d,DEP,np.log(P))); c=f(d-shift); c=np.where(d-shift<=0,0,c)
    un=np.isnan(c); mid=(np.nan_to_num(c)[1:]+np.nan_to_num(c)[:-1])/2
    return float((mid*-np.diff(p)).sum())*VALUE,float((-np.diff(p))[un[1:]].sum())

def worth(f):
    a,ua=yearly(f); b,_=yearly(f,LIFT)
    return (a-b)*(1-(1+RATE)**-YEARS)/RATE,a,ua

def record():
    """The recorded damage as a curve: band means at band middles, never falling, half the first band at 0.5 ft."""
    x=[(a+b)/2+FFH for a,b in zip(BINS,BINS[1:])]; y=list(np.maximum.accumulate([v[1] for v in OCT.values()]))
    return curve([0,.5]+x+[12],[0,y[0]*.5]+y+[y[-1]])

if __name__=="__main__":
    F={"record":record(),**{k:curve([x+FFH for x in a],b) for k,(a,b) in REF.items()}}
    for a in sys.argv[1:]:
        n,p=a.split("=",1)
        q=[(float(r[0]),float(r[1]) if r[1].strip() else np.nan) for r in list(csv.reader(open(p)))[1:] if r]
        if q[0][0]>0: q=[(0.,0.)]+q
        F[n]=curve(*zip(*q))
    for k,f in F.items():
        w,a,u=worth(f); print(f"{k:12} worth paying up to ${w:,.0f}  yearly damage ${a:,.0f}  chance of a year beyond the curve {u:.2%}")
