"""Exploratory repairs. Reduce the reference load or use the public current proposal."""
from pathlib import Path
import sys
import numpy as np
from portfolio import BASE, LIST, clients
from reach import act_value
from reach_fresh import fetch, evaluate
from school import M, baseline, steady, gross, save


def integrate(w, z, state, action, step=60):
    """Gain and probability mass for flipping within each observable price bin."""
    cut = z[:,state,None]
    edges = np.linspace(0.,M,step+1)
    lo,hi = edges[:-1],edges[1:]
    if action:
        hi = np.minimum(hi,cut)
    else:
        lo = np.maximum(lo,cut)
    prob = w[:,None]*np.maximum(hi-lo,0.)/M
    cost = (1-2*action)*(z[:,3,None]-(lo+hi)/2)-BASE
    return (cost*prob).sum(0)/len(z), prob.sum(0)/len(z)


def cells(z, question, mode):
    # At most one feature of the old school and one current case. The old
    # file feature is a known infinite-history opportunity indicator.
    _,p,_=steady(z)
    yes=z[:,1]>question
    reachable=z[:,0]>.04
    receipt = dict(current=np.zeros(len(z)), active=yes,
                   archive=reachable, combined=2*reachable+yes)[mode]
    grid=[]
    for u in range(4):
        for state,prob in enumerate((1-p,p)):
            for y in (0,1):
                grid.append(integrate(prob*(receipt==u), z, state, y))
    result=np.array(grid)
    assert np.isclose(result[:,1].sum(),1)
    return result


def offer(tr, bank, q, method):
    base = cells(tr,q,method)
    raw = cells(bank,q,method)
    decision=base[:,0]>1.e-14
    price=LIST[4] if method in ("active","combined") else 0.
    return (decision*raw[:,0]).sum()-price, (decision*raw[:,1]).sum()


def report(old, test):
    models=clients(old)
    data=list(evaluate(test,models))
    for j,k in enumerate(np.split(test,8)):
        for i,m in enumerate(models):
            z=k[:,:,i].reshape(-1,5)
            tr=old[:,:,i].reshape(-1,5)
            row=data[j*2+i]
            q,_,yes=m.quotes[1]
            forward=act_value(m,z,z[:,1]>q).mean()
            assert np.isclose(forward*.875-LIST[4],row["active"])
            n=k[:,1,i]
            state=dict(market=j,sign=i,entry=row["early"],augmented=row["current"],
                no_control=forward-LIST[4],control=row["active"],
                dose_max=1-(row["current"]+LIST[4]+.0001)/forward,
                C_local=baseline(n).mean(),C_action=(gross(yes,n[:,3])-BASE).mean(),
                C_rate=(n[:,1]>q).mean(),C_value=n[:,3].mean(),
                C_skipped=act_value(m,n,n[:,1]<=q).mean())
            for key in ("current","archive","active","combined"):
                gain,flip=offer(tr,z,q,key)
                state[key]=gain
                state["flip_"+key]=flip
            # Decompose comparator payment schedule from information.
            _,p,_=steady(z)
            change=((1-p)*abs(z[:,0]-yes)+p*abs(z[:,1]-yes))/M
            rebate=BASE*((z[:,1]>q)*(1-change)).mean()
            state["charge_on_change"]=state["no_control"]+rebate
            state["revised_matched"]=.875*(state["active"]+LIST[4])-LIST[4]
            state["control_rebate"]=state["control"]+.875*rebate
            assert state["archive"]<=state["augmented"]+1.e-12
            yield state


if __name__=="__main__":
    tmp,out=map(Path,sys.argv[1:])
    a=np.load(tmp/"development.npy")[1,:,:2]
    x=fetch(tmp)
    save(out/"reconsider.csv",report(a,x))
