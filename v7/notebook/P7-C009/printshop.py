"""P7-C009. Learning to appraise a news service before a competing press arrives."""
from pathlib import Path
import sys
import numpy as np
from news import torch, ten, forward, TESTS, CUES, design as goal
from common import child, check_finite

# All teacher nets have the same shape, activations and step count.
HEADS = ('born', 'facts', 'home', 'common', 'loss', 'name', 'bits', 'panel', 'pool', 'sign')
H = len(HEADS)
WIDTH = (20, 48)
DRAWS = 3
ROLES = ('a', 'b', 'xor', 'common', 'home', 'away', 'name', 'exclude', 'gate', 'prize', 'offset', 'verify', 'match', 'coded')
J = len(ROLES)


def rng(seed,*paths):
    return np.random.default_rng(child(seed,997,*paths))


def examples(g,n):
    data = np.stack([g.dirichlet(np.full(4,k),n) for k in (.12,.55,2.)])
    return data[g.integers(3,size=n),np.arange(n)]


def tests(seed, n=128):
    # Fixed card set shared across teachers. Uniformly relabel the non-generic
    # probes by translation to test sensitivity to equivalent encodings.
    special = np.concatenate([CUES[:,np.arange(4)^i] for i in range(4)])
    return np.concatenate([special,examples(rng(seed,30),n)])


def rewards(seed,p):
    """Probability of success under the appropriate final decision rule."""
    h = abs(p@TESTS)
    bit = .5+.5*h
    # Named state, exclude (pick least probable), and arbitrary random duties.
    # Two jobs concern novel asymmetric payoffs. Their best-prior payoffs are
    # identical across service providers within each job and world.
    g = rng(seed,31)
    gate = g.beta(.6,.6,(2,4))
    prize = g.beta(.6,.6,(5,4))
    def after(pay):
        return np.mean([(p[:,np.arange(4)^i]@pay.T).max(1) for i in range(4)],0)
    return np.column_stack([bit,bit.mean(1),bit@goal(seed),bit@np.roll(goal(seed),1),
                            p.max(1),1.-p.min(1),after(gate),after(prize),(p@gate.T).max(1),
                            p[:,0],p[:,:2].sum(1),p@gate[0]])


def supervision(seed,rep,n=384,repeats=32):
    """Independent practical histories for each fit. Decisions optimal given reports."""
    g = rng(seed,32,rep)
    p = examples(g,n)
    counts = g.multinomial(repeats,p)
    # Accuracy at sampled trials, using common empirical states. All tasks
    # have observed outcomes, no delivery uncertainty before licensing a press.
    t = p@TESTS
    def rates(w):
        trials = g.multinomial(counts,w)
        trial_bit = (trials*TESTS[None,:,:]).sum(1)
        return .5+.5*(np.where(t>0,1.,-1.)*trial_bit/repeats).sum(1)
    # Reward for truth of a forecast as opposed to guessing any one question.
    # Log score of observed state, relative to chance, in units of 2 bits.
    log = 1.+(counts*np.log2(p.clip(1e-300))).sum(1)/(repeats*2)
    hit = counts[np.arange(n),p.argmax(1)]/repeats
    w = goal(seed)
    specific = rates(w)
    mass = rates(np.full(3,1/3))
    simple = np.stack([np.zeros(n),np.zeros(n),specific-.5,mass-.5,.5-mass,hit-.25,log],0)
    y = np.repeat(simple[...,None],4,axis=2)
    # Facts regress the one-hot offset. Center the four components at chance.
    # Others receive one repeated score.
    y[1] = counts/repeats-.25
    # Matched decomposed and pooled lessons from the exact same offsets.
    signs = (counts@TESTS)/(2*repeats)
    correct = np.where(t>0,1.,-1.)*signs
    for score in (correct, correct.mean(1,keepdims=True).repeat(3,1), signs):
        y = np.concatenate([y, np.pad(score,((0,0),(0,1)))[None]],axis=0)
    return 2*(p-.25),y


def initial(seed,rep,width):
    g = rng(seed,33,rep,width)
    values = []
    for m,n in ((4,width),(width,width),(width,4)):
        values += [g.normal(size=(m,n))/m**.5,g.normal(0,.1,(1,n))]
    return values


def fit(keys,data,rep,width,steps=300):
    # Keep the initial weights coupled over targets within each seed/rep.
    params = [ten(np.repeat(a,H,0),True) for a in
              zip(*(initial(k,rep,width) for k in keys))]
    birth = [p.detach().clone() for p in params]
    x,y = (np.stack(part) for part in zip(*data))
    x = ten(np.repeat(x,H,0))
    y = ten(y.reshape(-1,*y.shape[-2:]))
    opt = torch.optim.Adam(params, .012, foreach=False)
    for _ in range(steps):
        loss = (forward(params,x)[0]-y).square().mean((1,2)).sum()
        opt.zero_grad(set_to_none=True)
        loss.backward()
        opt.step()
    ans = []
    for p,p0 in zip(params,birth):
        v = p.detach()
        v[::H] = p0[::H]
        ans.append(v.cpu().numpy())
    return ans


def inspect_one(parts, p):
    # Re-evaluate on CPU in double precision throughout all downstream studies.
    u,b,v,c,w,e = parts
    h1 = np.tanh((2*(p-.25))@u+b)
    h2 = np.tanh(h1@v+c)
    return h2@w+e,h1,h2


def frozen(out,seed,width=20):
    with np.load(out/'scratch'/f'press_{seed}_{width}.npz') as f:
        return tuple(f[k].astype(np.float64) for k in f.files)


def train(out,first,n,batch=32):
    torch.use_deterministic_algorithms(True)
    torch.backends.cuda.matmul.allow_tf32 = False
    torch.set_num_threads(1)
    for lo in range(first, first+n, batch):
        keys = np.arange(lo,min(first+n,lo+batch))
        histories = [[supervision(k,r) for k in keys] for r in range(DRAWS)]
        for width in WIDTH:
            runs = [fit(keys, data, r, width) for r,data in enumerate(histories)]
            values = [np.stack(layers,1).reshape(len(keys),H,DRAWS,*layers[0].shape[1:])
                      for layers in zip(*runs)]
            check_finite(*values)
            for j,s in enumerate(keys):
                dest = out/'scratch'
                dest.mkdir(exist_ok=True,parents=True)
                np.savez(dest/f'press_{s}_{width}.npz', *[a[j] for a in values])
        print(lo,flush=True)


if __name__ == '__main__':
    train(Path(sys.argv[1]),int(sys.argv[2]),int(sys.argv[3]))
