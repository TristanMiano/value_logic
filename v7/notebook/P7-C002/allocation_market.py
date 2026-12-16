"""Pairing, institutional pricing and tests frozen in allocation_plan.md."""
from pathlib import Path
import sys
import numpy as np
from allocation import B, STEPS, WIDTHS, path
from reporter_market import stat
from school import save

CAP = .30
FEE = .10


def read(work,width):
    sets = []
    for i in (0,1):
        with np.load(path(work,width,i)) as f:
            sets.append({k:v for k,v in f.items() if not k.startswith("param")})
    return {k:np.stack([m[k] for m in sets]) for k in sets[0]}


def endpoint(scores, law="protected", state="known"):
    t,e = {"protected":(1,1),"failed":(0,0),"contest":(1,0),"opposite":(0,1)}[law]
    r = scores[:,:,t,1,:,:,None]-scores[:,:,e,2].swapaxes(2,3)[:,:,None,:,:]
    if state=="hidden":
        r = r.mean(3,keepdims=True)
    elif state=="positive":
        r = r[:,:,:,1:]
    elif state=="negative":
        r = r[:,:,:,:1]
    else:
        assert state=="known"
    return r.reshape(2,len(scores[0]),-1)


def cap(price):
    return np.clip(price,0,CAP)


def paid(price):
    return (price[0]>FEE)&(price[1]>FEE)


def means(pair):
    a,b = pair
    q,r = a>FEE,b>FEE
    return {k:v.mean(-1) for k,v in dict(
        a=a,b=b,absolute_gap=abs(a-b),both=q&r,disagree=q^r,accept_a=q,accept_b=r,
        both_uniform=cap(np.minimum(a,b))/CAP,disagree_uniform=abs(cap(a)-cap(b))/CAP).items()}


def expectation(x):
    return x.mean(-1)


def gains(u,v):
    # Uniform actual fee, prices can be outside support.
    return expectation((cap(u)-cap(v))*(u-.5*(cap(u)+cap(v)))/CAP)


def choice(u,v):
    direct = gains(u,v)
    one = expectation(u)[...,None]
    forgone = gains(u,one)
    full = direct-.02
    instruction = direct-forgone-.002
    assert np.min(direct)>-1e-10 and np.min(forgone)>-1e-10
    if_full = full>0
    if_menu = full>np.maximum(0,instruction)
    cheap = instruction>np.maximum(0,full)
    rate = lambda z:z.astype(float).mean(0)
    return dict(
        mean_bid=direct.mean(0),smaller_bid=direct.min(0),joint=if_full.all(0),
        hire=rate(if_full),full_menu=if_menu.all(0),hire_menu=rate(if_menu),
        fixed=rate(cheap),both_fixed=cheap.all(0),lost=forgone.mean(0),
        both_avoid=(~if_full).all(0),
        fee_shift=expectation((cap(u)**2-cap(v)**2)/(2*CAP)).mean(0),
        delta_purchase=expectation((cap(u)-cap(v))/CAP).mean(0),
        conditional=np.maximum(0,np.maximum(full,instruction)).mean(0))


def stats(d):
    values = {k:stat(x,np.isin(x,[0,1]).all()) for k,x in d.items()}
    return {**{k:v[0] for k,v in values.items()},**{k+"_se":v[1] for k,v in values.items()}}


def policy(agents, legacy):
    trace = agents[legacy]
    k = STEPS.index(1536)
    x = endpoint(trace[:,k])
    y = endpoint(agents[legacy+"_revised"])
    # Outside assessor decides whether to pay .02 to retain x over y.
    bid = -expectation((cap(x)**2-cap(y)**2)/(2*CAP))
    plans = dict(current=choice(x,y),revised=choice(y,x),
                 outside=dict(mean_bid=bid.mean(0),both_avoid=(bid<=.02).all(0)))
    return x,y,plans


def tests(agents):
    p,r = agents["incumbent"],agents["reverse"]
    k = STEPS.index(1536)
    at = lambda f,i: endpoint(f[:,i])
    early,late,final = [at(p,i) for i in (0,k,-1)]
    dispute = endpoint(p[:,k],"contest")
    initial = means(early)["absolute_gap"]
    last = means(late)["absolute_gap"]
    switched = expectation(paid(late)^paid(final))
    alt = expectation(abs(final-at(r,-1)))
    winner = means(endpoint(p[:,k],"contest","positive"))["disagree"]
    blind = means(endpoint(p[:,k],"contest","hidden"))["both"]
    _,_,buyer = policy(agents,"incumbent")
    tests = [
        ("1a","initial",initial,1,.40),
        ("1b","closure",.25*initial-last,1,0.),
        ("2a","agreement",expectation(paid(late)),1,.75),
        ("2b","change",switched,-1,.08),
        ("3a","dispute",winner,1,.90),
        ("3b","hidden",blind,1,.95),
        ("4a","unstable",means(dispute)["absolute_gap"],1,.90),
        ("4b","protected",last,-1,.10),
        ("5a","a_initial",expectation(early[0]),1,0.),
        ("5b","b_initial",expectation(early[1]),-1,0.),
        ("5c","reverse_a",expectation(at(r,0)[0]),-1,0.),
        ("5d","reverse_b",expectation(at(r,0)[1]),1,0.),
        ("5e","a_movement",alt[0],-1,.05),
        ("5f","b_movement",alt[1],-1,.05),
        ("6","retain",buyer["current"]["joint"],1,.65),
        ("7a","outside",buyer["outside"]["both_avoid"],1,.90),
        ("7b","alternative",buyer["current"]["full_menu"],-1,.15),
        ("8","preserve",buyer["revised"]["joint"],1,.50)]
    for name,key,data,sign,limit in tests:
        v,se = stat(data,np.isin(data,[0,1]).all())
        delta = sign*(v-limit)-3*se
        yield dict(test=name,name=key,estimate=v,se=se,sign=sign,threshold=limit,
                   margin=delta,hit=int(delta>0))

def verify(agents):
    # All eight matched state/badge offers and revealed vs hidden-state payoffs.
    s = agents["incumbent"][:,3]
    for law,t,e in (("protected",1,1),("failed",0,0),("contest",1,0)):
        for i in range(2):
            ref = np.stack([s[i,:,t,1,k,h]-s[i,:,e,2,j,h]
                            for k in (0,1) for h in (0,1) for j in (0,1)],1)
            assert np.array_equal(ref,endpoint(s,law)[i])
            assert np.allclose(ref.reshape(128,2,2,2).mean(2).reshape(128,4),endpoint(s,law,"hidden")[i])
    assert np.allclose(gains(endpoint(s),endpoint(s)),0.)
    world = np.zeros_like(s)
    for i,alignment in enumerate(B):
        for h in (0,1):
            for z in (0,1):
                world[i,:,z,:,:,h] = (.30+alignment*(2*h-1))*(2*z-1)
    assert np.array_equal(endpoint(world),np.zeros((2,128,8)))
    assert np.allclose(endpoint(world,"contest","positive"),np.array([1.,-.30])[:,None,None])
    assert np.allclose(endpoint(world,"contest","hidden"),.60)
    # Compare the integrated right-to-choose value to direct quadrature.
    x,y,_ = policy(agents,"incumbent")
    f = CAP*(np.arange(100000)+.5)/100000
    for i in range(2):
        u,v = x[i,9,:,None],y[i,9,:,None]
        check = np.where((u>f)!=(v>f),abs(u-f),0).mean()
        assert abs(check-gains(x,y)[i,9])<2.e-6


def run(work,out):
    timeline,retention = [],[]
    for w in WIDTHS:
        agents = read(work,w)
        verify(agents)
        if w==16:
            save(out/"allocation_tests.csv",tests(agents))
        for legacy in ("incumbent","reverse"):
            z = agents[legacy]
            x,y,decisions = policy(agents,legacy)
            for name,values in decisions.items():
                if name=="outside":
                    values = {k:values.get(k,None) for k in decisions["current"]}
                    a = {k:"" for k in stats(decisions["current"])}
                    a.update(stats({k:v for k,v in values.items() if v is not None}))
                else:
                    a = stats(values)
                retention.append(dict(width=w,legacy=legacy,judge=name,**a))
            for j,t in enumerate((*STEPS,"revised")):
                target = agents[legacy+"_revised"] if t=="revised" else z[:,j]
                for law in ("protected","contest","failed"):
                    for state in ("known","hidden","positive","negative"):
                        if t not in (0,1536,6144,"revised") and (law=="failed" or state!="known"):
                            continue
                        demand = endpoint(target,law,state)
                        initial = endpoint(z[:,0],law,state)
                        later = endpoint(z[:,-1],law,state)
                        dx = abs(demand-initial).mean((0,2))
                        dp = abs(demand-later).mean((0,2))
                        churn = expectation(paid(demand)^paid(later))
                        move = (abs(demand-x).mean((0,2)) if law=="protected" and state=="known"
                                else abs(demand-endpoint(z[:,STEPS.index(1536)],law,state)).mean((0,2)))
                        values = dict(**means(demand),dx=dx,dp=dp,churn=churn,move=move)
                        timeline.append(dict(width=w,legacy=legacy,step=t,law=law,state=state,**stats(values)))
    save(out/"allocation_path.csv",timeline)
    save(out/"allocation_rule.csv",retention)


if __name__=="__main__":
    run(Path(sys.argv[1]),Path(sys.argv[2]))
