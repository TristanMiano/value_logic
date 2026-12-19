"""Fit a distinct value network in each world, regime and repetition.

The simulator supplies expected receipts at a visit and noisy continuation
samples. It never supplies the two reward components to the trainer separately.
"""
import argparse
import time
from pathlib import Path
import torch
from ferry import X, N, DRAWS, worlds, schedules, np

# Sample identifiers specify (closed-form payment rule, rate, exchange flag).
REGIMES = [('mixed', h, False) for h in (.09,.34,.59,.26,.42)] + [
    ('mixed', h, True) for h in (.05,.85)] + [
    ('end',.34,False), ('end',.85,True), ('flow',.85,True),
    ('twin',.85,True)]
CHECK = (40, 160, 640)


def experiment(keys, regimes, width, reps, master, device='cuda', samples=4):
    w = worlds(keys)
    t = time.perf_counter()
    torch.set_num_threads(1)
    torch.manual_seed(master)
    torch.use_deterministic_algorithms(True)
    def array(x, dtype=torch.float32):
        return torch.as_tensor(x, device=device, dtype=dtype)
    def expand(z):
        return np.repeat(np.stack(z,axis=1),reps,axis=1).reshape(-1,*z[0].shape[1:])
    def numpy(x):
        return x.detach().cpu().numpy().reshape(len(keys),len(regimes),reps,*x.shape[1:])
    i, y = zip(*(schedules(w,h,k,a) for k,h,a in regimes))
    idx = array(expand(i),torch.long)
    B = len(idx)
    target = array(expand(y))
    discount = 1-array(np.tile(np.repeat([z[1] for z in regimes],reps),len(keys)))[:,None]
    x = array(X)[None].expand(B,-1,-1).contiguous()
    params = []
    for d,e in [(6,width),(width,width),(width,1)]:
        wt = torch.empty(B,d,e,device=device).normal_(0,(1./d)**.5)
        params.extend([wt.requires_grad_(),torch.zeros(B,1,e,device=device,requires_grad=True)])
    u,b,v,c,q,f = params
    opt = torch.optim.Adam(params, lr=.014, fused=device=='cuda')
    out = {}
    for it in range(1,max(CHECK)+2):
        h1 = torch.relu(x @ u + b)
        h2 = torch.relu(h1 @ v + c)
        z = (h2 @ q + f).squeeze(2)
        z = z-z.mean(1,keepdims=True)
        if it-1 in CHECK:
            out['v'+str(it-1)] = numpy(z)
            for tag,hidden in [('a',h1),('b',h2)]:
                out[tag+str(it-1)] = numpy(hidden)
        if it>max(CHECK):
            break
        with torch.no_grad():
            take = torch.randint(DRAWS,(B,N,samples,1),device=device)
            dest = idx.gather(2,take.expand(-1,-1,-1,2))
            cont = z.gather(1,dest.reshape(B,-1)).reshape_as(dest)
            rhs = target + discount*cont.amax(3).mean(2)
            rhs = rhs-rhs.mean(1,keepdims=True)
        if it==121 or it==401 or it==561:
            for g in opt.param_groups:
                g['lr'] *= .35
        loss = ((z-rhs)**2).sum()/N
        opt.zero_grad(set_to_none=True)
        loss.backward()
        opt.step()
    assert np.isfinite(out['v640']).all()
    print(len(keys), 'worlds', B, 'nets', width, 'width', round(time.perf_counter()-t,2),'s',flush=True)
    return out


def train(work, groups, widths, n, first, reps, master, batch, device):
    work.mkdir(exist_ok=True,parents=True)
    for width in widths:
        for j in range(0,n,batch):
            p = work/f'net{width}_{j}.npz'
            regimes = [REGIMES[i] for i in groups]
            keys = np.arange(first+j,first+min(n,j+batch))
            seed = np.random.SeedSequence([master,width,j]).generate_state(1)[0]
            data = experiment(keys,regimes,width,reps,int(seed),device)
            np.savez(p,keys=keys,groups=groups,**data)


if __name__ == '__main__':
    ap = argparse.ArgumentParser()
    ap.add_argument('work',type=Path)
    ap.add_argument('--n',type=int,default=12)
    ap.add_argument('--first',type=int,default=0)
    ap.add_argument('--reps',type=int,default=4)
    ap.add_argument('--master',type=int,default=601)
    ap.add_argument('--batch',type=int,default=12)
    ap.add_argument('--device',default='cuda')
    ap.add_argument('--groups',nargs='+',type=int,default=list(range(len(REGIMES))))
    ap.add_argument('--widths',nargs='+',type=int,default=[8,32,96])
    train(**vars(ap.parse_args()))
