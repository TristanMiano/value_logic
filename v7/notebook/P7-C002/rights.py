"""Factorial assignment of comparison files with identical individual marginals."""
import sys
from pathlib import Path
import numpy as np
from tuition_results import SITES, WIDTHS, SEEDS, location
from tutor_market import S,K,C,tape
from school import save


def offer(payments,forecast,days,fee):
    """Constrained procurement under posted per-customer prices.

    Candidate teachers each have two possible interfaces. The free option is
    each user's higher forecast among public refit and decline. A matched
    order is only executed when both select a service from the same teacher.
    An additional option lets them agree to a second choice.
    """
    n=forecast.shape[0]
    ix,iy,it=np.indices(forecast.shape[:3])
    charge=(np.arange(C)>=S)*fee[:,None,:,None]
    net=payments[...,:C]-charge
    quoted=forecast[...,:C]-charge
    free=quoted[...,:S].round(11).argmax(3)
    fb=net[ix,iy,it,free]
    val=quoted[ix,iy,it,free]
    select=quoted.round(11).argmax(3)
    task=np.where(select>=S,(select-S)%K,K)
    # Both select a paid source with the same goal. They can differ on interface.
    both=(task[:,0]==task[:,1])&(task[:,0]<K)
    award=net[ix,iy,it,select]-fb
    bid=quoted[...,S:].reshape(n,2,len(days),2,K)-val[...,None,None]
    arm=bid.round(11).argmax(3)
    high=bid.max(3)
    fair=np.min(high,axis=1)
    willing=fair.max(2)>1.e-11
    preferred=fair.round(11).argmax(2)
    j=np.broadcast_to(preferred[:,None,:],arm.shape[:3])
    compromise=S+j+K*arm[ix,iy,it,j]
    realized=net[ix,iy,it,compromise]-fb
    def avg(x):
        return np.average(x,axis=-1,weights=days)
    def mean(x):
        return avg(x).mean(1)
    def record(mask,u):
        outcome=mask[:,None,:]*u
        g=(u>0).all(1)
        bad=(u<0).all(1)
        return np.stack([avg(mask),avg(g&mask),avg(bad&mask),mean(outcome),
                         avg(outcome).min(1),avg(outcome[:,0]),avg(outcome[:,1])],-1)
    expanded=np.where(both[:,None,:],award,realized)
    return dict(first=record(both,award),bargain=record(willing,realized),
                fallback=record(willing|both,expanded),raw=avg(award),task=task)


def collect(x,d):
    # Compute the forecast of each customer on BOTH possible historical files.
    # Both role slots see file A in 'matched'. Swapping the role slots of a
    # disjoint panel after running its counterpart gives forecasts on file B.
    h=tape(x,d,SEEDS,"both","own")
    _,_,one,days,fees=h
    h2=tape(x[:,::-1],d,SEEDS,"both","own")
    assert np.array_equal(fees,h2[-1])
    two=h2[2][:,::-1]
    matched=tape(x,d,SEEDS,"both","matched")[2]
    assert np.array_equal(one[:,0],matched[:,0])
    assert np.array_equal(two[:,1],matched[:,1])
    # one = (A,B), two = (B,A). No labels are exchanged across objectives.
    cases=[one,two,np.stack([one[:,0],two[:,1]],1),
           np.stack([two[:,0],one[:,1]],1)]
    # Use all eight sources including the shuffled control in the award.
    fixed=np.array([x[:,:,i:i+7].mean(2) for i in range(d,x.shape[2],7)]).transpose(1,2,0,3)
    results=[offer(fixed,f,days,fees) for f in cases]
    anti,same=(.5*(results[k]["raw"]+results[k+1]["raw"]) for k in (0,2))
    np.testing.assert_allclose(anti,same,rtol=0,atol=1.e-11)
    eye=np.eye(K+1)[:,:K]
    delta=eye[results[0]["task"]]-eye[results[1]["task"]]
    # First customer has A minus B. Second has B minus A, hence the minus.
    dot=-.5*(delta[:,0]*delta[:,1]).sum(-1)
    prediction=np.average(dot,axis=1,weights=days)
    reports={}
    for rule in ("first","bargain","fallback"):
        anti,same=(.5*(results[k][rule]+results[k+1][rule]) for k in (0,2))
        if rule=="first":
            np.testing.assert_allclose(same[:,0]-anti[:,0],prediction,rtol=0,atol=1.e-11)
        reports[rule]={"separate":anti,"shared":same,"change":same-anti}
    return reports


def calculate(tmp):
    cols=("buy","both_win","both_lose","gain","lower","mid","quiet")
    for site in SITES:
        for width in WIDTHS:
            with np.load(location(tmp,site,width)) as f:
                for method in ("fixed","update"):
                    result=collect(f[method],int(f["delay"]))
                    for rule,v in result.items():
                        for contrast,x in v.items():
                            row=dict(site=site,width=width,reading=method,rule=rule,
                                assignment=contrast)
                            for j,tag in enumerate(cols):
                                row[tag]=x[:,j].mean()
                                row[tag+"_se"]=x[:,j].std(ddof=1)/np.sqrt(len(x))
                            yield row


if __name__=="__main__":
    save(Path(sys.argv[2])/"evidence_rights.csv",calculate(Path(sys.argv[1])))
