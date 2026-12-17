"""Discover a direction to publish when clients pull in different directions.

Reversible customers, a single shared ranking, no named conjunctions.
Each search sees an independent rotation of the two anonymous judgments.
"""
import sys
from pathlib import Path
import numpy as np
from numba import njit
from broker import BASIS,TASKS,SCALE,rank_weights,arrange,marks,crown
from curriculum import unit,discover

TEACH = (0,1,4,5,6,7)
DIFFERENT = (2,3,8,9,10,11)
INDEPENDENT = [('flips','refusal'),('refusal','flips'),
               ('immediate','reach'),('reach','immediate'),
               ('own_options','margin'),('margin','own_options'),
               ('churn','corner'),('corner','churn')]
SCALE[14] = dict(victory=.029,margin=1.1,flips=1.95,corner=.085,own_options=1.30,
                 immediate=4.5,swing=43.,churn=.035,reach=2.70,refusal=1.35)
SCALE[8].update(refusal=1.15)
SCALE[12].update(refusal=1.2)
METHODS = ['two','three','six','linear','blind','signless','one','skew','small','large','mask']
VARIANTS = METHODS+['B','AplusB','gate','order','release','deletion','onlycross','reverse','trainTwoDelete']
FIELDS = ('score','public','private','plus','minus','pu','pv','agree','order')


def inputs(work,n,k,labels,limit=960):
    with np.load(work/'paired'/str(n)/str(k)/'menus.npz') as data:
        label = np.array([[BASIS.index(v) for v in pair] for pair in labels])
        scale = np.array([[SCALE[n][v] for v in pair] for pair in labels])
        # 2 teachers x tasks x rows x six moves x two forecast values.
        forecast = (data['bids'][:,:limit,:,label]/scale).transpose(0,3,1,2,4).copy()
        val = (data['pay'][:limit,:,label]/scale).transpose(2,0,1,3).copy()
        val -= val.mean(2,keepdims=True)
    assert np.max(abs(forecast.mean(3)))<1.e-6
    return forecast,val


def dictionary(x):
    a,b = x[...,0],x[...,1]
    # Orthonormal metric on symmetric matrices, including both cross entries.
    return np.stack([a,b,a*a,np.sqrt(2.)*a*b,b*b],axis=-1)


def translate(r):
    u,v = r[0]
    p,q = r[1]
    j = np.sqrt(2.)
    return np.array([[u,v,0,0,0],[p,q,0,0,0],[0,0,u*u,j*u*v,v*v],
                     [0,0,j*p*u,p*v+q*u,j*q*v],[0,0,p*p,j*p*q,q*q]])


def turn(rng):
    # Haar rotation including reflections. Coordinate labels independently lost.
    u,v = unit(rng.normal(size=2))
    return np.array([[u,v],[-v,u]])*np.array([1,rng.choice([-1,1])])


@njit(cache=True)
def evaluate(w,x,p):
    # p(i,r) is the mean benefit if move i has rank r. Costs of ranking
    # are not charged at this level.
    result = np.zeros(len(w))
    for m in range(len(w)):
        val = 0.
        score = np.zeros(6)
        for i in range(len(x)):
            for j in range(6):
                y = 0.
                for f in range(w.shape[1]):
                    y += w[m,f]*x[i,j,f]
                score[j] = y
            for j in range(6):
                r = 0
                for h in range(6):
                    if score[h]<score[j] or (score[h]==score[j] and h<j):
                        r += 1
                val += p[i,j,r]
        result[m] = val/len(x)
    return result


def receipts(price,m,share=.5):
    p,q = rank_weights(6,m)
    a,b = price[:,:,[0]],price[:,:,[1]]
    return (a+b)*(p+q)*share+(a-b)*(p-q)*(1.-share)


def course(work,n,k,who,labels,rng,method,rows=1536):
    forecast,price = inputs(work,n,k,labels)
    ids = np.arange(len(labels))
    if method=='one':
        ids = ids[:1]
    t = min(rows,960) if len(ids)==1 else rows
    if method=='small':
        t = 64
    if method=='large':
        t = 960*len(labels)
    # One task per game for the baseline up to 960, without repetition of pairs.
    seq = rng.permutation(960)
    order = np.repeat(rng.integers(len(ids),size=960),len(ids))
    # Each menu first, then a new goal pair on the same menu if needed.
    sel = np.tile(seq,len(ids))[:t]
    alt = (order[::len(ids)][sel]+np.arange(t)//960)%len(ids)
    used = ids[alt]
    data = forecast[who,used,sel]
    prices = price[used,sel].copy()
    r = turn(rng)
    z = dictionary(data@r)
    T = translate(r)
    np.testing.assert_allclose(z,dictionary(data)@T,atol=1.e-8)
    np.testing.assert_allclose(T.T@T,np.eye(5),atol=1.e-8)
    if method=='linear':
        z = z[:,:,:2]
    m = {'two':2,'three':3}.get(method,6)
    if method=='signless':
        prices[:,:,0] *= rng.choice([-1.,1.],size=(t,1))
    if method=='mask':
        prices = np.take_along_axis(prices,rng.random((t,6)).argsort(-1)[:,:,None],1)
    value = receipts(prices,m,.8 if method=='skew' else .5)
    return z,value,T


def fit(work,n,k,who,rep,method,pop=40,ages=18,rows=1536):
    rng = np.random.default_rng([70205,n,k,who,rep])
    labels = [TASKS[j] for j in TEACH]
    z,p,T = course(work,n,k,who,labels,rng,method,rows)
    def objective(w,data):
        return evaluate(w,*data[1:])
    a,hist = discover((np.empty((1,z.shape[-1])),np.ascontiguousarray(z),
                       np.ascontiguousarray(p)),rng,pop,ages,method=='blind',objective)
    v = T[:,:z.shape[-1]]@a
    history = np.stack([np.r_[T[:,:z.shape[-1]]@c,pay] for c,pay in hist])
    return v,history


def run(work,n,k):
    records,curves = [],[]
    for who in range(2):
        ws,moves=[],[]
        for method in METHODS:
            w,hist = fit(work,n,k,who,1,method)
            ws.append(w)
            moves.append(hist)
        records.append(ws)
        curves.append(moves)
    np.savez(work/'paired'/str(n)/str(k)/'compound.npz',records=records,curves=curves)


if __name__=='__main__':
    for job in sys.argv[2:]:
        n,k = divmod(int(job),1000)
        run(Path(sys.argv[1]),n,k)
