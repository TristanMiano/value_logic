"""P7-C014. Reopening an earlier question. Run python consult.py DEST [jobs].
No learning on the deployment cases. Column 0 is left, 1 is right.
"""
from concurrent.futures import ProcessPoolExecutor
from pathlib import Path
import sys
import numpy as np
from scipy.stats import t
import torch
import echo
import trial

ROOT = 140104
W = 32
D = 128
COST = .035
R = .85
STAGES = [128,2048]
PART = [(8,48),(1,8),(32,8)]
QUEST = ['first','second','sum','linear','match','archive']
FIELDS = ['legacy','fallback',*QUEST,'y1','y2']
TRAIN = [4,16]
ROLES = ['heritage','variety']
CONFIG = ['advice','opposite','command','commandOpposite','archive']
M = 'gain frequency price advantage rawbase base accuracy expected changed correct wrong authority'.split()


def rng(*parts):
    return np.random.default_rng([ROOT,*parts])


def init(g):
    arr = []
    for fan,out in [(8,W),(W,W),(W,1)]:
        r = fan**(-.5) if out!=1 else 0.
        arr += [g.uniform(-r,r,(fan,out)),g.uniform(-r,r,(1,out))]
    return arr


def problem(d,k,j):
    g = rng(d,k,j)
    perm = g.permutation(256)
    pairs = perm[:2*k].reshape(k,2)
    old = g.integers(0,2,k)
    initial = np.zeros(256)
    initial[pairs[np.arange(k),old]] = 1.
    later = np.zeros(256)
    later[perm[:128]] = 1.
    stage1 = g.integers(0,256,(256,32))
    for i in [0,1]:
        stage1[:,8*i:8*(i+1)] = g.choice(pairs[:,i],size=(256,8))
    stage2 = g.integers(0,256,(2048,32))
    coins = g.integers(0,2,(2,k,6))
    # preserve the counterfactual response to the same customer shock
    y = np.bitwise_xor(old[:,None],(g.random((k,2))>R).astype(int))
    y[:,1] = 1-y[:,1]
    return pairs,old,initial,later,stage1,stage2,coins,y


def scores(net,pairs,old,later,coins,y):
    n,k = old.shape
    x = echo.X[torch.from_numpy(pairs.reshape(n,-1))]
    q,h,z = echo.apply(net,x)
    def v(a):
        return a.numpy().astype(float).reshape(n,k,2)
    Q = v(q)
    H = (h.numpy().astype(float)**2).sum(-1).reshape(n,k,2)
    Z = (z.numpy().astype(float)**2).sum(-1).reshape(n,k,2)
    # With a common small step and start .25, these contrasts have
    # the sign of the difference in post-tutorial bids. See return.md.
    X = echo.X.numpy().astype(float)
    sim = ((later@X)[:,None,None,:]*X[pairs]).sum(-1)
    out = np.stack([Q.clip(0.,1.),H,Z,H+Z,Q,sim],axis=-1)
    sign = np.sign(out[:,:,1]-out[:,:,0])
    decision = np.where(sign==0,coins,sign>0).astype(np.int8)
    return np.concatenate((old[:,:,None],decision,old[:,:,None],y),axis=-1).astype(np.int8)


def panel(job):
    district,k,first = job
    keys = range(first,first+8)
    data = [problem(district,k,j) for j in keys]
    pairs,old,initv,later,ix,jx,coins,y = map(np.stack,zip(*data))
    net = [torch.nn.Parameter(torch.tensor(np.stack(rows),dtype=torch.float32))
           for rows in zip(*(init(rng(district,k,j,1)) for j in keys))]
    echo.train(net,ix[:,None],initv[:,None],[],None)
    def probe(step,net):
        return scores(net,pairs,old,later,coins[:,STAGES.index(step)],y)
    got = echo.train(net,jx[:,None],later[:,None],STAGES,probe)
    assert got[0].shape==(8,k,len(FIELDS))
    return np.stack(got,axis=0)


def ask(data,config):
    # Include all five candidates, or only a true archive.
    if config=='archive':
        return data[:,:,[FIELDS.index('archive')]]
    q = data[:,:,[FIELDS.index(x) for x in ('first','second','sum','linear','match')]].copy()
    if config in ['opposite','commandOpposite']:
        q[:,:,:3] = 1-q[:,:,:3]
    return q


def pack(parts,buyer,stage,t):
    off = 16*buyer
    def flatten(z):
        return z.reshape(D,-1,len(FIELDS))
    train = flatten(parts[8][:,stage,off:off+t])
    test = {k:flatten(v[:,stage,(32 if k==8 else 0):]) for k,v in parts.items()}
    return train,test


def fit(data,kind,config):
    f = data[:,:,1]
    y = data[:,:,FIELDS.index('y1')+kind]
    q = ask(data,config)
    scores = (2*y-1)
    # chosen fallback output per bit, then order per (fallback,answer)
    bal = np.stack([(scores*(f==i)).sum(1) for i in [0,1]],axis=1)
    base = np.where(bal==0,np.arange(2),bal>0).astype(int)
    ids = np.arange(len(f))
    baseout = base[ids[:,None],f]
    basewins = (baseout==y).mean(1)
    if config.startswith('command'):
        rules = np.broadcast_to(np.array([0,1,0,1]),(len(f),q.shape[-1],4))
    else:
        stat = np.stack([(scores[:,:,None]*(2*f[:,:,None]+q==i)).sum(1)
                         for i in range(4)],axis=-1)
        rules = np.where(stat==0,np.repeat(base,2,axis=1)[:,None,:],stat>0).astype(int)
    acts = np.take_along_axis(rules,(2*f[:,:,None]+q).transpose(0,2,1),axis=2)
    vote = (acts==y[:,None,:]).mean(2)
    best = vote.argmax(1)
    return base,rules[ids,best],best,vote[ids,best]-basewins


def check(model,test,kind,config,cost=COST,reliability=R,free=False):
    base,rules,best,price = model
    f = test[:,:,1]
    cases = np.arange(len(f))
    y = test[:,:,0]^kind
    q = ask(test,config)[cases,:,best]
    leaves = (price>cost) if not free else np.ones(len(f),bool)
    old = base[cases[:,None],f]
    given = rules[cases[:,None],2*f+q]
    out = np.where(leaves[:,None],given,old)
    value = lambda z:1-reliability+(2*reliability-1)*(z==y).mean(1)
    diff = value(given)-value(old)
    u = value(out)-cost*leaves
    changed = out!=old
    row = [u-value(old),leaves,price,diff,value(f),value(old),
           (out==y).mean(1),u,changed.mean(1),(changed&(out==y)).mean(1),
           (changed&(out!=y)).mean(1),(out==q).mean(1)]
    return np.stack(row,axis=1),out


def compare(parts):
    out = {}
    menus = {}
    tests = {}
    for s in range(2):
        for buyer in range(2):
            for t0 in TRAIN:
                train,test = pack(parts,buyer,s,t0)
                for config in CONFIG:
                    model = fit(train,buyer,config)
                    menus[s,buyer,t0,config] = model
                    for k,data in test.items():
                        tests[s,k] = data
                        out[s,buyer,t0,config,k] = check(model,data,buyer,config)
    return out,menus,tests


def forecasts(out,menus,tests):
    def x(col,role=None,s=1,k=8,config='advice'):
        z = [out[s,i,16,config,k][0][:,M.index(col)] for i in [0,1]]
        return np.mean(z,axis=0) if role is None else z[role]
    def correct(name,s=1):
        test = tests[s,8]
        return (test[:,:,0]==test[:,:,FIELDS.index(name)]).mean(1)
    g = x('gain')
    return [
        ('fallback',correct('fallback'),.5,.056),
        ('first',correct('first'),.55,None),
        ('second',correct('second'),.56,None),
        ('joint',correct('sum'),.60,None),
        ('buy',x('frequency'),.55,None),
        ('gain',g,.007,None),
        ('both',((x('gain',0)>0)&(x('gain',1)>0)).astype(float),.20,None),
        ('order',x('gain',0,config='command')-x('gain',1,config='command'),.015,None),
        ('recode',g-x('gain',config='opposite'),0.,.008),
        ('age',correct('fallback',0)-correct('fallback'),.07,None),
        ('load',x('gain',k=1)-x('gain',k=32),.012,None),
        ('archive',x('gain',config='archive')-g,.12,None)]
def write(dest,parts):
    out,menus,tests = compare(parts)
    rows = []
    for (s,r,t0,c,k),(data,actions) in out.items():
        rows.append([STAGES[s],ROLES[r],t0,c,k,*data.mean(0)])
    trial.write(dest/'mean.csv',['step','role','nets','rights','pairs',*M],rows)
    rows = []
    for (s,k),data in tests.items():
        fields = ['fallback',*QUEST]
        z = [data[:,:,FIELDS.index(x)] for x in fields]
        rows.append([STAGES[s],k,*[(x==data[:,:,0]).mean() for x in z]])
    trial.write(dest/'raw.csv',['step','pairs',*fields],rows)
    rows = []
    for (s,r,t0,c),(base,rule,best,price) in menus.items():
        bought = price>COST
        cat = best if c!='archive' else np.full(D,5)
        for q,name in enumerate(QUEST):
            rows.append([STAGES[s],ROLES[r],t0,c,name,int((cat==q).sum()),
                         int(((cat==q)&bought).sum())])
    trial.write(dest/'votes.csv','step role nets rights method pick buy'.split(),rows)
    rows = []
    for s in range(2):
        for t0 in TRAIN:
            for c in CONFIG:
                both = [(menus[s,i,t0,c][2],menus[s,i,t0,c][3]>COST,
                         *out[s,i,t0,c,8]) for i in [0,1]]
                (a,b,x,u),(j,k,y,v) = both
                take = b&k
                rows.append([STAGES[s],t0,c,take.sum(),(take&(a==j)).sum(),
                            (take&(x[:,0]>0)&(y[:,0]>0)).sum(),(u!=v).mean()])
    trial.write(dest/'agreement.csv',
                'step nets rights both same_question both_gain contrary_orders'.split(),rows)
    tests = forecasts(out,menus,tests)
    rows = []
    for name,y,b,tol in tests:
        mu = y.mean()
        span = t.isf(.025/len(tests),D-1)*y.std(ddof=1)/np.sqrt(D)
        ok = mu-span>b if tol is None else abs(mu-b)+span<tol
        rows.append([name,mu,mu-span,mu+span,b,tol,int(ok)])
        print(name,*[round(v,5) for v in [mu,mu-span,mu+span]],int(ok))
    trial.write(dest/'tests.csv','name mean lower upper margin tolerance pass'.split(),rows)
    trial.write(dest/'units.csv',['district']+[name for name,*_ in tests],
                [[i,*[y[i] for _,y,_,_ in tests]] for i in range(D)])


def play(pool,k,m):
    jobs = [(d,k,j) for d in range(D) for j in range(0,m,8)]
    out = np.stack(list(pool.map(panel,jobs)))
    return out.reshape(D,m//8,2,8,k,-1).transpose(0,2,1,3,4,5).reshape(D,2,m,k,-1)


def main(dest,n,cache):
    dest.mkdir(parents=True,exist_ok=True)
    with ProcessPoolExecutor(max_workers=n) as pool:
        data = {}
        for k,m in PART:
            data[k] = play(pool,k,m)
            if cache:
                np.save(Path(cache)/('market%d.npy'%k),data[k])
            print(k,data[k].shape,flush=True)
    write(dest,data)


if __name__=='__main__':
    main(Path(sys.argv[1]),int(sys.argv[2]),sys.argv[3] if len(sys.argv)>3 else None)
