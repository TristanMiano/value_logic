"""Foraging by an evolving finite controller, without separate memory fields."""
import argparse
import time
from pathlib import Path
import numpy as np
from numba import njit, prange, set_num_threads
from support import save_means, stamp, table, grade, child

PARENTS = dict(free=(-1,-1,-1), need=(-1,0,0), tool=(1,-1,0), loop=(2,0,1))


def habitat(name, mass=.5):
    """Uniform over coordinates and signs. Second pair on a coordinate may copy."""
    world = np.arange(8)
    d, l, r = (world[:,None] >> np.arange(3) & 1).T
    order = np.array([d ^ l, d ^ r], dtype=np.int32)
    f = np.empty((12,8), np.int32)
    p = np.empty(12)
    for k, parent in enumerate(PARENTS[name]):
        for crossed in [0,1]:
            for sign in [0,1]:
                letter = k*4+crossed*2+sign
                v = sign
                if crossed and parent >= 0:
                    v = v ^ (world >> parent & 1)
                f[letter] = (world & ~(1 << k)) | (v << k)
                p[letter] = (mass if crossed else 1-mass)/6
    return f, p, order


@njit(cache=True)
def joint(q, x, f, p):
    nxt = np.zeros_like(q)
    for i in range(len(f)):
        for w in range(q.shape[0]):
            z = f[i,w]
            for s in range(q.shape[1]):
                nxt[z,x[i,s]] += p[i]*q[w,s]
    return nxt


@njit(cache=True)
def score(x, f, p, order, horizon, teach):
    # Each meal contributes independently. No targets on memory or updates.
    s = x.shape[1]
    q = np.zeros((8,s))
    q[0,0] = 1
    meals = np.zeros((8,s))
    for t in range(horizon):
        meals += q
        q = joint(q,x,f,p)
    fit = 0.
    for j in range(2):
        for i in range(s):
            a, b = 0., 0.
            for w in range(8):
                if order[j,w]:
                    b += meals[w,i]
                else:
                    a += meals[w,i]
            if teach and a != b:
                x[12+j,i] = int(b > a)
            fit += a if x[12+j,i] == 0 else b
    return fit / (2*horizon)


@njit(cache=True)
def evolve(seed, f, p, order, size, gen, pop, horizon, teach, keep):
    np.random.seed(seed)
    keepers = pop//4
    archive = np.zeros((len(keep),14,size), np.int32)
    a = np.random.randint(0,size,(pop,14,size)).astype(np.int32)
    a[:,12:] %= 2
    fit = np.empty(pop)
    rank = np.arange(pop)
    ck = 0
    for g in range(gen+1):
        for k in range(0 if g == 0 else keepers, pop):
            i = rank[k]
            if g:
                parent = rank[np.random.randint(keepers)]
                a[i] = a[parent]
                # Unstructured, independent edits. No operator knows the alphabet.
                n = 1
                while np.random.random() < .48:
                    n += 1
                for _ in range(n):
                    j = np.random.randint(12 if teach else 14)
                    h = np.random.randint(size)
                    upper = size if j < 12 else 2
                    a[i,j,h] = (a[i,j,h]+np.random.randint(1,upper)) % upper
            fit[i] = score(a[i],f,p,order,horizon,teach)
        rank = np.argsort(-fit)
        if keep[ck] == g:
            archive[ck] = a[rank[0]]
            ck += 1
        if fit[rank[0]] >= 1-1e-13 or ck == len(keep):
            while ck < len(keep):
                archive[ck] = a[rank[0]]
                ck += 1
            break
    return archive


@njit(parallel=True, cache=True)
def batch(seeds, f, p, order, size, gen, pop, horizon, teach, keep):
    a = np.zeros((len(seeds),len(keep),14,size), np.int32)
    for i in prange(len(seeds)):
        a[i] = evolve(seeds[i], f,p,order,size,gen,pop,horizon,teach,keep)
    return a


def reachable(x,f):
    todo, seen = [(0,0)], set()
    while todo:
        w,s = todo.pop()
        if (w,s) not in seen:
            seen.add((w,s))
            todo.extend(zip(f[:,w], x[:12,s]))
    return np.array(sorted(seen)).T


def pilot(name, runs=16, size=8, gen=800, pop=24, horizon=10, teach=1, base=7, mass=.5):
    f,p,order = habitat(name,mass)
    seeds = np.array([child(i,10) for i in range(base,base+runs)])
    t0 = time.time()
    keep = np.unique([0,gen//8,gen//2,gen])
    a = batch(seeds,f,p,order,size,gen,pop,horizon,teach,keep)
    fits = np.array([[score(y,f,p,order,32,0) for y in x] for x in a])
    pair = [reachable(x,f) for x in a[:,-1]]
    print(name, size, teach, '%.2fs'%(time.time()-t0), 'mean',fits.mean(0).round(4),
          'best',round(fits[:,-1].max(),5), 'perfect',sum(fits[:,-1]>1-1e-12),
          'pairs',np.mean([len(k[0]) for k in pair]),flush=True)
    return a


def reduce_machine(x, f):
    """IDs are arbitrary. Keep reachable states, then merge equivalent futures."""
    w, s = reachable(x,f)
    states = np.unique(s)
    ids = np.full(x.shape[1], -1, int)
    ids[states] = np.arange(len(states))
    raw = ids[x[:12,states]]
    assert raw.min() >= 0
    outputs = x[12:,states]
    colors = np.unique(outputs,axis=1,return_inverse=True)[1].reshape(-1)
    while True:
        keys = np.vstack([colors,colors[raw]])
        _, indices, split = np.unique(keys,axis=1,return_index=True,return_inverse=True)
        if split.max() == colors.max():
            break
        colors = split.reshape(-1)
    return raw, colors[raw[:,indices]], outputs[:,indices], w, s


@njit(cache=True)
def has_part(f):
    """Close each possible collision under common letters. Some proper quotient?"""
    n = f.shape[1]
    for i in range(n):
        for j in range(i):
            tag = np.arange(n)
            tag[i] = j
            used = n-1
            change = True
            while change and used > 1:
                change = False
                for s in range(n):
                    if s != tag[s]:
                        for k in range(f.shape[0]):
                            a,b = tag[f[k,s]], tag[f[k,tag[s]]]
                            if a != b:
                                change = True
                                for v in range(n):
                                    if tag[v] == a:
                                        tag[v] = b
                                used -= 1
            if used > 1:
                return True
    return False


@njit(cache=True)
def bits(f):
    # Exactly all two-class partitions (modulo complement).
    n = f.shape[1]
    assert n <= 20
    count = 0
    for code in range(2,1 << n,2):
        ok = True
        for k in range(f.shape[0]):
            low, high = -1,-1
            for j in range(n):
                b = code >> f[k,j] & 1
                if code >> j & 1:
                    if high == 1-b:
                        ok = False
                        break
                    high = b
                else:
                    if low == 1-b:
                        ok = False
                        break
                    low = b
            if not ok:
                break
        if ok:
            count += 1
    return count


def test_bit(z,x,m,p):
    # Minimum one-step Hamming error for this particular report, all updates.
    prev = z[None,:]
    nxt = z[x[:12]]
    return sum(p @ np.minimum(((prev==v) & (nxt==0)) @ m,
                               ((prev==v) & (nxt==1)) @ m) for v in [0,1])


def diagnose(x, f, p, order):
    raw, small, answers, w, s = reduce_machine(x,f)
    perfect = np.array_equal(x[12:,s],order[:,w])
    i,j = bits(raw),bits(small)
    rpart,spart = has_part(raw),has_part(small)
    assert (i == 0 or rpart) and (j == 0 or spart)
    if perfect:
        assert small.shape[1] == 8
        # Whether the alternate copy event can write one on this coordinate.
        indep = 3 - sum((f[k*4+2] >> k & 1).max() for k in range(3))
        assert j == indep and spart == (indep != 0)
    q = np.zeros((8,x.shape[1]))
    q[0,0] = 1
    for _ in range(48):
        q = joint(q,x,f,p)
    m = q.sum(0)
    d = np.arange(8) % 2
    a = x[12,x[4]]  # left order after left gets the zero burrow
    b = x[13,x[8]]
    c = x[12] ^ a
    e = x[13] ^ a
    probes = np.vstack([a,c,e])
    truths = (np.arange(8)[None,:] >> np.arange(3)[:,None] & 1)
    error = (q*(x[12:,None,:] != order[:,:,None])).sum()/2
    wrong = (q*(a != d[:,None])).sum()
    misses = (q*(probes[:,None,:] != truths[:,:,None]).any(0)).sum()
    assert misses <= wrong+2*error+1e-12
    update = np.array([test_bit(z,x,m,p) for z in probes])
    risk = test_bit(d,f,np.full(8,.125),p)
    q2 = joint(q,x,f,p)
    a2 = (q2*(a != d[:,None])).sum()
    offset = np.abs(q.sum(1)-.125).sum()/2
    assert abs(risk-update[0]) <= wrong+a2+offset+1e-12
    return dict(perfect=int(perfect), reachable=raw.shape[1], minimal=small.shape[1],
                extra=int(raw.shape[1]>small.shape[1]), raw_part=int(rpart),
                part=int(spart), raw_bits=i, bits=j,
                closed_end=int(perfect and risk<1e-12),
                end_only=int(perfect and j==1 and risk<1e-12),
                route_only=int(perfect and j==1 and risk>1e-12),
                full_need=int(perfect and not spart),
                raw_full=int(perfect and not rpart),
                multiple=int(perfect and j==3), success=1-error,
                diet=1-wrong, full=1-misses, disagree=m @ (a != b),
                diet_loss=update[0], left_loss=update[1], right_loss=update[2],
                end_adv=(update[1]+update[2])/2-update[0],
                truth_loss=risk, nonuniform=offset)


def series(args, tag, specs, keep):
    t0 = time.time()
    set_num_threads(args.workers)
    seeds = np.arange(args.base,args.base+args.n)
    rng = np.array([child(i,20) for i in seeds])
    rows = []
    run = {}
    for name,size,teach,mass in specs:
        f,p,order=habitat(name,mass)
        label = f'{name}_{size}_{teach}_{mass}'
        a=batch(rng,f,p,order,size,max(keep),args.pop,args.horizon,teach,np.array(keep))
        run[label] = a
        stamp(args.out,tag+'_'+label,seed=seeds,x=a)
        for i,xs in enumerate(a):
            for g,x in zip(keep,xs):
                rows.append(dict(habitat=name, states=size, teach=teach, copy=mass,
                                 gen=g, seed=seeds[i], **diagnose(x,f,p,order)))
        print(label,round(time.time()-t0,1),flush=True)
    save_means(args.out,tag,rows,['habitat','states','teach','copy','gen'])
    table(Path(args.out)/'scratch',tag+'_histories',rows)
    return rows, run


def bank_tests(out, rows):
    seeds = sorted(set(v['seed'] for v in rows))

    def metric(name, var, size=16, teach=0, gen=2500):
        hit = {v['seed']:v[var] for v in rows if
               (name,size,teach,gen)==(v['habitat'],v['states'],v['teach'],v['gen'])}
        return np.array([hit[k] for k in seeds])

    tests = [(label,metric(h,tag,16,teach),'>',.8,True)
             for h,tag,label,teach in [
                 ('free','multiple','three',0),('need','end_only','diet',0),
                 ('tool','route_only','map',0),('loop','full_need','mutual',0),
                 ('need','end_only','learn_diet',1),('loop','full_need','learn_mutual',1)]]
    tests += [
        ('raw_mutual',metric('loop','raw_full',8),'>',.3,True),
        ('gain_need',metric('need','perfect')-metric('need','perfect',8),'>',.15),
        ('gain_loop',metric('loop','perfect')-metric('loop','perfect',8),'>',.15),
        ('competence',metric('need','diet')-metric('need','diet',gen=0),'>',.30),
        ('overlap',metric('loop','extra'),'>',.65,True),
        ('direction6',metric('need','end_adv',6)-metric('loop','end_adv',6),'>',.025),
        ('recovery6',metric('need','diet',6)-metric('loop','diet',6),'>',.075),
        ('equivalent_lo',metric('need','success')-metric('loop','success'),'>',-.025),
        ('equivalent_hi',metric('need','success')-metric('loop','success'),'<',.025)]
    grade(out,'bank_tests',tests,seeds)


def args():
    ap=argparse.ArgumentParser()
    ap.add_argument('out',type=Path)
    ap.add_argument('--base',type=int,default=200000)
    ap.add_argument('--n',type=int,default=192)
    ap.add_argument('--pop',type=int,default=48)
    ap.add_argument('--horizon',type=int,default=10)
    ap.add_argument('--workers',type=int,default=12)
    return ap.parse_args()


if __name__=='__main__':
    a = args()
    jobs = [(h,s,0,.5) for s in [8,16] for h in PARENTS]
    jobs += [(h,s,t,.5) for s,t in [(6,0),(16,1)] for h in ['need','loop']]
    values, archives = series(a,'banks',jobs,[0,250,750,1250,2500])
    bank_tests(a.out,values)
