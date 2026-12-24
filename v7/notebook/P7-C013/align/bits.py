"""Two answer bits for a single contrast, P7-C013. Codex (GPT-6).

The buyer sees x. The trusted matching service sees labels as well.
The service only returns single binary comparisons on a requested job.
"""
from itertools import combinations
import numpy as np


def provider(x, names, eps=0., ordinal=False):
    aux = x[:,2:]
    if ordinal:
        values = np.sum(aux[:,:,None] > aux[:,None,:],axis=2)
    else:
        values = aux-aux.mean(1,keepdims=True)

    def compare(i,j,slot):
        other = np.flatnonzero(names[j,2:]==names[i,slot+2])[0]
        return bool(abs(values[i,slot]-values[j,other]) <= 4*eps+1e-10)
    return compare


def targets(x):
    a,b = x[:,:2].T-x[:,2:].mean(1)
    return a,b,x[:,0]-x[:,1]


def adaptive_slot(aux,spread):
    choices = np.stack([np.delete(aux,j) for j in range(len(aux))])
    gap = np.diff(np.sort(choices),axis=1)
    return int(np.abs(gap-spread).max(1).argmax())


def ordinal_read(x, same_rank):
    """Exact observations. Use one adaptive bit when the vote is 2:1."""
    a,b,d = targets(x)
    if np.ptp(d) < 1e-10:
        return d[0],0
    aux = x[:,2:]
    shape = np.sort(aux,axis=1)-aux.mean(1,keepdims=True)
    if len(np.unique(d.round(10)))==2:
        i,j = next((i,j) for i,j in combinations(range(3),2)
                   if abs(d[i]-d[j])<1e-10)
        k = 3-i-j
        spread = abs(d[i]-d[k])
        if (np.max(abs(shape[i]-shape[j]))>1e-10 or
                abs(abs(a[i]-a[j])-spread)>1e-10):
            return d[i],0
        q = adaptive_slot(aux[i],spread)
        return (d[k] if same_rank(i,j,q) else d[i]),1
    if np.max(np.ptp(shape,axis=0))>1e-10:
        i,j = next((i,j) for i,j in combinations(range(3),2)
                   if np.max(abs(shape[i]-shape[j]))<1e-10)
        return d[3-i-j],0
    eq1,eq2 = same_rank(0,1,0),same_rank(0,2,0)
    if eq1 and eq2:
        return np.median(a)-np.median(b),2
    return d[0 if not(eq1 or eq2) else (1 if eq2 else 2)],2


def noisy_read(x, eps, comparable):
    """At most two centered-agreement bits. Tolerances for roundoff only."""
    a,b,d = targets(x)
    if np.ptp(d) <= 30*eps+1e-10:
        return (d.max()+d.min())/2,0
    for i,j in combinations(range(3),2):
        if abs(d[i]-d[j])<=4*eps+1e-10:
            low = min(abs(a[i]-a[j]),abs(b[i]-b[j]))
            if low <= 20*eps+1e-10:
                return (d[i]+d[j])/2,0
            if not comparable(i,j,0):
                return (d[i]+d[j])/2,1
            minority = comparable(i,j,1)
            return (d[3-i-j] if minority else (d[i]+d[j])/2),2
    m = np.median(a)-np.median(b)
    r = int(np.argmax(abs(d-m)))
    if abs(d[r]-m)<=14*eps+1e-10:
        return m,0
    no = [j for j in range(3) if j!=r and not comparable(r,j,0)]
    if len(no)==2:
        return d[r],2
    if no:
        return d[no[0]],2
    return m,2


def indistinguishable():
    """Three true answers with the same named quotes and anonymous lists."""
    for n in range(3,18):
        k = np.arange(n)
        targets_obs = np.array([[0,1],[-1,-1],[1,0]])
        for i,(a,b,w) in enumerate([(-1,0,1),(0,0,-1),(0,-1,1)]):
            row = np.tile(np.r_[a,b,k],(3,1))
            row[i] += w
            error = targets_obs-row[:,:2]
            assert np.count_nonzero(error,axis=0).tolist()==[1,1]
            assert (np.count_nonzero(error,axis=1)==(np.arange(3)!=i)).all()
            row[:,:2] = targets_obs
            row[i,-1 if w>0 else 2] = 0 if w>0 else n-1
            names = row.argsort(1)
            names[:,:2] = [0,1]
            names[:,2:] = row[:,2:].argsort(1)+2
            observed = np.take_along_axis(row,names,axis=1)
            assert np.all(observed[:,2:]==k)
            assert ordinal_read(observed,provider(observed,names,ordinal=True))[0]==a-b
            assert noisy_read(observed,0,provider(observed,names))[0]==a-b


def run():
    from itertools import product,permutations
    indistinguishable()
    counts = np.zeros((2,3),int)
    rng = np.random.default_rng(841391)
    cases = 0
    for levels in product(range(-1,2),repeat=3):
        for bad in permutations(range(5),3):
            for signs in product([-1,1],repeat=3):
                original = rng.integers(-3,4,2)
                x = np.tile(np.r_[original,levels],(3,1))
                x += rng.integers(-3,4,(3,1))
                x[np.arange(3),bad] += signs
                names = np.tile(np.arange(5),(3,1))
                names[:,2:] = 2+rng.random((3,3)).argsort(axis=1)
                x = np.take_along_axis(x,names,axis=1)
                a,l = ordinal_read(x,provider(x,names,ordinal=True))
                b,m = noisy_read(x,0,provider(x,names))
                assert abs(a-(original[0]-original[1]))<1e-8 and abs(a-b)<1e-8
                counts[0,l] += 1
                counts[1,m] += 1
                cases += 1
    print("Exact checks",cases,"answers by bit count",counts.tolist())
    counts = np.zeros(3,int)
    worst = 0.
    for _ in range(24000):
        n = rng.integers(5,26)
        before = rng.normal(size=n)
        clean = before+rng.normal(size=(3,1))
        error = rng.choice([.003,.01,.04,.25])
        noise = rng.choice([-1.,1.],size=clean.shape)*error
        x = clean+noise
        x[np.arange(3),rng.permutation(n)[:3]] += rng.normal(size=3)
        names = np.tile(np.arange(n),(3,1))
        names[:,2:] = 2+rng.random((3,n-2)).argsort(axis=1)
        x = np.take_along_axis(x,names,axis=1)
        estimate,l = noisy_read(x,error,provider(x,names,error))
        worst = max(worst,abs(estimate-(before[0]-before[1]))/error)
        counts[l] += 1
    print("Bounded noise checks",counts.sum(),"bit counts",counts.tolist(),
          "worst error divided by allowance",round(worst,6))
    assert worst<=17+1e-8


if __name__ == '__main__':
    run()
