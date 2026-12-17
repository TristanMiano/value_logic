"""One prearranged ranking, two clients. Announce before any shortlist is known."""
import sys
from pathlib import Path
from itertools import combinations
import numpy as np
from scipy.optimize import linear_sum_assignment
from shortlist import BASIS,MENU
from extremes import rank_weights

# Coefficients for outcomes in approximately comparable units of predictable variation.
SCALE = {8:dict(victory=.045,margin=1.1,flips=1.1,corner=.155,own_options=1.15,
                immediate=2.5,swing=12.,churn=.06,reach=2.),
         12:dict(victory=.03,margin=1.1,flips=1.65,corner=.10,own_options=1.28,
                 immediate=4.,swing=30.,churn=.04,reach=2.5)}
TASKS = [('flips','victory'),('victory','flips'),('flips','margin'),('margin','flips'),
         ('own_options','victory'),('victory','own_options'),('immediate','corner'),
         ('corner','immediate'),('margin','corner'),('corner','margin'),
         ('churn','swing'),('swing','churn')]
RULES = ('dispute','plus','minus','product','gated','inverted','planner','release')
SIZES = (2,3,4,6)
COLUMNS = ('value','common','divided','above','below','common_above','common_below','match','pairwise')


def crown(a,b,m):
    u,v = rank_weights(MENU,m)
    weights = a[:,:,None]*u+b[:,:,None]*v
    rank = np.empty_like(a,int)
    for i,W in enumerate(weights):
        rows,rank[i] = linear_sum_assignment(-W)
        assert np.all(rows==np.arange(MENU))
    if m==2:
        # Equal predictions can have unequal receipts. Preserve the same
        # index tie-break under the two equivalent orderings.
        np.testing.assert_allclose(np.take_along_axis(b,rank.argsort(),1),
                                   np.sort(b,axis=1),atol=1.e-10)
        return b.argsort(kind="stable").argsort(kind="stable")
    return rank


def arrange(a,b,m):
    # Ratings are centered at the full menu, before drawing a subset.
    x = np.stack([b,b+a,b-a,b*(1+a),b+np.tanh(b)*a,b-np.tanh(b)*a,crown(a,b,m)])
    order = x.argsort(kind='stable').argsort(kind='stable').astype(np.int8)
    # Release each client to use a different order entirely.
    one = np.concatenate((order,order[1:2]))
    two = np.concatenate((order,order[2:3]))
    return one,two


def marks(s,t,price,m):
    # A high rank wins for the first client. The second chooses the minimum.
    u,v = rank_weights(MENU,m)
    hi = (u+v)[s]
    lo = (u-v)[t]
    ah,bh = [(hi*y).sum(-1) for y in price]
    al,bl = [(lo*y).sum(-1) for y in price]
    if m==2:
        np.testing.assert_allclose((ah+al)[np.all(s==t,axis=2)],0.,atol=1.e-8)
    plus,minus = ah+bh,al-bl
    return np.stack([.5*(plus+minus),.5*(ah+al),.5*(bh-bl),plus,minus,ah,al],-1).mean(1)


def compare(choices,m):
    (h,t),(g,s) = choices
    # Probability a given client's preferred move is the same in both retrainings,
    # on the same subset. For the maximum to agree on item i, all other items
    # in the subset must be below i according to BOTH orders. Reflect for minima.
    u,v = rank_weights(MENU,m)
    result,pairs = 0.,0.
    for a,b in ((h,g),(-t,-s)):
        L = a[:,:,:,None]>a[:,:,None,:]
        K = b[:,:,:,None]>b[:,:,None,:]
        result += .5*(u+v)[(L&K).sum(-1)].sum(-1).mean(-1)
        pairs += ((L&K).sum((2,3))/(MENU*(MENU-1))).mean(1)
    return np.column_stack([result,pairs])


def calculate(data,n,task,m):
    col = np.array([BASIS.index(v) for v in task])
    unit = np.array([SCALE[n][v] for v in task])
    price = data['pay'][:,:,col].astype(float)/unit
    y = (price-price.mean(1,keepdims=True)).transpose(2,0,1)
    model = (data['bids'][:,:,:,col]/unit).transpose(0,3,1,2)
    choices = [arrange(a,b,m) for a,b in model]
    vals = [marks(s,t,y,m) for s,t in choices]
    return np.column_stack([np.mean(vals,0),compare(choices,m)])


def run(work,n,k):
    root = work/'paired'/str(n)/str(k)
    data = dict(np.load(root/'menus.npz'))
    m = np.array([[calculate(data,n,task,size) for size in SIZES] for task in TASKS])
    assert m.shape==(len(TASKS),len(SIZES),len(RULES),len(COLUMNS))
    np.savez(root/'broker.npz',r=m)


if __name__=='__main__':
    work,*jobs = sys.argv[1:]
    for job in jobs:
        n,k = divmod(int(job),1000)
        run(Path(work),n,k)
