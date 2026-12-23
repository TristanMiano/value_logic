"""P7-C013. A buyer can purchase a correspondence, raw data or neither.
Codex (GPT-6). See plan.md and README.md for conditioning and units.
"""


import numpy as np
from identify import ask, grouped, hull, link, screen

SENSOR = .008
NAMES = ('prior','vote','center','rank','anon','fixed','ask','both','sample','extra','many','truth')
FEES = np.array([0.,0.,0.,0.,0.,2/3,1.,4/3,1.,np.inf,np.inf,np.inf])


def reports(rng, n, irregular, noise=SENSOR, step=2., general=False, extra=0, paired=False):
    """Generate log-weight changes in private slot order. Common slots 0/1.

    The hard pair produces the same three unordered lists and target
    comparisons under opposite changes in A:B. See README.md.
    """
    w = rng.integers(0,2,n)
    h = rng.uniform(-2.,-1.,n)
    v = rng.uniform(-2., 2.,n)
    delta = (rng.choice([-1.,1.],n) * rng.uniform(.55,1.,n)
             * np.asarray(irregular))
    z = np.column_stack((
        (.25-.5*w)*step, (-.25+.5*w)*step,
        h+w*step/2, h+step+delta+w*step/2, v-w*step/2))
    edits = np.zeros((n,3,5))
    # 0: B, U, A. 1: V, B, H.
    # Exactly three target cells change, one per row across the pair.
    edits[w==0,0,1] = step
    edits[w==0,1,2] = 2*step
    edits[w==0,2,0] = -step
    edits[w==1,0,3] = -2*step
    edits[w==1,1,1] = -step
    edits[w==1,2,4] = step
    if general:
        z[:, 2:] = rng.uniform(-2,2,(n,3))
        site = rng.random((n,5)).argsort(axis=1)[:,:3]
        edits = (np.eye(5)[site] * rng.choice([-1.,1.],(n,3,1))
                 * rng.uniform(.6, 4.,(n,3,1)))
    if extra:
        z = np.column_stack((z,rng.uniform(-2,2,(n,extra))))
        edits = np.pad(edits,((0,0),(0,0),(0,extra)))
    x = z[:,None,:] + edits + rng.uniform(-noise,noise,(n,3,5+extra))
    # Conditional price changes determine each row up to an unknown
    # additive constant. Removing the mean discards the choice of units.
    offset = x.mean(-1,keepdims=True)
    x -= offset
    if paired:
        # A fourth unrelated site, revised by nobody. The recipient
        # sees all four values in a newly scrambled order.
        fourth = rng.uniform(-2,2,(n,1,1)) + rng.uniform(-noise,noise,(n,3,1))
        extended = np.concatenate((x,fourth-offset),-1)
        extended -= extended.mean(-1,keepdims=True)
        extended[...,2:] = np.take_along_axis(
            extended[...,2:],rng.random((n,3,4)).argsort(axis=-1),axis=-1)
    reverse = rng.random(n) < .5
    x[reverse,:,:2] = x[reverse,:,1::-1]
    d = (z[:,0]-z[:,1]) * np.where(reverse,-1.,1.)
    x = np.take_along_axis(x,rng.random((n,3,1)).argsort(axis=1),axis=1)
    # The two shared targets have public names. Vary which of three
    # physical reference names plays each role independently of merit.
    physical = rng.random((n,1,3+extra)).argsort(axis=-1)
    x[...,2:] = np.take_along_axis(x[...,2:],physical,axis=-1)
    labels = np.broadcast_to(np.arange(5+extra), x.shape).copy()
    labels[...,2:] = 2 + rng.random((n,3,3+extra)).argsort(axis=-1)
    data = (np.take_along_axis(x,labels,axis=-1), labels, d)
    if paired:
        extended[reverse,:,:2] = extended[reverse,:,1::-1]
        extended = np.take_along_axis(extended,rng.random((n,3,1)).argsort(axis=1),axis=1)
        return (*data,extended)
    return data


def chart(x, labels, eps):
    """Plan for a fixed physical name. Adaptively buy one slot or any two."""
    lo, hi = hull(x,[3],eps)
    fixed = (labels[:,0] == 2).argmax(-1)
    fx = link(x,labels,fixed)
    ax = link(x,labels,ask(x))
    fl, fh = hull(fx,[1,2],eps)
    al, ah = hull(ax,[1,2],eps)
    full = np.take_along_axis(x, labels.argsort(-1), axis=-1)
    bl, bh = hull(full,[1,1,1],eps)
    vote = np.median(x[:,:,0]-x[:,:,1],axis=1)
    centered = np.median(x[:,:,0],axis=1)-np.median(x[:,:,1],axis=1)
    rank = grouped(np.concatenate((x[...,:2],np.sort(x[...,2:],axis=-1)),axis=-1))
    shifts = np.column_stack((np.zeros(len(x)),vote,centered,rank,
                             (lo+hi)/2,(fl+fh)/2,(al+ah)/2,(bl+bh)/2))
    widths = np.column_stack((hi-lo,fh-fl,ah-al,bh-bl))
    return shifts, widths


def forecast(rng, n, irregular, general=False):
    x, names, d, extra = reports(rng,n,irregular,general=general,paired=True)
    p = 1/(1+np.exp(-d))
    summaries = [chart(x[t:t+32],names[t:t+32],SENSOR) for t in range(0,n,32)]
    shifts, width = map(np.concatenate, zip(*summaries))
    q = 1/(1+np.exp(-shifts))
    # Fresh trials come at a price. The final column is a control only.
    a, b = screen(extra,SENSOR)
    assert ((a <= d+1e-9) & (d <= b+1e-9)).all()
    q = np.column_stack((q,rng.binomial(16,p)/16,1/(1+np.exp(-(a+b)/2)),
                         rng.binomial(256,p)/256,p))
    assert np.max(np.abs(shifts[:,4:]-d[:,None])-width/2) < 1e-8
    assert width[:,2].max() <= 40*SENSOR + 1e-8
    assert width[:,3].max() <= 8*SENSOR + 1e-8
    return q, width


if __name__ == '__main__':
    rng = np.random.default_rng(910272)
    for irregular, general in [(False,False), (True,False), (False,True)]:
        q, width = forecast(rng,512,irregular,general)
        print('pilot',irregular,general,width.mean(0), (width>.5).mean(0))
        print(dict(zip(NAMES,np.round(((q-q[:, -1:])**2).mean(0)/2,6).tolist())))
