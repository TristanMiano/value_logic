"""Archive low-dimensional readouts. Learn all axes without future case labels."""
from pathlib import Path
import sys
import time
import numpy as np
from schools import TRAIN, SEEN, STATES, HOPS
from council import collect, tensor, encode, METHODS, pack, diff, torch, rules

RANK = 16
SIZES = (1,16)


def axes(hidden):
    # Principal contrasts. Scale columns to have norm one in the archive.
    x = hidden[:,:SEEN]
    if x.size(-1)<=32:
        x = x.double()
    gram = x.transpose(-2,-1)@x
    mag,vec = torch.linalg.eigh(gram.double().cpu())
    take = mag[:,-RANK:] > mag[:,-1:]*1.e-8
    assert (mag[:,-1:] > 0).all()
    # If deficient do not invent arbitrary dimensions at the bottom.
    scale = take/mag[:,-RANK:].clamp(min=1.e-12).sqrt()
    read = (vec[:,:,-RANK:]*scale[:,None,:]).to(hidden.device)
    u = hidden.double()@read
    obs = u[:,:SEEN]
    metric = obs.transpose(-2,-1)@obs
    err = (metric.cpu()-torch.diag_embed(take.double())).abs().amax().item()
    return u.float(),take.sum(-1),err


def save_stage(folder,exam,rule,seed,i):
    with np.load(folder/f'bank{i}.npz') as f:
        x,b = tensor(encode(f['y'])),f['b']
    assert len(x)==TRAIN
    bank = collect((x,b),exam,rule,seed,512,max(SIZES))
    layers = []
    for m in SIZES:
        fields = torch.cat([diff(pack(h,m)) for h in bank])
        u,d,res = axes(fields)
        # A second whitening on loading removes the remaining small error.
        assert res<.002, (m,res,d)
        layers.append((u.view(3,len(METHODS),STATES,RANK).cpu().numpy(),
                       d.numpy().reshape(3,-1),res))
    a,r,e = zip(*layers)
    path = folder/f'space{i}.npz'
    np.savez(path,features=a,ranks=r,residual=e)


def build(work,n,k,rule):
    folder = Path(work)/'chain'/str(n)/str(k)
    with np.load(folder/'probe.npz') as f:
        exam = tensor(encode(f['y']))
    seeds = np.random.SeedSequence([501052,n,k]).generate_state(HOPS+1)
    start = time.perf_counter()
    for i,seed in enumerate(seeds):
        save_stage(folder,exam,rule,seed,i)
        if k==1:
            print(n,k,i,round(time.perf_counter()-start,2),flush=True)
    print(n,k,round(time.perf_counter()-start,2),flush=True)


if __name__=='__main__':
    work = Path(sys.argv[1])
    rule = rules(work)
    for v in map(int,sys.argv[2:]):
        build(work,*divmod(v,1000),rule)
