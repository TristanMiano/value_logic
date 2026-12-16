"""Apply the six forecasts from transfer_plan.md to the fixed sequences."""
from pathlib import Path
import sys
import numpy as np
from rentals import cities
from bulletin import LEVEL, market, trial, noise_free_benefit
from school import save


def omit(x,w=14):
    n=len(x)
    assert n>w>0
    cs=np.r_[np.zeros_like(x[:1]),np.cumsum(x,axis=0)]
    return (cs[-1]-(cs[w:]-cs[:-w]))/(n-w)


def shared(s,transport,city,alternative):
    a,b,y=s.a,s.b,s.y
    assert len(y)-b>=75
    q=trial(s,"ridge_joint")
    rivals=[trial(s,"level"),trial(s,"am"),trial(transport,"ridge_joint")]
    pcodes=q["self"]
    pct=np.array(LEVEL)[pcodes]
    same=(q["answer"][b:,pcodes[0]]==q["answer"][b:,pcodes[1]]).mean()
    z=q["answer"][b:,1]
    residual=y[b:]-q["base"][b:]
    jump=q["jump"][1]
    delta=np.zeros(2)
    if z.any() and (~z).any():
        delta=residual[z].mean(0)-residual[~z].mean(0)
    ref=1.e3*q["change"][b:,1]
    before=1.e3*q["change"][a:b,1].mean(0)
    gain=ref.mean(0)
    level,am,foreign=[1.e3*r["change"][b:,1] for r in rivals]
    cuts=omit(ref)
    agree=round(abs(pct[0]-pct[1]),9)
    direct=noise_free_benefit(y,q["base"],
             np.c_[s.get("ridge_high"),s.get("ridge_quiet")])
    tests=[min(before)>.15 and min(gain)>.15 and cuts.min()>0,
           jump[0]>.04 and jump[1]<-.04 and delta[0]>0 and delta[1]<0,
           min(gain-level.mean(0))>=.05,
           min(gain)>0 and min(am.mean(0)-.5*gain)>=0,
           max(pct)<=.25 and agree<=.10 and same>=.85,
           min(foreign.mean(0))>.10]
    hit=''.join('Y' if v else 'N' for v in tests)
    print(city,alternative,hit)
    for i,role in enumerate(["midday","quiet"]):
        loss=.5e3*np.mean(residual[:,i]**2)
        later=ref[:,i]
        yield dict(city=city,public=alternative,role=role,tests=hit,
            fit_days=a,cal_days=b-a,eval_days=len(y)-b,rare=int(sum(~z)),
            q=q["q"][1],cal_gain=before[i],gain=gain[i],loss=loss,share=gain[i]/loss,
            min14=cuts[:,i].min(),max14=cuts[:,i].max(),
            jump=jump[i],residual_jump=delta[i],level=level[:,i].mean(),
            beat_level_min14=omit(ref-level)[:,i].min(),am=am[:,i].mean(),
            private_pct=pct[i],answer_agree=same,transport=foreign[:,i].mean(),
            transport_min14=omit(foreign)[:,i].min(),continuous=1.e3*q["full"][b:,i].mean(),
            direct=1.e3*direct[b:,i].mean(),lost=int(sum(later<0)),net=gain[i]-.15,
            rare_total=later[~z].sum()/len(later),other_total=later[z].sum()/len(later),
            affordable=int(before[i]>.15))


def performance(s,city,alt):
    a,b=s.a,s.b
    for name in s.names:
        read=trial(s,name)
        shared=read["sum"]
        for i,role in enumerate(("midday","quiet")):
            changes=read["change"][:,:,i]*1.e3
            g=changes[b:]
            choice=read["self"][i]
            yield dict(city=city,public=alt,score=name,role=role,fixed=g[:,1].mean(),
                percentile=LEVEL[choice],private=g[:,choice].mean(),
                common=LEVEL[shared],common_gain=g[:,shared].mean(),
                common_cal=changes[a:b,shared].mean(),cal=changes[a:b,choice].mean(),
                min14=omit(g)[:,choice].min(),continuous=1.e3*read["full"][b:,i].mean(),
                jump=read["jump"][choice,i],
                separation=abs(read["answer"][b:,choice].mean()-.5))


def main(tmp,out):
    frames=cities(tmp)
    panels=[]
    diagnostics=[]
    for key,source in (("dc","seoul"),("seoul","dc")):
        df=frames[key]
        for alt in ("default","forest","constant"):
            here=market(df,alt)
            if alt=="default":
                print(key,df.index[[0,here.a,here.b,-1]],np.corrcoef(here.y[here.b:].T)[0,1])
            there=market(df,alt,frames[source])
            assert np.array_equal(here.public,there.public)
            panels.extend(shared(here,there,key,alt))
            diagnostics.extend(performance(here,key,alt))
    save(out/"cities.csv",panels)
    save(out/"city_questions.csv",diagnostics)


if __name__=="__main__":
    main(*map(Path,sys.argv[1:]))
