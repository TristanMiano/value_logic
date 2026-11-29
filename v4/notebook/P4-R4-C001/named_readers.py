"""Price a verified panel's identities and the ability to choose the next reader."""
from functools import cache
from itertools import permutations, product
from math import comb

import numpy as np
from bird_challenges import EXPERT, FILING, READ, comparison, net, sample, seq_prob

BITS=np.array(list(product((0,1),repeat=4)),dtype=int)
ORDERS=tuple(permutations(range(4)))


def worker_panel(labels,truth):
    rates=np.array([(1+labels[truth==y].sum(axis=0))/(2+sum(truth==y)) for y in (0,1)])
    balanced=(rates[1]+1-rates[0])/2
    return np.argsort(-balanced,kind="stable")[:4],rates


def old_law(values,excluded,n0):
    other=np.delete(values,excluded,axis=1)
    counts=other.sum(axis=1)
    p=seq_prob(other.shape[1])
    law=np.column_stack([comb(n0,k)*p[n0,k,counts] for k in range(n0+1)])
    assert np.max(abs(law.sum(axis=1)-1))<1e-12
    return law


def fit_tables(labels,truth,n0):
    panel,rates=worker_panel(labels,truth)
    old=old_law(labels,panel,n0)
    counts=np.zeros((2,n0+1,16))
    pattern=labels[:,panel]@np.array([8,4,2,1])
    for row,(y,idx) in enumerate(zip(truth,pattern)):
        counts[int(y),:,idx]+=old[row]
    independent=np.empty_like(counts)
    conditional=np.empty_like(counts)
    for y in (0,1):
        # One pseudo-observation prevents zero prior probability of any initial tally.
        old_prob=(counts[y].sum(axis=1)+1/(n0+1))/(sum(truth==y)+1)
        pat=np.prod(np.where(BITS,rates[y,panel],1-rates[y,panel]),axis=1)
        conditional[y]=old_prob[:,None]*pat
        independent[y]=(sum(truth==y)+1)*conditional[y]
    return panel,independent,counts+4*conditional


def decision_tree(weights,old,allowed,expert=False):
    """Exact maximum for any subset/order of the four named reports."""
    trace={}
    @cache
    def solve(used,yes):
        keep=np.all((BITS[:,used]==np.asarray([int(j in yes) for j in used])),axis=1)
        w=weights[:,keep]
        total=w.sum()
        wrong=w[int(not old)].sum()/total
        actions=[("keep",1-wrong),("change",wrong-FILING)]
        if expert:
            actions.append(("expert",1-EXPERT-FILING*wrong))
        if allowed==(-1,):
            ask=[j for j in range(4) if j not in used]
        else:
            ask=[j for j in allowed if j not in used][:1]
        for j in ask:
            p=w[:,BITS[keep,j]==1].sum()/total
            next_used=tuple(sorted((*used,j)))
            val=(1-p)*solve(next_used,yes)+p*solve(next_used,tuple(sorted((*yes,j))))-READ
            actions.append((j,val))
        selected=max(actions,key=lambda a:a[1])
        trace[used,yes]=selected[0]
        return selected[1]
    return solve((),()),trace


def apply(tree,old,values,truth):
    used,yes=(),()
    while True:
        decision=tree[used,yes]
        if decision in ("keep","change","expert"):
            new = old if decision=="keep" else (not old if decision=="change" else truth)
            return np.array([new==truth,len(used),new!=old,decision=="expert"],dtype=float)
        j=decision
        used=tuple(sorted((*used,j)))
        if values[j]:
            yes=tuple(sorted((*yes,j)))


def symmetric(weights):
    # Random assignment of the four candidates to anonymous slots.
    answer=weights.copy()
    many=BITS.sum(axis=1)
    for j in range(5):
        subset=many==j
        answer[:,subset]=weights[:,subset].mean(axis=1)[:,None]
    return answer


def evaluate(fold,labels,truth,n0,detailed=False):
    panel,independent,joint=fit_tables(labels[~fold],truth[~fold],n0)
    start=old_law(labels,panel,n0)
    print("training fold first index",np.flatnonzero(~fold)[0],"training/test selected balanced accuracies",
          np.round([((labels[np.logical_and(~fold,truth)][:,panel].mean(axis=0)
                     +1-labels[np.logical_and(~fold,~truth)][:,panel].mean(axis=0))/2),
                    ((labels[np.logical_and(fold,truth)][:,panel].mean(axis=0)
                     +1-labels[np.logical_and(fold,~truth)][:,panel].mean(axis=0))/2)],3))
    trees={}
    for k in range(n0+1):
        old=2*k>n0
        available=[k] if detailed else [j for j in range(n0+1) if (2*j>n0)==old]
        for name,table in (("independent",independent),("joint",joint)):
            w=table[:,available,:].sum(axis=1)
            _,trees[k,name+" choose"]=decision_tree(w,old,(-1,))
            _,trees[k,name+" choose or expert"]=decision_tree(w,old,(-1,),True)
            _,trees[k,name+" fixed"]=max((decision_tree(w,old,order) for order in ORDERS),key=lambda z:z[0])
            _,trees[k,name+" anonymous"]=decision_tree(symmetric(w),old,(0,1,2,3))
    answers={}
    for i in np.flatnonzero(fold):
        out={}
        for k,mass in enumerate(start[i]):
            if mass==0:
                continue
            old=2*k>n0
            values=labels[i,panel]
            for (q,name),tree in trees.items():
                if k!=q:
                    continue
                if name.endswith("anonymous"):
                    actual=np.mean([apply(tree,old,values[list(order)],truth[i]) for order in ORDERS],axis=0)
                else:
                    actual=apply(tree,old,values,truth[i])
                out[name]=out.get(name,0)+mass*actual
            for name,new,nreads in (("keep",old,0),("best single",values[0],1)):
                out[name]=out.get(name,0)+mass*np.array([new==truth[i],nreads,new!=old,0])
            positive=(labels[i].sum()-k)/(labels.shape[1]-n0)
            uniform=np.array([positive if truth[i] else 1-positive,1,
                              1-positive if old else positive,0])
            out["uniform single"]=out.get("uniform single",0)+mass*uniform
        answers[int(i)]=out
    return answers


def main():
    labels,truth=sample()
    fold=np.arange(len(labels))%2==0
    for n0,detail in ((1,False),(3,False),(3,True)):
        results=evaluate(fold,labels,truth,n0,detail)|evaluate(~fold,labels,truth,n0,detail)
        rows={name:np.array([results[i][name] for i in range(len(labels))]) for name in results[0]}
        hard=(2*labels.sum(axis=1)>labels.shape[1])!=truth
        print("best single correct on wrong/right full-panel majorities",
              rows["best single"][hard,0].sum(),rows["best single"][~hard,0].sum())
        print("original reads, original tally available",n0,detail)
        for name,a in rows.items():
            print(name,"accuracy, reads, changes, experts, net",*np.round(a.mean(axis=0),5),
                  round(net(a).mean(),5),"accuracy negative/positive",
                  *np.round([a[~truth,0].mean(),a[truth,0].mean()],5))
        for a,b in (("best single","uniform single"),("joint choose","joint fixed"),("joint choose","joint anonymous"),
                    ("joint choose","best single"),("joint choose","independent choose"),
                    ("joint choose or expert","joint choose")):
            diff=net(rows[a]-rows[b])
            print(a,"minus",b,round(diff.mean(),6),np.round(comparison(diff),6))


if __name__=="__main__":
    main()
