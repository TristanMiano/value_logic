"""Market demand, orientation-free teaching and reconstruction from actions."""
from currents import *

SIGNALS=('one','bit','mean','vote','design','design_bit')
TOOLS=('ridge1','ridge10','ridge100','ridge1000','independent','pursuit',
       'standardize','adjacent','known_pool')
SIZES=(32,64,128,256)


def cosine(p,q):
    return np.sum(p*q,axis=-1)/(np.linalg.norm(p,axis=-1)*np.linalg.norm(q,axis=-1)).clip(min=1.e-18)


def evaluate(d):
    a,b,x,c=read(d)
    with np.load(d/'invent.npz') as f:
        o=f['pred']
        w=f['w']
        metrics=f['metrics']
    q=x[:256]
    winner=o[:,0,0,:256].astype(float)
    obs=np.stack([fit(q,u[:,None],.1) for u in winner])
    acts=np.stack([fit(q,np.sign(u)[:,None],.1) for u in winner])
    w=np.concatenate([w,obs[:,None],acts[:,None]],1)
    assert w.shape==(2,len(CONTEST),len(a))
    top=np.argsort(-abs(w),axis=2)[:,:,:4]
    h=(a[top]!=0).mean(-1)
    g=(b[top]!=0).mean(-1)
    output=w@x.T
    # A new learner receives only one teaching contrast and estimates
    # an orientation from 128 labels in each previously unseen job.
    orient=np.sign(output[:,:,:128]@c[:128])
    pay=.5*(np.sign(output[:,:,1024:])@c[1024:])/2048
    revenue=(orient*pay).reshape(2,len(CONTEST),9,12).mean(-1)
    # Two inventions may be equally educational but orient their client
    # differently, even after estimating the sign from the same cases.
    direction=np.sign(orient[0]*orient[1]).reshape(len(CONTEST),9,12)
    direction=direction[:,:8].mean((1,2))
    match=(np.sign(output[0,:,1024:])*np.sign(output[1,:,1024:])).mean(-1)
    common=.5+.5*match*direction
    choices=abs(cosine(output[0,:,1024:],output[1,:,1024:]))
    overlap=(top[0,:,:,None]==top[1,:,None,:]).any(-1).mean(-1)
    spent=revenue[:,:,:8].mean(-1)
    # The signed angle is an algebraic convention. Only absolute alignment
    # is meaningful here. Evaluate customer demand in actual units as well.
    first=slice(None,8)
    individual=(orient*pay)[:,:,:96]
    angle=abs((w@a)).mean(0)
    share=individual.mean((0,2))
    success=((individual>0)+.5*(individual==0)).mean((0,2))
    wins=(share[None]-spent).mean(0)
    assert abs(wins).max()<1.e-12
    frame=np.stack([h.mean(0),(h==1).mean(0),g.mean(0),(g==1).mean(0),
                    angle,abs(w@b).mean(0),success,(output[:,:,1024:]==0).mean((0,2)),
                    common,abs(cosine(w[0],w[1])),overlap,share,
                    .5*abs(pay[:,:,:96]).mean((0,2))*2,choices,
                    (individual>individual[:,16:17]).mean((0,2))],1)
    assert np.isfinite(frame).all()
    return frame,revenue.mean(0),metrics


def reconstruct(x,y,n):
    # All methods see the same offers. Four locations are sought out
    # of every cell unless the interior prior is supplied explicitly.
    b=x.T@y
    h=x.T@x
    rows=[np.linalg.solve(h+a*np.eye(len(h)),b) for a in (1.,10.,100.,1000.)]
    rows.append(b)
    sd=np.sqrt(np.diag(h))[:,None].clip(min=.01)
    # Orthogonal matching pursuit with a small ridge correction.
    chosen=np.zeros_like(b)
    for j,col in enumerate(y.T):
        support=[]
        rem=col
        for _ in range(4):
            score=abs(x.T@rem)/sd[:,0]
            score[support]=-1.
            t=score.argmax()
            support.append(t)
            w=x[:,support]
            rem=col-w@np.linalg.solve(w.T@w+np.eye(len(support)),w.T@col)
        chosen[support,j]=1.
    rows.extend([chosen,b/sd])
    # A large difference in location ownership may dominate the decision.
    # Vote for each move or flip in proportion to the contrast it predicts.
    rows.append(np.sign(x).T@y)
    inner=np.arange(n*n).reshape(n,n)[1:-1,1:-1].ravel()
    mid=[(n//2+j)*n+n//2+i for i in (-1,0) for j in (-1,0)]
    rows.append(b*np.isin(np.arange(n*n),np.setdiff1d(inner,mid))[:,None])
    return np.argsort(-abs(np.stack(rows).transpose(0,2,1)),axis=2,kind='stable')[:,:,:4]


def elicit(d,n):
    a,b,x,c=read(d)
    with np.load(d/'invent.npz') as f:
        o=f['pred'].astype(float)
    one=o[:,0,0,:256]
    designed=o[:,0,5,:256]
    y=np.stack([one,np.sign(one),o[:,:,0,:256].mean(1),np.sign(o[:,:,0,:256]).mean(1),
                designed,np.sign(designed)],0)
    y=y.reshape(-1,256).T
    output=[]
    for count in SIZES:
        picks=reconstruct(x[:count],y[:count],n)
        v=(a[picks]>0).mean(-1).reshape(len(TOOLS),len(SIGNALS),2)
        output.append(np.stack([v.mean(-1),(v==1).mean(-1)],-1))
    return np.stack(output)


def load(work,n,keys):
    rows=[]
    for k in keys:
        d=work/'rebuild'/str(n)/str(k)
        rows.append((*evaluate(d),elicit(d,n)))
    return [np.stack(col) for col in zip(*rows)]


if __name__=='__main__':
    work=Path(sys.argv[1])
    for n in (8,12):
        v,g,m,e=load(work,n,range(1,5))
        print(n,np.round(v.mean(0)[:,[0,1,4,8,9,11]],4))
        print(np.round(m.mean(0)[2,:,1,:,:4],5))
        print(np.round(e.mean(0)[2,:,:,0],3))
