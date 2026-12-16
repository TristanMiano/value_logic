"""Which differences survive a matched history?"""
import sys
from pathlib import Path
import numpy as np
from scipy.stats import t
from transfer7 import WIDTHS,OFF,save
from memory7 import CUTS,path
from response7 import gather,predict,load


def data(work,w):
    parts=[]
    for off in OFF:
        with np.load(path(work,w,off)) as r:parts.append(r["a"])
    return np.concatenate(parts,axis=2)


def sep(freq):
    return 2*(freq.mean()*(1-freq.mean())+freq.var(ddof=1)/len(freq))


def table(work,out):
    rows=[]
    checks=[]
    forecasts=[]
    for w in WIDTHS:
        a=data(work,w)
        independent=a[:,:2].reshape(-1,*a.shape[2:])
        final=independent[:,:,-1]
        n=final.shape[1]
        estimates=predict(load(work,w),gather(work,w))
        z=t.ppf(1-.025/2,n-1)
        for mode,target in (("always",independent.all(2)),("last",final)):
            for name,pred in estimates.items():
                err=(pred[None,:]!=target).mean(0)
                forecasts.append(dict(width=w,target=mode,method=name,
                    errors=err.mean(),se=err.std(ddof=1)/np.sqrt(n),mean=target.mean()))
        for j in (0,1,4,8,16,32,64,128,256,512):
            freq=independent[:,:,j].mean(0)
            d=(a[:,0:1,: ,j]!=a[:,1:,:,j]).mean(0)
            row=dict(width=w,t=j,rate=freq.mean(),different=sep(freq),
                     sometimes=((freq!=0)&(freq!=1)).sum(),
                     changes=(independent[:,:,j]!=final).mean())
            for c,values in zip(CUTS,d,strict=True):
                row[f"d{c}"]=values.mean()
                row[f"se{c}"]=values.std(ddof=1)/np.sqrt(n)
            rows.append(row)
        for label,contrast,cut,center in [("reroll",d[0],.15,.28),("fixed32",d[0]-d[2],.10,.20)]:
            delta=contrast.std(ddof=1)/np.sqrt(n)*z
            est=contrast.mean()
            checks.append(dict(width=w,test=label,center=center,cut=cut,
                est=est,lo=est-delta,hi=est+delta,positive=(contrast>0).sum(),
                negative=(contrast<0).sum(),primary=int(w==32),passes=int(est-delta>cut)))
    save(out/"memory.csv",rows)
    save(out/"memory_checks.csv",checks)
    save(out/"memory_forecast.csv",forecasts)


if __name__=="__main__":
    table(Path(sys.argv[1]),Path(sys.argv[2]))
