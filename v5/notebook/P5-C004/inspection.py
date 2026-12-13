"""Frozen instructions between releases. A sampled count represents actual jobs."""
import numpy as np
from pathlib import Path

PIECES = 32
SIZE = 2048
STAGE = 14
START = 31
END = 44
B = .25
CUT = .00505
DATES = (18,40)
W0 = np.array([9/10,1/10])
W1 = np.array([2/3,1/3])
POOL = (W0+W1)/2
LABELS = ('9:1','2:1','pooled','fair','own','no extra','targeted','independent')
GRADES = ('raw','adjusted','oracle','accuracy 18','accuracy 40',
          'probability MAE 18','probability MAE 40','opening','coincide',
          'jointly useful','own gain on opened branch')
FILE = Path(__file__).with_name('inspection.npz')


def share(x,w):
    root = np.sqrt(x*(1-x)*w)
    s = x.sum(1)
    y0 = (1+B)*s*root[:,0]/root.sum(1)
    return ((y0-x[:,0])/(B*s)).clip(0,1)


def rates(x,method):
    if method == 'none':
        return x
    if method == 'own':
        return (1+B)*x
    u = np.full(len(x),.5) if method=='fair' else share(x,method[0])
    return x+B*x.sum(1,keepdims=True)*np.column_stack([u,1-u])


def f(x, w):
    return (.5*w*x*(1-x)/rates(x,(w,))).sum(1)


def gap(x):
    return f(x,POOL)-.5*(f(x,W0)+f(x,W1))


def blank(p):
    return np.zeros((4,len(p),2),dtype=np.int64)


def prices(history):
    success,total,_,_ = history
    return np.clip((success+.5)/(total+1),.02,.48)


def jobs(p,n,record,method,rng):
    """Information used by the rule is x=prices(record), not p."""
    x = prices(record)
    uses = rng.binomial(n,.5,size=len(p))
    checked = rng.binomial(np.column_stack([uses,n-uses]), 2*x)
    success,total,checks,requests = record
    checks += checked
    count = checked.copy()
    if method != 'none':
        if method=='own':
            records = checked
        else:
            u = .5 if method=='fair' else share(x,method[0])
            north = rng.binomial(checked.sum(1),u)
            records = np.column_stack([north,checked.sum(1)-north])
        requests += records
        count += rng.binomial(records,B)
    # Neither generated outcome stream influences this period's questions.
    total += count
    success += rng.binomial(count,p)


def observer(p,n,record):
    """Public-count predictor. p is passed only to grade its probability error."""
    x = np.clip(record[2]/n,.04,.46)
    l,r = share(x,W0),share(x,W1)
    z = record[3][:,0]/np.maximum(record[3].sum(1),1)
    ans = (.5+.5*np.sign(abs(l-z)-abs(r-z)))
    ans[abs(l-r)<1.e-4] = .5
    return ans, abs(x-p).mean(1)


def test(p,h0,method,w,rng):
    y = rates(p,method)
    h = h0.copy()
    count = len(p)
    score = np.zeros((count,len(GRADES)))
    score[:,2] = (.5*w*p*(1-p)/y).sum(1)
    score[:,3:5] = .5
    for j in range(STAGE,END):
        n = 1<<j
        if j in DATES:
            t = DATES.index(j)
            guess,err = observer(p,n,h)
            if w is W0:
                score[:,3+t] = 1-guess
            elif w is W1:
                score[:,3+t] = guess
            score[:,5+t] = err
        if j>=START:
            bill = n*(prices(h)-p)**2
            hits,amount = h[:2]-h0[:2]
            mart = ((hits-p*amount)**2-p*(1-p)*amount)/(n*y*y)
            score[:,0] += (.5*w*bill).sum(1)/(END-START)
            score[:,1] += (.5*w*(bill-mart)).sum(1)/(END-START)
        jobs(p,n,h,method,rng)
    assert (h[0]<=h[1]).all() and (h[1]>=h[2]).all()
    if method!='none':
        assert (h[2].sum(1)==h[3].sum(1)).all()
    assert h[2].sum(1).max() <= 1<<END
    assert np.isfinite(score).all()
    return score


def run(b):
    seed = np.random.SeedSequence([7871293,b])
    rng = np.random.default_rng(seed.spawn(1)[0])
    p = rng.uniform(.04,.46,(SIZE,2))
    h = blank(p)
    jobs(p,1,h,(POOL,),rng)
    for j in range(STAGE):
        jobs(p,1<<j,h,(POOL,),rng)
    permit = gap(prices(h))>CUT
    same = abs(share(p,W0)-share(p,W1))<1e-11
    none = (.5*POOL*(1-p)).sum(1)
    useful = np.logical_and(same,none>f(p,POOL)+1e-10)
    ins = [((W0,),W0),((W1,),W1),((POOL,),POOL),('fair',POOL),
           ('own',POOL),('none',POOL)]
    raw = [test(p,h,m,w,np.random.default_rng(s))
           for (m,w),s in zip(ins,seed.spawn(len(ins)))]
    chosen = []
    for open_case in (permit,rng.permutation(permit)):
        x = np.where(open_case[:,None],.5*(raw[0]+raw[1]),raw[2])
        x[:,7] = open_case
        x[:,10] = gap(p)*open_case
        chosen.append(x)
    a = np.stack(raw+chosen)
    a[:,:,8] = same
    a[:,:,9] = useful
    return a.mean(1)


if __name__ == '__main__':
    cases = np.stack([run(b) for b in range(PIECES)])
    np.savez_compressed(FILE,fees=cases,fields=GRADES,methods=LABELS,blocks=np.arange(PIECES))
