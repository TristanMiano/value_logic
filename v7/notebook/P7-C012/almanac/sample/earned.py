"""Exploratory replay with matched paychecks. Codex (GPT-6), P7-C012."""
import csv
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
import numpy as np
from numba import njit, prange, set_num_threads
from trial import Buyer, ledger, decisions, cost
from life import learn, City, t
from passive import check
set_num_threads(2)


@njit(inline="always")
def wage(x, service, fee):
    y = min(2., max(-2., x))
    return ((service-fee) if y > fee else 0.) - (x-y)**2/8


@njit(inline="always")
def credit(g, j, h, need, amount):
    g[0,j] += amount
    g[1,j] += amount*h
    g[2,j] += amount*abs(h)
    g[3,j] += amount*need


@njit(inline="always")
def bid(w, j, h, need):
    return w[0,j] + w[1,j]*h + w[2,j]*abs(h) + w[3,j]*need


@njit
def day(w, g, school, delta):
    h = 1 if np.random.random()<.5 else -1
    s = int(np.random.random()<.4)
    c = (2*np.random.random()-1)*.004 + (.003 if school else .036)
    if np.random.random()<.08:
        c = (2*np.random.random()-1)*.12
    k = (2*np.random.random()-1)*.002+.004
    if np.random.random()<.08:
        k = (2*np.random.random()-1)*.024
    x, y = 4*np.random.random()-2, 4*np.random.random()-2
    local(w, g, h, s, c, k, x, y, delta)


@njit
def local(w, g, h, s, c, k, x, y, delta):
    r = 1.+.8*h
    off = .08*bid(w, 1, h, s)
    f = 0 if off > c else h
    on = .016*bid(w, 2, f, 1)
    m = h if on > k else f
    # Each work decision reached is retried at +/- delta on the same case.
    a, b = bid(w, 0, f, s), bid(w, 0, m, 1)
    rev = wage(a+delta, r*s, x) - wage(a-delta, r*s, x)
    credit(g, 0, f, s, rev)
    rev = wage(b+delta, r, y) - wage(b-delta, r, y)
    credit(g, 0, m, 1, .2*rev)
    if on-.016*delta <= k < on+.016*delta:
        # Only a nearby change in the bid reveals both purchase outcomes.
        diff = .2*(wage(bid(w,0,h,1),r,y)-wage(bid(w,0,f,1),r,y))-k
        credit(g, 2, f, 1, diff)
    if off-.08*delta <= c < off+.08*delta:
        # Replay the remaining actions at the original policy.
        buy_full = .016*bid(w,2,h,1) > k
        buy_blank = .016*bid(w,2,0,1) > k
        second = .2*(wage(bid(w,0,h if buy_blank else 0,1),r,y) -
                     wage(bid(w,0,h,1),r,y)) - k*(int(buy_blank)-int(buy_full))
        first = wage(bid(w,0,0,s),r*s,x)-wage(bid(w,0,h,s),r*s,x)
        credit(g, 1, h, s, first+second-c)


@njit(parallel=True)
def train(weights, seed, shots, delta):
    mid = weights.copy()
    for i in prange(len(weights)):
        np.random.seed(seed+i)
        w = weights[i]
        g = np.empty_like(w)
        for stage in range(2):
            v, u = np.zeros_like(w), np.zeros_like(w)
            steps = 400 if stage==0 else 700
            for step in range(steps):
                g.fill(0.)
                for _ in range(shots):
                    day(w, g, stage==0, delta)
                rate = .025 if step<int(.85*steps) else .025*.15
                lr = rate/(1-.9**(step+1))
                corr = 1./(1.-.999**(step+1))
                for j in range(4):
                    for k in range(3):
                        x = g[j,k]/(shots*2*delta)
                        v[j,k] = .9*v[j,k]+.1*x
                        u[j,k] = .999*u[j,k]+.001*x*x
                        w[j,k] += lr*v[j,k]/(np.sqrt(u[j,k]*corr)+1e-8)
            if stage==0:
                mid[i] = w
    return mid, weights


def initial(seed, n):
    model = Buyer(seed, n)
    matrix, bias = [v.detach().numpy() for v in model.pars]
    return np.concatenate((bias, matrix), axis=1).astype(float)


def surfaces(w):
    design = np.array([[1,h,abs(h),s] for h in [-1,1,0] for s in [0,1]])
    return design @ w


def integrated(w):
    model = Buyer(0,len(w))
    with t.no_grad():
        model.pars[0].copy_(t.tensor(w[:,1:]))
        model.pars[1].copy_(t.tensor(w[:,:1]))
    learn(model, City(price=.003),400)
    old = model().detach().numpy()
    learn(model, City(),700)
    return old, model().detach().numpy()


def summary(a, b, label):
    v, e = ledger(b), ledger(a)
    names = ["selective","code","paid_signal","code_hi","code_lo","precise"]
    counts = {k:int(v[k].sum()) for k in names}
    blank_bid = decisions(b)[2][:,2]
    d = v["code"]
    on = blank_bid[d]
    price = v["reload_value"][d]/.3
    return dict(rule=label, workers=len(a), early=int(e["selective"].sum()), **counts,
                loss=v["loss"].mean(), min_bid=on.min(), bid=on.mean(), max_bid=on.max(),
                buy_all=int((on>.024).sum()), gross=price.mean(),
                gross_min=price.min(), gross_max=price.max(),
                buy_040=int((on>.04).sum()))


def pilot():
    w = initial(2934601, 72)
    for shots, delta in [(128,.08),(64,.08),(256,.08),(128,.15),(128,.05)]:
        a, b = train(w.copy(), 9481830, shots, delta)
        print(summary(surfaces(a),surfaces(b),f"{shots}:{delta}"))


def work(x,r,y):
    v = x.clip(-2,2)
    return (r-y)*(v>y) - (x-v)**2/8


def mean_when(value, select):
    n = select.sum(1)
    return np.where(n>0,(value*select).sum(1)/np.maximum(1,n),np.nan)


OFFERS = np.array([.040,.080])[None,None,:]
VALUE = np.array([.1,.2,.3])[None,:]
WINDOWS = [64,256,512,2048,4096]


def sample(b, seed):
    """Worker rows. All new shifts are sampled before restricting to codes."""
    rng = np.random.default_rng(seed)
    shape = len(b), max(WINDOWS)
    uniform = lambda: rng.random(shape)
    h = (uniform()<.5).astype(int)
    s = (uniform()<.4).astype(int)
    r = .2 + 1.6*h
    c = np.where(uniform()<.08, .24*uniform()-.12, .032+.008*uniform())
    k = np.where(uniform()<.08, .048*uniform()-.024, .002+.004*uniform())
    y = 4*uniform()-2
    treatment = uniform()<.5
    x,off,on = decisions(b)
    row = np.arange(len(b))[:,None]
    blank = off[row,h,s]>c
    bid = on[:,2:3]
    # The second job always needs light. Redraw no work prices across copies.
    restored = work(x[row,h,1],r,y)
    absent = work(x[:,2:3,1],r,y)
    # A local perturbation gives both outcomes only if it crosses an offer.
    nearby = blank & (k >= bid-.016*.08) & (k < bid+.016*.08)
    v = ledger(b)
    paid = v["code"]
    exact = v["reload_value"][:,None]/.3/.2*VALUE
    # Population conditional on arriving blank in the actual signed-fee office.
    prob = .92*np.clip((off-.032)/.008,0,1)+.08*np.clip((off+.12)/.24,0,1)
    arrive = prob @ np.array([.3,.2])
    both = np.array([.2,1.8])
    use = cost(x[:,2:3,1],both)-cost(x[:,:2,1],both)
    share = arrive/np.maximum(arrive.sum(1,keepdims=True),1.e-15)
    mixture = (share*use).sum(1)
    other = share[paid,1-v["code_hi"][paid].astype(int)]
    other_use = use[paid,1-v["code_hi"][paid].astype(int)]
    assert np.allclose(mixture[paid]*0.2,(1.-other)*exact[paid,1]+other*other_use*.2)
    # A blank-specific need coefficient leaves all ordinary path decisions
    # alone and can make the price of using the record exactly zero.
    alias = b[paid].copy()
    alias[:,5,0] = x[paid,v["code_hi"][paid].astype(int),1]
    rival = ledger(alias)
    assert rival["code"].all() and (rival["reload_value"]==0).all()
    assert np.array_equal(rival["loss"],v["loss"][paid])
    assert np.allclose(exact[paid,1], use[paid,v['code_hi'][paid].astype(int)]*.2)
    # Compare the same learner with different amounts of evidence.
    choices = {}
    for n in WINDOWS:
        avg = lambda X,I: mean_when(X[:,:n],I[:,:n])
        same = avg(restored-absent,blank)
        near = avg(restored-absent,nearby)
        trial = avg(restored,blank & treatment)-avg(absent,blank & ~treatment)
        # Additional diagnostic after observing dilution. Restrict the training
        # ledger by the recorded first fee, with no salary or duty labels.
        band = avg(restored-absent,blank & (c>=.032) & (c<=.040))
        # Each estimate uses realized gross payments. Linearity lets us
        # multiply by the stake after averaging instead of before.
        for label, est in [("local",near), ("paired",same), ("random",trial), ("band",band)]:
            z = np.where(np.isfinite(est[:,None]),est[:,None]*VALUE,bid)
            choices[label,n] = z[paid]
    choices["old",0] = np.broadcast_to(bid,exact.shape)[paid]
    choices["fixed",0] = np.full_like(exact[paid],.064)
    choices["scaled",0] = np.broadcast_to(.32*VALUE,exact.shape)[paid]
    choices["signed_limit",0] = (mixture[:,None]*VALUE)[paid]
    evidence = np.column_stack((blank.sum(1),nearby.sum(1),bid[:,0]-.016*.08<.024))[paid]
    first = np.where(blank, x[row,2,s], x[row,h,s])
    archive = check(8164130+seed-7561700,r[paid],s[paid],c[paid],blank[paid],
                    first[paid],VALUE,OFFERS,WINDOWS,exact[paid],bid[paid])
    return choices,exact[paid],np.column_stack((evidence,other)),archive


def score(y, target):
    d = abs(y-target)
    ok = (y[...,None]>OFFERS)==(target[...,None]>OFFERS)
    regret = (~ok)*abs(target[...,None]-OFFERS)
    return dict(old_weight=y[:,1].mean(), mae=d.mean(), within=(d<.01).mean(),
                correct=ok.mean(), weak=ok[:,0].mean(), ordinary=ok[:,1].mean(),
                heavy=ok[:,2].mean(), regret=regret.mean())


def compare(m, states):
    a, c = states["256"], states["repeat"]
    original = ledger(a)
    outcomes = ledger(c)
    pair = original["code"] & outcomes["code"]
    same = pair & (original["code_hi"]==outcomes["code_hi"])
    print("Both codes, same, opposite", pair.sum(), same.sum(), (pair&~same).sum())
    print("Disposition counts for 256, repeat (lo,hi,other)")
    print(np.column_stack([original["code_lo"],original["code_hi"],~original["code"]]).astype(int).T @
         np.column_stack([outcomes["code_lo"],outcomes["code_hi"],~outcomes["code"]]).astype(int))
    q = {}
    for name, y in states.items():
        q[name] = ledger(y)["code"].reshape(-1,m).mean(1)
    for rival in ["64", "expected"]:
        gap = q["256"]-q[rival]
        print("256 minus", rival, "mean, block SE", gap.mean(), gap.std(ddof=1)/len(gap)**.5)
    pieces = [sample(block,7561700+j) for j,block in enumerate(np.split(a,len(a)//m))]
    outcomes = np.concatenate([d[1] for d in pieces])
    uses = np.concatenate([d[2] for d in pieces])
    print("Blank encounters, local comparisons", uses[:,:2].sum(0),
          "local comparisons possible", uses[:,2].sum())
    print("Signed-fee proportion of blanks with the other wage, min mean max",
          uses[:,3].min(), uses[:,3].mean(), uses[:,3].max())
    print("Actual gross ranges",outcomes.min(0),outcomes.max(0))
    checks = []
    for n in WINDOWS:
        z,hard,active,width = [np.concatenate(data) for data in zip(*(d[3][n] for d in pieces))]
        checks.append(dict(rule="diary", shifts=n, complete=int(active.sum()), decisive=int(hard.sum()),
                           width=width[active].mean(),**score(z,outcomes)))
    output("diary",checks)
    return [dict(rule=k,shifts=n,**score(np.concatenate([d[0][k,n] for d in pieces]),outcomes))
            for k,n in pieces[0][0]]


def output(name, rows):
    print(name,flush=True)
    for item in rows:
        print(*[round(float(x),6) if isinstance(x,(float,np.floating)) else x
                for x in item.values()])
    if "--check" in sys.argv:
        with Path(__file__).with_name(name+".csv").open() as source:
            for row,record in zip(csv.DictReader(source),rows,strict=True):
                assert row["rule"] == record["rule"]
                for key, value in record.items():
                    if key != "rule":
                        assert abs(float(row[key])-value) < 1e-7,(key,row[key],value)
    if "--write" in sys.argv:
        with Path(__file__).with_name(name+".csv").open("w",newline="") as out:
            writer = csv.DictWriter(out,fieldnames=list(rows[0]),lineterminator="\n")
            writer.writeheader()
            for item in rows:
                writer.writerow({k:format(v,'.10g') if isinstance(v,(float,np.floating)) else v
                                 for k,v in item.items()})


def run():
    m = 32
    w = np.concatenate([initial(2964401+j,m) for j in range(16)])
    early, old = integrated(w)
    records = [summary(early,old,"expected")]
    states = {"expected":old}
    for label, seed, shots in [("64",1837100,64),("256",1837100,256),("repeat",9852900,256)]:
        a, b = train(w.copy(),seed,shots,.08)
        states[label] = surfaces(b)
        records.append(summary(surfaces(a),states[label],label))
    output("careers",records)
    output("replay",compare(m,states))


if __name__=="__main__":
    pilot() if "pilot" in sys.argv else run()
