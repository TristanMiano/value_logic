"""Exact evaluation of learned features for one game and block. No tuning."""
import numpy as np
from numba import njit
from models import fitnet, fresh, reader, predict, argbest
from prizes import teachers, students, basis, interact, NAMES, EXAM, unit

CONTROLS=("move","raw","untrained","designed","legal")
DIAG=("alignment","outcome","own","participation","pair","pair.cell",
      "pair.local","pair.public","factual_mse","fit_mse","step","structural")


def features(g,block):
    # No terminal labels. Include move affordances in the designed control.
    init=fresh([g.raw.shape[1],64],block)[0].astype(float)
    base=np.maximum(g.raw@init[:-1]+init[-1],0)
    return [np.empty((g.n,0)),g.raw,base,
            np.column_stack((g.raw,interact(g,g.X),g.M0,g.legal)),g.legal*1.]


def pairs(g,test,block):
    rng=np.random.default_rng([53124,NAMES.index(g.name),block])
    ids=test[g.num[test]>=2]
    s=rng.choice(ids,1024,p=g.weights(ids)[ids])
    a=rng.integers(g.num[s])
    b=rng.integers(g.num[s]-1)
    b+=(b>=a)
    return g.offset[s]+a,g.offset[s]+b


def diff(q,pair):
    return q[pair[0]]-q[pair[1]]


def alignment(c,d):
    return np.sum((c.T@d)**2,axis=0)/np.maximum(1.e-20,np.sum(d*d,axis=0)*np.sum(c*c))


def projection(true,approx):
    den=np.linalg.norm(approx,axis=1)
    v=np.divide(np.sum(true*approx,axis=1),den,out=np.zeros(len(den)),where=den>1e-11)
    return np.sum(v)/np.sum(np.linalg.norm(true,axis=1))


def dimension(x):
    centered=x-x.mean(axis=0)
    cov=centered.T@centered
    return np.trace(cov)**2/max(np.sum(cov*cov),1.e-20)


@njit
def measure(truth,pred,policy,offset,weights):
    # State rather than legal row weighted first-move loss and squared error.
    regret=np.zeros(truth.shape[1])
    mse=regret.copy()
    for s,w in enumerate(weights):
        if w>0:
            a,b=offset[s],offset[s+1]
            for j in range(len(regret)):
                top=truth[a,j]
                e=0.
                for i in range(a,b):
                    top=max(top,truth[i,j])
                    e+=(truth[i,j]-pred[i,j])**2
                regret[j]+=w*(top-truth[policy[s,j],j])
                mse[j]+=w*e/(b-a)
    return regret,mse


class Exam:
    def __init__(self,g,block,k=24,rewards=None):
        self.g=g
        self.block=block
        self.train,self.test=g.parts(block)
        self.test_w=g.weights(self.test)
        self.pair=pairs(g,self.test,block)
        self.pay=students(g,block,k) if rewards is None else rewards
        self.q,v=g.solve(self.pay)
        self.best=(self.test_w*g.side)@v
        _,v=g.solve(self.pay,True)
        self.random=(self.test_w*g.side)@v
        facts=basis(g)
        self.psi=np.column_stack([a/np.sqrt(3*a.shape[1]) for a in facts])
        self.cut=np.cumsum([a.shape[1] for a in facts])[:-1]
        self.fa=g.solve(self.psi,True)[0]
        self.d=diff(self.fa,self.pair)

    def run(self,Z,n=128,penalty=.01):
        g=self.g
        fit=reader(g,Z,self.train[:n],self.q,penalty)
        pred=predict(g,Z,fit)
        policy=argbest(pred,g.offset)
        cash=g.evaluate(self.pay,policy,self.test)
        regret,mse=measure(self.q,pred,policy,g.offset,self.test_w)
        assert np.max(cash-self.best)<1.e-9 and np.isfinite(cash).all()
        return cash,regret,mse

    def forecast(self,Z,n=128,penalty=.01):
        g=self.g
        fit=reader(g,Z,self.train[:n],self.fa,penalty)
        approx=diff(predict(g,Z,fit),self.pair)
        local=[projection(t,h) for t,h in zip(np.split(self.d,self.cut,axis=1),
                                             np.split(approx,self.cut,axis=1))]
        return (dimension(Z[self.test]),projection(self.d,approx),*local,
                np.sum((self.d-approx)**2)/np.sum(self.d**2))


def diagnostic(exam,t,q):
    # Uses only rules and exact teacher labels (no exam goals).
    g=exam.g
    d=diff(q,exam.pair)
    margin=alignment(exam.d,d)
    result=(unit(g.W)@unit(t)/g.e)**2
    clock=np.array([g.spec.step(s) for s in g.end],float)
    if clock.std()>1e-10:
        length=(unit(clock)@unit(t)/g.e)**2
    else:
        length=np.zeros(t.shape[1])
    # Fraction of standardized payout variance projected onto the subspace
    # of the prespecified metadata. A descriptive check, not adjusted R2.
    u,s,_=np.linalg.svd(basis(g)[-1],full_matrices=False)
    public=np.sum((u[:,s>1e-8].T@unit(t))**2,axis=0)/g.e
    _,v=g.solve(t,True)
    rnd=(exam.test_w*g.side)@v
    val=g.evaluate(t,argbest(q,g.offset),exam.test)
    return np.column_stack([margin,result,length,public,rnd,val])


def suite(g,block,steps=640,chunk=16,progress=None):
    exam=Exam(g,block)
    data=teachers(g)[0]
    target=g.solve(data)[0]
    train=exam.train
    diag=diagnostic(exam,data,target)
    all_info=[]
    scores=[]
    foresight=[]
    for x in features(g,block):
        scores.append(exam.run(x))
        foresight.append(exam.forecast(x))
    for ix,F,_,q,_params in fitnet(g.raw,g.scatter(target),g.legal,train,block,
                                    steps=steps,chunk=chunk):
        pred=q.transpose(1,2,0)[g.legal]
        actions=argbest(pred,g.offset)
        cash=g.evaluate(data[:,ix],actions,exam.test)
        _,error=measure(target[:,ix],pred,actions,g.offset,exam.test_w)
        for j,x in enumerate(F):
            a,b,c,d,rnd,top=diag[ix][j]
            own=(cash[j]-rnd)/(top-rnd) if top-rnd>1e-12 else 0.
            info=(a,b,own,*exam.forecast(x),error[j],c,d)
            all_info.append(info)
            scores.append(exam.run(x))
        if progress:
            progress(ix.stop)
    info=np.array(all_info)
    assert info.shape==(128,len(DIAG)) and np.all(np.isfinite(info))
    play,first,mse=np.transpose(np.array(scores),(1,0,2))
    return dict(cash=play,first=first,mse=mse,best=exam.best,random=exam.random,
                ctl=np.array(foresight),diag=info,base=diag,
                fold=np.array([len(train),len(exam.test)]))
