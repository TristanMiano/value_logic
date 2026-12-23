"""Whose training convention will be worth transmitting?"""
import sys
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'memory'))
from probe import *
from concurrent.futures import ProcessPoolExecutor
HERE2=Path(__file__).resolve().parent
OLD2=HERE2.parent/'memory'/'tables'/'weights.npz'
CODES=[-3,0,3]
LEVEL=np.arange(-20,21)/20.
SCALE=1e6


def report_features(g,fit):
    clf,mean,sd=fit
    m=shift(g,0.)
    rr,pp=np.meshgrid(np.linspace(.03,.22,9),np.linspace(.25,.75,15))
    v=functions(m.reshape(-1,52),field(rr.ravel(),pp.ravel()))
    x=(v-v.mean(axis=1)[:,None])/v.std(axis=1)[:,None]
    source=np.repeat(np.arange(32)//2,g.shape[1])
    y=(x-mean[source])/sd[source]
    return (2.*clf['score'].predict(y)-1.).reshape(g.shape[:2])


def response(n=65536,key=710299):
    """Expected income changes over fixed loans for policies using the report at each strength."""
    x=tasks(key,n)
    G=[]
    C=[]
    for l,b in TYPES:
        d=diff(formula(x,l,b,0.))
        j=diff(formula(x,l,b,1.))-d
        h=(abs(d)[None,:]<abs(LEVEL)[:,None]*abs(j)[None,:])
        G.append(.5*SCALE*np.mean(abs(j)[None,:]*h,1)*np.sign(LEVEL))
        C.append(.5*SCALE*np.mean(abs(d)[None,:]*h,1))
    return np.repeat(np.array(G),2,axis=0),np.repeat(np.array(C),2,axis=0)


def record_cost(w,x):
    orig=diff(behavior(x,CASH,w))
    neut=diff(behavior(x,CASH,shift(w,0.)))
    return orig,neut


def old_cost(args):
    k,g,n=args
    x=tasks(int(k),n)
    old=branches(x)
    middle=.5*(old+old[np.arange(32)^1])
    current=np.empty((len(g),32,2))
    for i,items in enumerate(g):
        for j,w in enumerate(items):
            h,t=record_cost(w,x)
            current[i,j]=[gain(old[j],h).mean(),gain(middle[j],t).mean()]
    return current*SCALE


def cost(keys,g,n=1024):
    with ProcessPoolExecutor(8) as p:
        args=[(k,g[:,:,i],n) for i,k in enumerate(keys)]
        v=np.stack(list(p.map(old_cost,args,chunksize=4)))
    return v.transpose(1,2,0,3)


def panel(g,n=1024,key=30451):
    # g has axes 'measurement choice', 32 histories, keys, parameters.
    models=models_for()
    sign=np.array([report_features(w,models) for w in g])
    truth=(np.arange(32)%2)*2-1
    bit=np.array([signs(w) for w in g])
    keys=np.arange(g.shape[2])+key
    now=cost(keys,g,n=n)
    return sign*truth[None,:,None],bit*truth[None,:,None],now


def signs(G):
    return np.asarray([[sign(w) for w in line] for line in G])


def average(corr,memo,now,pay):
    r,c=pay
    gain_curve=(corr.mean(-1)[:,:,None]*r-c).mean(1)
    g=now.mean((1,2))
    paid=(memo.mean(-1)*r[:,-1]-c[:,-1]).mean(1)
    print('loss today, loss neutral, signed recommendation, bit value')
    print(np.round(np.column_stack((g,corr.mean((1,2)),paid)),3))
    print('gain for following opinion at various strengths')
    print(pd.DataFrame(gain_curve[:,::2].T,index=LEVEL[::2],columns=CODES).round(1))
    print('evaluation at three histories before reservation price')
    print(np.max(gain_curve,axis=1)-g.sum(1))


if __name__=='__main__':
    out=Path(sys.argv[1])
    g=np.load(OLD2)['raw']
    g=np.array([to_old(g[A.index(a)],a) for a in CODES])
    assess=panel(g,n=1024)
    np.savez_compressed(out,signal=assess[0],bit=assess[1],current=assess[2])
    average(*assess,response())
