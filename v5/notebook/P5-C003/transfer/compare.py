"""Compare archived judgments, forecast features, and solving the two new games."""
import numpy as np
from scipy.stats import rankdata
from baskets import LATER,JUDGES
from models import reader,predict,argbest
from trial import measure

SIZE=(128,32)
HAZ=(.25,.75)
CRITERIA=("prices","ranks","votes","first","mse","law")
CTL=("move","raw","untrained")
DIRECT=("panel","order","random_law","game","optimum","uniform")


def split(g,b):
    train,test=g.parts(500+b)
    cal=np.random.default_rng([4829290,b]).random(g.orbit.max()+1)<.30
    use=cal[g.orbit[train]]
    train,val=train[~use],train[use]
    assert len(train)>=max(SIZE)
    assert not set(g.orbit[test]).intersection(g.orbit[np.r_[train,val]])
    assert not set(g.orbit[train]).intersection(g.orbit[val])
    return train,val,test


def ranking(g,q):
    # Treat numerical coincidences to 12 decimal places as ties.
    items=g.scatter(q.round(12),fill=-np.inf)
    votes=(items==np.max(items,axis=1,keepdims=True)).astype(float)
    votes/=votes.sum(1,keepdims=True)
    place=rankdata(-items,axis=1,method="average")
    rank=1-(place-1)/(g.num[:,None,None]-1)
    return rank[g.legal],votes[g.legal]


def pairs(g,val):
    a,b,w=[],[],[]
    for s in val:
        at=g.offset[s]
        n=g.num[s]
        for j in range(n):
            for i in range(j):
                a.append(at+i)
                b.append(at+j)
                w.append(2./(n*(n-1)))
    assert np.isclose(sum(w),len(val))
    return np.array(a),np.array(b),np.array(w)


def fraction(u,v,w):
    """Both orders of each pair give the same contribution."""
    norm=np.linalg.norm(v,axis=1)
    d=np.sum(u*v,axis=1)
    return np.sum(w*np.divide(d,norm,out=np.zeros_like(d),where=norm>1e-11))/(
        w@np.linalg.norm(u,axis=1))


def pooled(g,x,train,y):
    """A single decoding rule at all positions for all actions."""
    use=g.row[train].ravel()
    use=use[use>=0]
    weight=1./(g.num[g.S[use]]*len(train))
    assert np.isclose(np.sum(weight),1.)
    mean=weight@x[use]
    var=weight@((x[use]-mean)**2)
    z=np.column_stack(((x-mean)/np.maximum(np.sqrt(var),.01),np.ones(len(x))))
    wa=z[use].T*weight
    gram=wa@z[use]
    gram.flat[::len(gram)+1]+=.01
    gram[-1,-1]-=.01
    return z@np.linalg.solve(gram,wa@y[use])


def specialized(g,train,q):
    if g.spec.offer:
        # Supply the true hazard to this benchmark.
        paid=q[g.row[train,0]]
        displayed=np.array([g.states[s][1] for s in train])
        guess=np.empty((g.e,q.shape[1]))
        for i,(mask,_) in enumerate(g.end):
            select=displayed==mask.bit_length()-1
            guess[i]=paid[select].mean(0) if select.any() else paid.mean(0)
        return g.solve(guess)[0]
    # Infer a weak item order by transitive closure of all observed price
    # comparisons. x dominates y iff x is at least as good to KEEP.
    n=g.na
    paths=np.zeros((n,n,q.shape[1]),dtype=bool)
    for s in train:
        j=np.flatnonzero(g.legal[s])
        price=q[g.row[s,j]]
        paths[j[:,None],j[None,:]]|=price[:,None]<=price[None,:]+1.e-12
    for i in range(n):
        paths|=paths[:,i:i+1]&paths[i:i+1]
    # Strictly better known items dominate more when all relations
    # are resolved. Incomparable items can tie. Favor lower index.
    return -paths.sum(1)[g.A]


def collapse(x):
    return np.asarray(x).reshape(2,LATER).mean(1)


class Comparison:
    def __init__(self,g,h,b,judges,later):
        assert g.states==h.states and g.end==h.end
        assert np.array_equal(g.row,h.row)
        assert np.array_equal(g.raw,h.raw)
        assert (g.spec.h,h.spec.h)==HAZ
        self.old=g
        self.games=(g,h)
        self.train,val,self.test=split(g,b)
        self.w=g.weights(val)
        self.i,self.j,self.v=pairs(g,val)
        self.later=later
        q=g.solve(judges)[0]
        self.r=ranking(g,q)
        self.law=g.solve(np.eye(g.e),True)[0]
        self.index=np.cumsum([JUDGES]*3)
        self.olddata=np.column_stack((q,*self.r,self.law))
        self.q=[a.solve(later)[0] for a in self.games]
        self.all=np.column_stack((self.olddata,*self.q))
        self.cut=np.cumsum([self.olddata.shape[1],later.shape[1]])

    def transfer(self,f,size):
        # Shared linear operator. Each column uses only its own labels.
        g=self.old
        train=self.train[:size]
        fit=reader(g,f,train,self.all)
        pred=predict(g,f,fit)
        obs,*new=np.split(pred,self.cut,axis=1)
        true=self.olddata[:,:JUDGES]
        estimate=obs[:,:JUDGES]
        pol=argbest(estimate,g.offset)
        regret,mse=measure(true,estimate,pol,g.offset,self.w)
        def contrasts(x):
            return np.split(x[self.i]-x[self.j],self.index,axis=1)
        scores=[fraction(a,b,self.v)
                for a,b in zip(contrasts(self.olddata),contrasts(obs))]
        scores=scores[:3]+[-regret.mean(),-mse.mean(),scores[3]]
        result=[collapse(a.evaluate(self.later,argbest(z,a.offset),self.test))
                for a,z in zip(self.games,new)]
        return np.array(scores),np.array(result)

    def rivals(self,size):
        train=self.train[:size]
        settings=[]
        for g,q in zip(self.games,self.q):
            x=[self.olddata[:,:JUDGES],self.r[0],self.law]
            labels=[pooled(g,y,train,q) for y in x]+[specialized(g,train,q),q]
            play=[collapse(g.evaluate(self.later,argbest(p,g.offset),self.test))
                  for p in labels]
            v=g.solve(self.later,True)[1]
            play.append(collapse(g.weights(self.test)@v))
            settings.append(play)
        return np.transpose(np.array(settings),(1,0,2))
