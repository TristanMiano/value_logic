"""When does a shared interest get encoded at BOTH ends of a learned scale?"""
import sys
from pathlib import Path
from math import comb
import numpy as np
from scipy.optimize import linear_sum_assignment
from scipy.linalg import hadamard
from lagoon import PLANTS,SIZE,SITES,rotation,world,Terms,play,start,unit
from harvest import entropy

DAYS = 4200
DESIGNS = {
    # Privately costly effort, benefit from the site's earlier efforts.
    'recovery': (-.055,1.1,.96,.010,0.,0.),
    'open': (-.055,1.1,0.,.000,0.,0.),
    'lost': (-.055,0.,.96,.010,0.,0.),
    'depleted': (-.055,1.1,.96,.010,.15,.75),
    'aligned': (.155,0.,.96,.010,0.,0.),
    'irrelevant': (0.,0.,.96,.010,0.,0.),
    'conflict': (-.155,0.,.96,.010,0.,0.),
    'shared': (-.055,1.1,.998,.024,0.,0.),
}
BASIC = ['aligned','conflict','irrelevant','recovery','open','lost','depleted','shared']
CHANNELS = ('plain','cross','anonymous')
LOG = ('income','nutrition','care','fitness','births','depth','families','learning',
       'explore','dominant','signed','repair','joint','polar','curve','conserve',
       'both','power','abs_pair','surplus','reverse','vitality')
GRADED = (2,3,6,10)


def rank_weights(n,m):
    a = np.array([comb(i,m-1)/comb(n,m) for i in range(n)])
    return .5*(a+a[::-1]),.5*(a-a[::-1])


def optimal(A,B,m):
    u,v = rank_weights(len(A),m)
    weight = A[:,None]*u+B[:,None]*v
    rows,ranks = linear_sum_assignment(-weight)
    return ranks[rows.argsort()],weight[rows,ranks].sum()


def expected(scores,A,B,m):
    # Prices for the static advisors on uniform menus without replacement.
    # Mutating genomes are continuous. In a rare exact tie use an index order.
    a,b = rank_weights(len(A),m)
    order = scores.argsort(kind='stable')
    g = A[order]@a
    d = B[order]@b
    return np.stack([g,d],-1)


def exact():
    from itertools import permutations,combinations
    for n in (4,6):
        rng = np.random.default_rng(n+18)
        A,B = rng.normal(size=(2,n))
        for m in range(2,n+1):
            order,rev = optimal(A,B,m)
            rankings = np.array(list(permutations(range(n))))
            theory = expected(rankings,A,B,m).sum(1)
            actual = np.zeros(len(rankings))
            for subset in combinations(range(n),m):
                u = rankings[:,subset]
                i,j = [np.asarray(subset)[z] for z in (u.argmax(1),u.argmin(1))]
                actual += .5*(A[i]+A[j]+B[i]-B[j])/comb(n,m)
            np.testing.assert_allclose(actual,theory,atol=1.e-10)
            np.testing.assert_allclose(rev,actual.max())
            if m==2:
                np.testing.assert_allclose(expected(rankings,A,B,m)[:,0],A.mean())
    d = np.array([-1.,-1,1,1])
    g = np.array([1.,0,0,1])
    x = (d*(1+.1*g))[None]
    for m,t in [(2,.50),(3,.75),(4,1.)]:
        y = expected(x,g,d,m)[0]
        np.testing.assert_allclose(y,[t,(2/3 if m==2 else 1.)])
        np.testing.assert_allclose(y.sum(),optimal(g,d,m)[1])
    print('Enumeration and example verified')


def plants(k):
    # A complete factorial. Columns D,G,U,V of a 16 x 16 Hadamard design.
    layout = np.random.default_rng([3834,k]).permutation(16)
    z = hadamard(16)[layout].astype(float)
    # D is column 1, G is 2, DG is 3. Column 4 is a third independent trait.
    return z


def view(w,k,tag,m,design):
    p = plants(k)
    # C,D,G and nuisance variables.
    traits = p[:,[4,1,2,8,12,5,9,13]]
    if tag=='anonymous':
        # The reward is an arbitrary list of species tastes. No basis of
        # resource attributes, and no interaction written into it.
        sense = np.eye(16)*4.
    else:
        ix = traits.copy()
        if tag=='cross':
            ix[:,-1] = p[:,3]
        sense = ix@rotation(k)
    g,r,club,flood,deplete,observe = DESIGNS[design]
    pay = 1.+.40*p[:,1:2]*np.array([1,-1])+g*p[:,2:3]
    return w._replace(traits=traits,sense=sense,income=pay,offers=w.offers[:,:,:m]),Terms(
        club=club,flood=flood,reinvest=r,deplete=deplete,quality=observe,
        fee=.025,variation=.048 if tag!='anonymous' else .034)


def prepare(k,days=DAYS,period=711):
    w = world(k,days,era=6,history=period)
    rng = np.random.default_rng([8300,k,period]) if period!=711 else np.random.default_rng([8300,k])
    # Add distinct offers incrementally after three. All menu arms share the
    # order of the initial subset. Use partial Fisher-Yates sampling.
    shape = w.offers.shape[:2]
    menu = np.empty((*shape,max(GRADED)),np.int8)
    for j in range(max(GRADED)):
        x = rng.integers(PLANTS-j,size=shape,dtype=np.int8)
        if j>0:
            previous = np.sort(menu[:,:,:j],axis=2)
            for i in range(j):
                x += x>=previous[:,:,i]
        menu[:,:,j] = x
    assert (np.diff(np.sort(menu,axis=2),axis=2)>0).all()
    return w._replace(offers=menu)


def inspect(h,w,z):
    signal = h.reward@w.sense.T
    # Center at each teacher's mean. Offsets are not a portable ranking.
    centered = signal-signal.mean(1,keepdims=True)
    A = w.traits[:,2]
    B = w.traits[:,1]
    c = centered@B/16
    q = centered@(A*B)/16
    p = centered@A/16
    orient = np.sign(c[:,None])*centered
    grade = np.stack([expected(orient,A,B,m) for m in GRADED])
    info = [z[0],z[2],z[3],z[5],z[9],h.depth.mean(),entropy(np.bincount(h.family)),
            h.rate.mean(),h.explore.mean(),abs(c).mean(),c.mean(),p.mean(),
            (q*np.sign(c)).mean(),(abs(centered)@A/16).mean(),
            (centered**2@A/16).mean(),grade[2,:,0].mean(),grade[2,:,1].mean(),
            h.credit.mean(),abs(q).mean(),np.std(z[10:]),z[6],h.fertility.mean()]
    assert len(info)==len(LOG)
    return np.array(info),grade.mean(1),centered


def cases(work,k,settings,menus):
    raw = prepare(k)
    report,values,storage,labels,learned = [],[],[],[],[]
    for name,tag in settings:
        for m in menus:
            w,t = view(raw,k,tag,m,name)
            h = start(k,1,run=183,dimensions=w.sense.shape[1])
            curve = []
            for j in range(7):
                x = play(h,w,t,j*600,(j+1)*600)
                readout,p,score = inspect(h,w,x)
                curve.append(readout)
            report.append(curve)
            values.append(p)
            storage.append((h.reward@w.sense.T).astype('f'))
            learned.append(np.stack([h.rate,h.explore],1))
            labels.append((name,tag,str(m)))
    dest = Path(work)/'extreme'
    dest.mkdir(parents=True,exist_ok=True)
    np.savez(dest/f'x{k}.npz',report=report,values=values,storage=storage,labels=labels,learned=learned)


if __name__=='__main__':
    work, *jobs = sys.argv[1:]
    for k in map(int,jobs):
        cases(work,k,[(key,tag) for key in BASIC for tag in CHANNELS],(2,6))
