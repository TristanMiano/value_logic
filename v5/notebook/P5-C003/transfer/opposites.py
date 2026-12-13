"""Practical disagreement inside a measured class of close teachers."""
from report import *
from solve import Game
from prizes import teachers


def costs(g):
    pay=teachers(g)[0]
    q,v=g.solve(pay)
    ids=g.nonempty[g.num[g.nonempty]>1]
    # No common favorite, even allowing near ties within 1e-9.
    top=np.maximum.reduceat(q,g.offset[:-1],axis=0)
    can=q>=top[g.S]-1.e-9
    clash=~np.logical_or.reduceat(can[:,::2]&can[:,1::2],g.offset[:-1],axis=0)
    w=g.weights(g.nonempty)*g.side
    diff=w@(v[:,::2]+v[:,1::2])
    return g.weights(ids)@clash,diff


def classes(data,tol=.01):
    p,v,w,n=grade(data)
    observations=w[:,:,C:]
    space=(n["optimal"]-n["uniform"])[:,:,:7].mean(-1)
    h=len(w)
    tbound=t.ppf(1-.05/(G*M*(M-1)),h-1)
    for i,g in enumerate(NAMES):
        x=observations[:,i]
        # cost of teacher j (column) relative to using teacher k (row)
        # minus the chosen fraction of achievable improvement over random.
        y=x[:,:,None]-x[:,None,:]-tol*space[:,i,None,None]
        avg=y.mean(0)
        z=avg+tbound*y.std(0,ddof=1)/np.sqrt(h)
        close=np.all(avg<=0.,axis=0)
        both=np.all(close.reshape(-1,2),axis=1)
        guard=np.all(z<=0.,axis=0)
        safe=np.all(guard.reshape(-1,2),axis=1)
        clash,diff=costs(Game(g))
        print(g,"near & pairs",close.sum(),both.sum(),"screen",guard.sum(),safe.sum(),
              "mean conflict / price",tab([clash[both].mean(),diff[both].mean()]),
              "best pair",str(data["names"][i,C+2*np.argmax(both*clash)]),
              "conflict",np.max(clash[both]))
        if np.any(safe):
            print("screen pairs mean",tab([clash[safe].mean(),diff[safe].mean()]))


if __name__=="__main__":
    data=read()
    for tol in (.01,.02):
        print('tolerance',tol)
        classes(data,tol)
