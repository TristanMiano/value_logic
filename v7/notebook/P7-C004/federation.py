"""The influence of a second constituency on which lessons deserve to survive."""
from currents import *
from itertools import product

PROPORTION=(0.,.10,.25,.40,.45,.49,.5,.51,.55,.60,.75,.90,1.)
SEATS=(1,2,4,8,16)
SIGNS=('interest','span','ideal','adjusted','pole','observed','gap','fit','price',
       'bound','share','anchor','primary','secondary','overlap')
BENEFIT=('ours','theirs','balanced','least','political','vote','shared',
         'disputed','both','excess','earn','second','tie','veto','alone')
TIES=('mass','agree','agreement','isolation','earned','weighted','contribution',
      'responsible','pass','total')
COST=.0005


def lift(a,b):
    # Nonnegative singular values in comparison of directions or spans.
    qa=np.linalg.qr(a,mode='reduced')[0]
    qb=np.linalg.qr(b,mode='reduced')[0]
    return ((qa.T@qb)**2).sum()/a.shape[1]


def matrix(d,i):
    with np.load(d/f'community{i}.npz') as f:
        x=contrasts(f['y'])
        prizes=[f[j].astype(float)[:,:96] for j in ('cash','alt')]
    gram=x.T@x
    k=gram+.10*np.trace(gram)/len(gram)*np.eye(len(gram))
    l=np.linalg.cholesky(k)
    def outer(u):
        h=np.linalg.solve(l,x.T@u)
        m=h@h.T
        return m/np.trace(m)
    return l,*[outer(v) for v in prizes]


def bench(p,a,b,r):
    x=p*a
    y=(1-p)*b
    gap=np.sqrt((x-y)**2+4*x*y*r*r)
    assert gap>1.e-10
    return .5*(1+(x-y+2*y*r*r)/gap),gap


def bases(d,i,first,second):
    l,m0,m1=matrix(d,i)
    s0,a=np.linalg.eigh(m0)
    s1,b=np.linalg.eigh(m1)
    x,y=s0[-1],s1[-1]
    u,v=a[:,-1],b[:,-1]
    rho=abs(u@v)
    pre=np.stack([np.linalg.solve(l.T,q) for q in (u,v)]).T
    records=[]
    vectors=[]
    for p in PROPORTION:
        f,z=np.linalg.eigh(p*m0+(1-p)*m1)
        w=np.linalg.solve(l.T,z[:,-max(SEATS):][:,::-1])
        vectors.append(w)
        # Forecast from the separate extremes. Equal-strength poles or
        # include their fitted strengths. Neither uses the joint eigensystem.
        forecast,gap=bench(p,1.,1.,rho)
        adjusted,corrected=bench(p,x,y,rho)
        h=(z[:,-1]@u)**2
        t=w[:,0]/np.linalg.norm(w[:,0])
        records.append([h,lift(w[:,:2],pre),forecast,adjusted,rho,f[-1],f[-1]-f[-2],
                        gap,corrected,f[-2],abs(t@first),abs(t@second),x,y,first@second])
    return np.stack(records),np.stack(vectors),pre


def solve(x,c,w,rank):
    z=x@w[:,:rank]
    # New clients learn independently on their own boards from 128 labels.
    # No access to ordered pricing power, regime ID or feature names.
    b=np.linalg.pinv(z[:128],rcond=1.e-8)@c[:128]
    q=z[1024:]@b
    pm=np.sign(q)
    extra=.5*(pm*c[1024:]).mean(0)
    return extra,pm


def split_pay(x,a,c,m,pref):
    values=[]
    for subset in ((x[1024:]@a)==0,(x[1024:]@a)!=0):
        match=.5+.5*m[0]*m[1]
        mean=.5*m.mean(0)*c[1024:]
        likes=np.abs(c[1024:])
        cost=(1.-match)*likes
        def total(q):
            return q[subset].sum()/q.sum()
        values.append([subset.mean(),match[subset].mean(),total(1.-match),
                       1.-cost[subset].sum()/likes[subset].sum(),
                       mean[subset].mean(),total(cost),mean[subset].sum()/mean.size,
                       total(likes),pref,mean.mean()])
    return values


def study(d):
    a,b,x,old=read(d)
    with np.load(d/'counterpart.npz') as f:
        new=f['cash'].astype(float)
    cash=np.stack([old[:,:96],new[:,:96]])
    data=[bases(d,i,a,b) for i in (0,1)]
    record,w,pre=[np.stack(s) for s in zip(*data)]
    income=[]
    ties=[]
    choice=[]
    for j,p in enumerate(PROPORTION):
        paid=[]
        for seats in SEATS:
            # Treat both parties as price takers and charge each the same
            # proportional share of the cost of a second lesson.
            score=np.empty((2,2,96))
            agree=[]
            for group in range(2):
                targets=[]
                for i in range(2):
                    r,v=solve(x,cash[group],w[i,j],seats)
                    score[i,group]=r
                    targets.append(v)
                z=np.stack(targets)
                agree.append(.5+.5*(z[0]*z[1]).mean())
                if group==0 and p==1.:
                    ties.append(split_pay(x,a,cash[group],z,seats))
            pay=score.mean(-1)
            if seats==1:
                base=pay
                initial=score
            ex=pay-base
            profitable=ex>COST
            delta=score-initial
            vote=(delta>COST).mean(-1)
            trade=ex.mean(1)-COST
            both=profitable.all(1)
            # Without transfer, both constituencies must gain. With
            # transferable payments and equal population, total suffices.
            paid.append([*pay.mean(0),pay.mean(),pay.min(1).mean(),(pay@[p,1-p]).mean(),
                         vote.mean(),(vote>.5).all(1).mean(),np.logical_xor(*profitable.T).mean(),
                         both.mean(),np.maximum(0.,trade).mean(),trade.mean(),(trade>0).mean(),
                         np.mean(agree),np.mean((trade>0)&~both),ex.min(1).mean()])
        income.append(paid)
        choice.append([lift(w[0,j,:,:h],w[1,j,:,:h]) for h in SEATS])
    # Strong rivals if each group can hire a dedicated school, or teach
    # separately then send both lessons in a common format.
    alone=[]
    for i in range(2):
        for g in range(2):
            def earn(mat):
                return solve(x,cash[g],mat,mat.shape[-1])[0].mean()
            t=pre[i]
            alone.append([earn(t[:,g:g+1]),earn(t),earn(t[:,1-g:2-g])])
    return (record.mean(0),np.array(income),np.array(choice),np.array(ties),
            np.array(alone).mean(0),record,w)


if __name__=='__main__':
    for v in map(int,sys.argv[2:]):
        n,k=divmod(v,1000)
        d=Path(sys.argv[1])/'rebuild'/str(n)/str(k)
        sig,revenue,cross,ties,alone,h,w=study(d)
        np.savez(d/'seats.npz',signal=sig,benefits=revenue,cross=cross,ties=ties,
                 alone=alone,indicators=h,directions=w)
        print(v,flush=True)
