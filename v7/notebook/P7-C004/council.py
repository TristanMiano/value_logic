"""Repeat a reward in two independent schools, varying the number of teachers."""
from pathlib import Path
import numpy as np
import sys
import time

from learn import tensor, DEVICE, torch, diff, fit, Class, earn, ridge, encode, calibrate
from stability import moments, cka, compare
from games import keys
from prizes import BASIS, beneficiaries, schedules, targets
from surgery import rules

METHODS = ('win','lose','space','process','broad','flips','corner','balance',
           'permuted','joint','untrained')
T = len(METHODS)-1
RUNS = (1,4,16)
WIDTH = 32
REG = (.15,18.75)
STUDY, EVAL = 256,2048
N = STUDY+EVAL
NJOB = 96
METRICS = ('board','move','action','earn','first','second','unscaled','indiv',
           'cross_board','cross_move','cross_action','paid')
ALT = ('win','permuted','untrained')


def sample(work,n,k):
    folder = work/'paired'/str(n)/str(k)
    # Use a probe generated independently of A and B, before their exclusions.
    with np.load(folder/'probe.npz') as h:
        x,y,z,t = (h[l][:N] for l in 'xyzt')
    key = np.concatenate([keys(x),keys(y)])
    # Calibrate on earlier pilot games. These fixed units cannot couple schools.
    with np.load(work/'paired'/str(n)/'40'/'a.npz') as h:
        charge = schedules(n,k,12,trial=93821)
        unit = beneficiaries(h['z'][:4096],h['t'][:4096],charge)
    prizes = diff(tensor(targets(z,t,charge,unit)[...,:NJOB]))
    s = np.load(folder/'sample.npz')
    # Exact predictions are made on this probe only.
    exam = tensor(encode(y))
    schools = []
    for label,school,dest in [('a','paired','a'),('b','twin','b')]:
        with np.load(work/school/str(n)/str(k)/(dest+'.npz')) as h:
            board = keys(h['x'])
        after = s['y'+label]
        seen = np.column_stack([board,keys(after).reshape(-1,2)])
        use = ~np.isin(seen,key).any(1)
        assert use.sum() >= 32000
        schools.append((tensor(encode(after[use])),s['b'+label][use]))
    return schools,exam,prizes


def lessons(b, rule, rng):
    mean, sd = calibrate(b)
    y = ((b-mean)/sd).astype('f')
    signs = y[...,0]
    raw = [signs, -signs]
    for j in METHODS[2:-3]:
        v = (y@rule[j]) if j in rule else y[...,BASIS.index(j)]
        raw.append(v/max(v.std(),1.e-6))
    raw.append(signs[rng.permutation(len(signs))])
    assert len(raw)==T-1
    z = np.zeros((*y.shape[:2],T,y.shape[-1]),np.float32)
    z[...,:-1,0] = np.stack(raw,-1)
    z[...,-1,:] = y
    return tensor(z)


def build(x, m, seed, d):
    # Different initializations by member. Match draws across objectives.
    model = Class(x.size(-1),[WIDTH]*3,m,d,seed,paired=False)
    for par in model.parameters:
        par.data = par.data.repeat_interleave(T,dim=0)
    model.batch = m*T
    return model


def collect(train,exam,rule,seed,steps=512,m=RUNS[-1],batch=256,masks=None,scalar=False):
    x, raw = train
    rng = np.random.default_rng(seed)
    if scalar:
        assert masks is None and raw.shape[-1]==T
        mu,sd = calibrate(raw)
        y = tensor((raw-mu)/sd).unsqueeze(-1)
    elif masks is None:
        y = lessons(raw,rule,rng)
    else:
        # Advance the same RNG to match initialization and batches.
        rng.permutation(len(raw))
        mu,sd = calibrate(raw)
        y = tensor((raw-mu)/sd).unsqueeze(2).expand(-1,-1,T,-1).contiguous()
    width = y.size(-1)
    model = build(x,m,rng.integers(2**32),width)
    idx = torch.zeros((m,batch),dtype=torch.long,device=DEVICE)
    f = torch.as_tensor(rng.integers(len(x),size=(steps,m,batch)),device=DEVICE)
    # Joint teacher uses mean over all 32 outputs. Each scalar uses only the first.
    scale = torch.zeros((T,1,width),device=DEVICE)
    scale[:-1,0,0] = 1
    scale[-1,0,:] = 1/width
    if masks is not None:
        scale = tensor(masks/masks.sum(1,keepdims=True)).unsqueeze(1)
    scale = scale.repeat(m,1,1)
    cuda = DEVICE=='cuda'
    opt = torch.optim.Adam(model.parameters,lr=.002,fused=cuda,capturable=cuda)

    def step():
        opt.zero_grad(set_to_none=True)
        u = x[idx].reshape(m,1,2*batch,-1).expand(-1,T,-1,-1).reshape(m*T,2*batch,-1)
        goal = y[idx].transpose(2,3).transpose(1,2).reshape(m*T,batch,2,width)
        pred = model.forward(u)[0].reshape_as(goal)
        e = pred-goal
        loss = .5*diff(e).square()+.5*e.mean(2).square()
        (loss*scale).sum().div(batch).backward()
        opt.step()
    def hidden():
        return model.features(exam,(0,1,2),limit=1024)[1:]
    pre = [a.reshape(m,T,*a.shape[1:])[:,0:1].clone() for a in hidden()]
    if cuda:
        flow = torch.cuda.Stream()
        flow.wait_stream(torch.cuda.current_stream())
        graph = torch.cuda.CUDAGraph()
        with torch.cuda.stream(flow):
            for j in range(steps):
                idx.copy_(f[j])
                if j<5:
                    step()
                else:
                    if j==5:
                        with torch.cuda.graph(graph,stream=flow):
                            step()
                    graph.replay()
        torch.cuda.current_stream().wait_stream(flow)
    else:
        for j in range(steps):
            idx.copy_(f[j])
            step()
    result = [torch.cat((a.reshape(m,T,*a.shape[1:]),b),1)
              for a,b in zip(hidden(),pre)]
    if scalar:
        pred=model.features(exam,(),limit=1024)[0]
        return result,pred.reshape(m,T,*pred.shape[1:])
    return result


def pack(v,runs):
    return v[:runs].permute(1,2,3,0,4).flatten(-2)/np.sqrt(runs)


def kernel(h):
    u = moments(h[:,STUDY:,0])
    v = diff(h)
    b = moments(v[:,STUDY:])
    return u,b,v


def assess(a,b,y,m):
    # Raw distance from U-centered geometry, separately from normalized alignment.
    ka,kb = [kernel(pack(u,m)) for u in (a,b)]
    board,move = [cka(x,z) for x,z in zip(ka[:2],kb[:2])]
    NA,NB = ka[1][2],kb[1][2]
    raw = .5*(NA+NB)-move*(NA*NB).sqrt()
    magnitude = .5*(NA+NB)
    def swap(h,idx):
        return tuple(q[idx:idx+1].expand_as(q) for q in h)
    results = []
    for lam in REG:
        w = [ridge(q[2][:,:STUDY],y[:STUDY],q[2][:,STUDY:],lam*m) for q in (ka,kb)]
        price = torch.stack([earn(q,y[STUDY:]).mean(1) for q in w])
        good = price.mean(2)
        match = compare(*w).mean((1,2))
        vs = []
        for teacher in ALT:
            i = METHODS.index(teacher)
            def paired(j):
                return .5*(cka(ka[j],swap(kb[j],i))+cka(swap(ka[j],i),kb[j]))
            cross = .5*(compare(w[0],w[1][i:i+1])+compare(w[0][i:i+1],w[1])).mean((1,2))
            paid = ((price[0]-price[0,i])*(price[1]-price[1,i])).mean(1)
            vs.append(torch.stack((board,move,match,good.mean(0),good[0],good[1],raw,
                                   magnitude,paired(0),paired(1),cross,paid),1))
        results.append(torch.stack(vs))
    return torch.stack(results).cpu().numpy()


def run(work,n,k,steps=512,counts=RUNS):
    source,exam,y = sample(work,n,k)
    rule = rules(work)
    seeds = np.random.SeedSequence([71700,n,k]).generate_state(2)
    a,b = [collect(h,exam,rule,s,steps,max(counts)) for h,s in zip(source,seeds)]
    grade = np.stack([[assess(u,v,y,m) for m in counts] for u,v in zip(a,b)])
    assert grade.shape==(3,len(counts),len(REG),len(ALT),len(METHODS),len(METRICS))
    assert np.isfinite(grade).all()
    for j,name in enumerate(ALT):
        x = grade[:,:,:,j,METHODS.index(name)]
        np.testing.assert_allclose(x[...,:3],x[...,8:11],atol=2.e-5)
    path = Path(work)/'paired'/str(n)/str(k)
    np.savez(path/'council.npz',grade=grade,sizes=[len(v[0]) for v in source])
    return grade


if __name__=='__main__':
    work,*jobs = sys.argv[1:]
    for case in map(int,jobs):
        mark = time.time()
        data = run(Path(work),case//1000,case%1000)
        print(case,round(time.time()-mark,2),flush=True)
