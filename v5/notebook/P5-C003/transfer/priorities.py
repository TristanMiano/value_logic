"""An explicit decoder for fixed-horizon placement and its stress tests."""
import numpy as np
from run import problem
from prizes import students
from solve import argbest
from models import grade
from report import trip


def decode_cardinal(g):
    # A known scale per adjacent rank. Evaluate once at equally spaced weights.
    a=np.arange(g.na,dtype=float)
    q,_=g.solve((g.cells@a)[:,None])
    norm=np.diff(q[g.row[0],0])
    assert np.min(norm)>0
    rng=np.random.default_rng(9288)
    # 40 distinct users each value 24 unknown facts plus private, known terms.
    load=rng.normal(size=(40,24))
    facts=rng.normal(size=(g.na,24))
    facts-=facts.mean(0)
    offset=rng.normal(size=(g.na,40))
    offset-=offset.mean(0)
    price=facts@load.T+offset
    q,_=g.solve(g.cells@price)
    opening=q[g.row[0]]
    recover=np.zeros_like(price)
    for i,m in enumerate(opening.T):
        order=np.argsort(m)
        recover[order[1:],i]=np.cumsum(np.diff(m[order])/norm)
    recover-=recover.mean(0)
    est=np.linalg.lstsq(load,(recover-offset).T,rcond=None)[0].T
    print("multipliers",norm,"error",abs(est-facts).max())
    assert np.allclose(est,facts,rtol=0,atol=1e-11)


def ordinal(g,q,train):
    qs=g.scatter(q)[train]
    legal=g.legal[train]
    support=legal.T.astype(int)@legal
    order=np.zeros((g.na,q.shape[1]))
    conflict=0
    for i in range(g.na):
        for j in range(i):
            m=legal[:,i]&legal[:,j]
            diff=qs[m,i]-qs[m,j]
            s=np.sign(diff).sum(0)
            order[i]+=np.sign(s)
            order[j]-=np.sign(s)
            conflict+=np.sum((diff>1e-11).any(0)&(diff< -1e-11).any(0))
    if g.name=="count":
        assert conflict==0
    return order,int(np.min(support)>0),conflict


def test(name):
    g=problem(name)
    if name=="count":
        decode_cardinal(g)
    records=[]
    for b in range(16,64):
        train,test=g.parts(b)
        pay=students(g,b)[:,:48]
        q,v=g.solve(pay)
        optimal=(g.weights(test)*g.side)@v
        results=[]
        for n in (16,32,128):
            rows=train[:n]
            priority,complete,conflict=ordinal(g,q,rows)
            act=argbest(priority[g.A],g.offset)
            obs=g.evaluate(pay,act,test)
            reg=optimal-obs
            simple=grade(g,np.empty((g.n,0)),rows,test,q,pay)
            raw=grade(g,g.raw,rows,test,q,pay)
            assert reg.min()>-1.e-10
            if name=="count" and complete:
                assert reg.max()<1.e-10
            results.append([complete,conflict/(48*g.na*(g.na-1)/2),reg.mean(),
                            (obs-simple).mean(),(obs-raw).mean(),(reg<1e-10).mean()])
        records.append(results)
    for n,v in zip((16,32,128),np.transpose(records,(1,0,2))):
        print(name,n,np.round(v.mean(0),7),"vs simple",trip(v[:,3]),"raw",trip(v[:,4]))


if __name__=="__main__":
    for key in ("count","lines","connect","gravity"):
        test(key)
