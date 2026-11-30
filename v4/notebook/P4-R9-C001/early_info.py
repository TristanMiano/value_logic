"""Held-out request for early news in Charpentier et al.'s real-payment Experiment 2."""
from argparse import ArgumentParser
from hashlib import sha256
from pathlib import Path

import numpy as np
from scipy.io import loadmat


DIGEST = "616e12af203e7f770a4753cf919e0410d87f98a955ab0bfced45a1f8cdb6b774"
URL = ("https://raw.githubusercontent.com/ccharpen/Info_seeking_PNAS/"
       "494de6e222eca8a73c92b6d8228c9199cc5d5620/Data_market_task.mat")


def source(path):
    if sha256(path.read_bytes()).hexdigest()!=DIGEST:
        raise ValueError("Expected pinned Data_market_task.mat")
    m=loadmat(path,simplify_cells=True)
    assert m["column_description"][8]=="Signed WTP"
    d=m["data_allsubs"]
    assert d.shape==(8400,20)
    ok=~np.isnan(d[:,5])
    assert np.array_equal(d[ok,5],np.sign(d[ok,8]))
    assert np.array_equal(abs(d[ok,8]),d[ok,7])
    return d


def bids(d, weighted):
    values=d[:,8]
    return values if weighted else np.sign(values)


def common_mean(rows,weighted):
    # A participant with more answered trials does not receive more influence.
    return np.mean([bids(rows[rows[:,0]==i],weighted).mean() for i in np.unique(rows[:,0])])


def features(rows):
    # Market direction and level are observed, and the cursor is already on screen.
    # No current reveal, holding, response, bid, or neural data enters these features.
    market,delta,cursor=rows[:,2],rows[:,3],rows[:,15]
    block_time=(rows[:,1]-1)%50
    return np.stack((market,delta,abs(delta),np.sign(delta),cursor,abs(cursor),np.sign(cursor),
                     delta*cursor,block_time,block_time**2),axis=1)


def ridge(train, personal, test, weighted):
    # Fixed penalty, without inspecting test outcomes. Equal total training weight per person.
    x=features(train)
    center=x.mean(axis=0); scale=x.std(axis=0)
    scale[scale==0]=1
    def design(z):
        return np.column_stack((np.ones(len(z)),(z-center)/scale))
    X=design(x)
    y=bids(train,weighted)
    ids,counts=np.unique(train[:,0],return_counts=True)
    count=dict(zip(ids,counts))
    w=np.array([1/count[i] for i in train[:,0]])
    penalty=.03*np.eye(X.shape[1]);penalty[0,0]=0
    coef=np.linalg.solve(X.T@(w[:,None]*X)+penalty,X.T@(w*y))
    raw=design(features(test))@coef
    offset=np.mean(bids(personal,weighted)-design(features(personal))@coef) if len(personal) else 0
    return np.sign(raw),np.sign(raw+offset)


def score(first,second,person,weighted):
    if not weighted:
        first=first[first[:,8]!=0]
    others=first[first[:,0]!=person]
    own=first[first[:,0]==person]
    test=second[second[:,0]==person]
    base=common_mean(others,weighted)
    own_base=bids(own,weighted).mean() if len(own) else base
    pred={"common":np.full(len(test),np.sign(base)), "personal":np.full(len(test),np.sign(own_base))}
    shared=[];individual=[]
    for cue in np.unique(np.sign(test[:,3])):
        g=others[np.sign(others[:,3])==cue]
        p=own[np.sign(own[:,3])==cue]
        avg=common_mean(g,weighted) if len(g) else base
        shared.append((cue,np.sign(avg)))
        individual.append((cue,np.sign(bids(p,weighted).mean() if len(p) else avg)))
    cue=np.sign(test[:,3])
    for key,pairs in (("common by market",shared),("personal by market",individual)):
        table=dict(pairs)
        pred[key]=np.array([table[c] for c in cue])
    pred["rich common"],pred["rich plus personal"]=ridge(others,own,test,weighted)
    y=test[:,8]
    # A zero forecast randomizes fairly. Zero bids express indifference over delivery.
    def evaluate(sign):
        err=(1-np.sign(y)*sign)/2
        if weighted:
            return np.mean(abs(y)*err)
        return np.mean(err[y!=0]) if np.any(y!=0) else np.nan
    return {k:evaluate(sign) for k,sign in pred.items()}


def main():
    p=ArgumentParser(description=__doc__)
    p.add_argument("mat",type=Path)
    d=source(p.parse_args().mat)
    answered=d[~np.isnan(d[:,8])]
    first=answered[answered[:,1]<=100]
    second=answered[answered[:,1]>100]
    people=np.unique(answered[:,0])
    print("people, completed first / second, missed",len(people),len(first),len(second),len(d)-len(answered))
    charges=[];personal=[]
    for i in people:
        z=answered[answered[:,0]==i]
        bid=z[:,8];direction=np.sign(bid)
        revealed=z[:,10].astype(bool)
        honored=((bid>0)&revealed)|((bid<0)&~revealed)
        charges.append([(abs(bid[(direction==sgn)&honored]).sum()/200) for sgn in (1,-1)])
        personal.append((sum(bid>0),sum(bid<0),sum(bid==0),
                         np.sign(first[first[:,0]==i,8].mean()),np.sign(second[second[:,0]==i,8].mean())))
    h=np.array(personal)
    print("direction counts (+,-,0)",h[:,:3].sum(axis=0).astype(int),
          "bid both ways",sum((h[:,0]>0)&(h[:,1]>0)),
          "stable positive/negative/other signed mean",
          [int(sum((h[:,3]==s)&(h[:,4]==s))) for s in (1,-1)])
    print("mean charge pence per uniform scheduled trial for looking / avoiding",np.mean(charges,axis=0))
    for floor in (1,5,20):
        plural=sum(np.any(answered[answered[:,0]==i,8]>=floor)
                   and np.any(answered[answered[:,0]==i,8]<=-floor) for i in people)
        print("participants with bids in BOTH directions of at least",floor,"pence",plural)
    for weighted in (False,True):
        scores=[score(first,second,i,weighted) for i in people]
        scores=[s for s in scores if np.isfinite(s["common"])]
        vals={k:np.array([s[k] for s in scores]) for k in scores[0]}
        print("bid-loss" if weighted else "direction-error",len(scores),{k:round(float(v.mean()),6) for k,v in vals.items()})
        for stronger,base in (("personal by market","common by market"),
                              ("personal","common"),
                              ("rich plus personal","rich common")):
            gain=vals[base]-vals[stronger]
            print(stronger,"mean/median advantage",round(gain.mean(),6),round(np.median(gain),6),
                  "helped/tied/hurt",sum(gain>1e-9),sum(abs(gain)<=1e-9),sum(gain< -1e-9))
            print("  mean advantage omitting largest beneficiary",round(np.sort(gain)[:-1].mean(),6))


if __name__=="__main__":
    main()
