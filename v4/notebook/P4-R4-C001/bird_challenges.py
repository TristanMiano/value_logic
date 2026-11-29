"""Cross-fit the price of revising a one-bit identification on the Bluebirds annotations."""
from collections import Counter, defaultdict
from functools import cache
from math import comb
from pathlib import Path
import sys

import numpy as np
import yaml

from amendment import design, FILING
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/"P4-R3-C001"))
from source_cache import read_source

REV = "fe5ba700f1adbb489c69af311558d64370d73d36"
DIGESTS = {"gt":"c9eb769c845ca99495a07b5c28c4290c78436fd8eac65c0747736c4ef8126340",
           "labels":"8b1b28e4b869b19bb03beac476c7073149cef784f9524ebe17380a1292a6126c"}
READ, EXPERT, LIMIT = .01,.20,34
# Expected outputs: accuracy, new reads, actual amendments, professional adjudications.
MODES=("unanimity","capped tally","flags")


def sample():
    maps={}
    for name,digest in DIGESTS.items():
        url=f"https://raw.githubusercontent.com/welinder/cubam/{REV}/demo/bluebirds/{name}.yaml"
        maps[name]=yaml.safe_load(read_source(f"w4_bird_{name}.yaml",url,digest))
    ids=sorted(maps["gt"])
    voters=maps["labels"]
    assert all(set(votes)==set(ids) for votes in voters.values())
    return np.array([[bool(votes[i]) for votes in voters.values()] for i in ids]),np.array([maps["gt"][i] for i in ids])


@cache
def seq_prob(size):
    """Probability of a particular n-long binary sequence, indexed by yes count and pool."""
    result=np.zeros((size+1,size+1,size+1))
    for n in range(size+1):
        for k in range(n+1):
            for pool in range(k,size-n+k+1):
                result[n,k,pool]=comb(size-n,pool-k)/comb(size,pool)
    return result


def guard_next(kind,m,state,contrary,n,k):
    """Return next register, or a Boolean terminal ruling change."""
    if kind=="unanimity":
        if not contrary:
            return False
        return True if n==m else ()
    if kind=="capped tally":
        net=2*k-n
        if net==m:
            return True
        if net<0 or n>=8*m:
            return False
        return ()
    j,block,run=state
    if contrary:
        if run+1<j:
            return j,block,run+1
        return True if j==m else (j+1,0,0)
    return False if block+1==2**j else (j,block+1,0)


@cache
def guard_paths(kind,m,limit):
    state=(1,0,0) if kind=="flags" else ()
    live={(0,state):1}
    terminal=Counter()
    for n in range(1,limit+1):
        next_live=Counter()
        for (old_k,old_state),mass in live.items():
            for contrary in (0,1):
                k=old_k+contrary
                new=guard_next(kind,m,old_state,contrary,n,k)
                if type(new) is bool:
                    terminal[n,k,int(new)]+=mass
                elif n==limit:
                    terminal[n,k,0]+=mass
                else:
                    next_live[k,new]+=mass
        live=next_live
    assert sum(v*2**(limit-n) for (n,_,_),v in terminal.items())==2**limit
    return terminal


@cache
def guard_law(size,contrary_count,type_name,error):
    m,v=design(error,type_name)
    gain=error*v.overturn_wrong-(1-error)*v.overturn_right
    h=error*v.overturn_wrong+(1-error)*v.overturn_right
    fee=READ*(error*v.reads_wrong+(1-error)*v.reads_right)
    if gain<=FILING*h+fee:
        return 0.,0.
    flip=reads=total=0.
    for (n,k,change),ways in guard_paths(type_name,m,min(size,LIMIT)).items():
        mass=ways*seq_prob(size)[n,k,contrary_count]
        flip+=mass*change
        reads+=mass*n
        total+=mass
    assert abs(total-1)<1e-9
    return flip,reads


def compatible(n0,old,strength):
    return [k for k in range(n0+1) if (2*k>n0)==old and (strength is None or k==strength)]


def belief_tables(total,n0,old,strength,training,empirical):
    size=total-n0
    ptrue=np.empty((LIMIT+1,LIMIT+1))
    next_yes=np.empty_like(ptrue)
    allowed=compatible(n0,old,strength)
    if empirical:
        # Each class gets one additional pseudo-image, uniformly spread over whole-panel counts.
        joint=np.full((2,total+1),1/(total+1))
        for truth,count in training:
            joint[int(truth),count]+=1
        reduced=np.zeros((2,size+1))
        full=seq_prob(total)
        for k0 in allowed:
            pools=np.arange(k0,size+k0+1)
            reduced+=joint[:,pools]*comb(n0,k0)*full[n0,k0,pools]
    else:
        initial=np.array([sum(comb(n0,k)*s**k*(1-s)**(n0-k) for k in allowed)
                          for s in (.25,.75)])
    for n in range(LIMIT+1):
        for k in range(n+1):
            if empirical:
                weight=reduced*seq_prob(size)[n,k,:]
                per_class=weight.sum(axis=1)
                next_yes[n,k]=(weight.sum(axis=0)@(np.arange(size+1)-k))/((size-n)*per_class.sum())
            else:
                rate=np.array([.25,.75])
                per_class=initial*rate**k*(1-rate)**(n-k)
                next_yes[n,k]=per_class@rate/per_class.sum()
            ptrue[n,k]=per_class[1]/per_class.sum()
    return ptrue,next_yes


def optimal(truth_prob,next_yes,old,expert):
    policy=np.full((LIMIT+1,LIMIT+1),-1,dtype=int)
    value=np.zeros_like(truth_prob)
    for n in range(LIMIT,-1,-1):
        for k in range(n+1):
            p=truth_prob[n,k]
            wrong=(1-p) if old else p
            choices=[1-wrong,wrong-FILING,1-EXPERT-FILING*wrong if expert else -2]
            if n<LIMIT:
                choices.append(-READ+next_yes[n,k]*value[n+1,k+1]+(1-next_yes[n,k])*value[n+1,k])
            action=int(np.argmax(choices))
            value[n,k]=choices[action]
            policy[n,k]=action
    return policy


def decode_policy(policy,size,pool,truth,old):
    mass=np.array([1.])
    output=np.zeros(4)
    for n in range(LIMIT+1):
        action=policy[n,:n+1]
        stop=np.array([mass[action==a].sum() for a in range(3)])
        labels=np.array([old,not old,truth])
        output[0]+=stop@(labels==truth)
        output[2]+=stop@(labels!=old)
        output[3]+=stop[2]
        continuing=np.where(action==3,mass,0.)
        output[1]+=continuing.sum()
        if not np.any(continuing):
            break
        next_yes=np.clip((pool-np.arange(n+1))/(size-n),0.,1.)
        mass=np.r_[continuing*(1-next_yes),0.]+np.r_[0.,continuing*next_yes]
    return output


def evaluate(fold,labels,truths,n0):
    total=labels.shape[1]
    size=total-n0
    counts=labels.sum(axis=1)
    train=list(zip(truths[~fold],counts[~fold]))
    strategies={}
    for old in (False,True):
        for strength in [None]+compatible(n0,old,None):
            for source in ("independent","trained"):
                tp,ny=belief_tables(total,n0,old,strength,train,source=="trained")
                for expert in ((False,True) if source=="trained" else (False,)):
                    tag=source+(" + expert" if expert else "")
                    strategies[tag,old,strength]=optimal(tp,ny,old,expert)
    results={}
    for i in np.flatnonzero(fold):
        truth,pool=bool(truths[i]),int(counts[i])
        out=defaultdict(lambda:np.zeros(4))
        for k0 in range(n0+1):
            w=comb(n0,k0)*seq_prob(total)[n0,k0,pool]
            if not w:
                continue
            old=2*k0>n0
            same=old==truth
            remaining=pool-k0
            out["keep"]+=w*np.array([same,0,0,0])
            assumed_error=.25 if n0==1 else 5/32
            for kind in MODES:
                flip,reads=guard_law(size,size-remaining if old else remaining,kind,assumed_error)
                out[kind]+=w*np.array([same*(1-flip)+(not same)*flip,reads,flip,0])
            fresh=5-n0
            for extra in range(fresh+1):
                mass=comb(fresh,extra)*seq_prob(size)[fresh,extra,remaining]
                decision=2*(k0+extra)>5
                out["majority of five, retained tally"]+=w*mass*np.array([decision==truth,fresh,decision!=old,0])
            for (tag,b,strength),policy in strategies.items():
                if b!=old or (strength is not None and strength!=k0):
                    continue
                name=tag+(" + tally" if strength is not None else " + ruling")
                out[name]+=w*decode_policy(policy,size,remaining,truth,old)
        results[int(i)]=dict(out)
    return results


def net(rows):
    return rows@np.array([1.,-READ,-FILING,-EXPERT])


def comparison(diff):
    # Descriptive paired image resampling conditional on the two fitted codebooks.
    rng=np.random.default_rng(446)
    indices=rng.integers(0,len(diff),size=(15000,len(diff)))
    return np.quantile(diff[indices].mean(axis=1),[.025,.975])


def main():
    labels,truth=sample()
    n,width=labels.shape
    assert width-3>LIMIT
    hard=(2*labels.sum(axis=1)>width)!=truth
    print("images, raters, true class, wrong majority",n,width,int(truth.sum()),int(hard.sum()))
    for n0 in (1,3):
        fold=np.arange(n)%2==0
        answers=evaluate(fold,labels,truth,n0)|evaluate(~fold,labels,truth,n0)
        rows={name:np.array([answers[i][name] for i in range(n)]) for name in answers[0]}
        print("initial number",n0)
        for name,a in rows.items():
            print(name, "accuracy, new reads, amendments, expert upgrades",
                  *np.round(a.mean(axis=0),5),"net",round(net(a).mean(),5),"hard accuracy",round(a[hard,0].mean(),4))
        for a,b in (("trained + ruling","independent + ruling"),
                    ("trained + expert + ruling","trained + ruling"),
                    ("trained + tally","trained + ruling"),
                    ("capped tally","keep")):
            diff=net(rows[a]-rows[b])
            print(a,"minus",b,"net",round(diff.mean(),5),"paired interval",np.round(comparison(diff),5))
        assert all(np.all((r[:,0]>=-1e-10)&(r[:,0]<=1+1e-10)) for r in rows.values())
        assert np.max(abs(rows["trained + ruling"]-rows["trained + tally"]))<1e-9 if n0==1 else True


if __name__=="__main__":
    main()
