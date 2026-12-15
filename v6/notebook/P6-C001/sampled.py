"""Development of training from sample-level decisions and/or money.

Use the same affine evidence and independent-per-world batching as market.py.
All observations belong to the original training domain. No held labels,
subtask features, signs or extra prices are exposed as inputs to the critic.
"""
from pathlib import Path
import argparse
from dataclasses import dataclass
import numpy as np

from market import rng, rotation, inputs, rates, Spec, W, Fit, init_params, target
from market_tests import discover, market_test, single_change, graft


@dataclass(frozen=True)
class Mode:
    seed: int
    signal: str
    spread: float = 1.
    shift: float = 0.


def cases(seed, stream, n, spread=1., shift=0., held=False):
    """Return measurements, an independent query and one paired outcome."""
    v = inputs(seed, 1000+3*stream, n, held)
    v[:, :3] *= spread
    x = rates(v)
    w = W[0]
    z = rng(seed, 1001+3*stream)
    m = x @ w
    prior = (m+shift).clip(0,1)
    post = x[np.arange(n), z.choice(3, size=n, p=w)]
    realized = (z.random(n) < post).astype(float)
    other = (z.random(n) < m).astype(float)
    query = z.random(n)
    return v, prior, post, realized, other, query


def observed(case, signal):
    """Which one price and target are actually used in a regression update?"""
    v, prior, post, realized, other, k = case
    t = .5 + .5*v[:, 3]
    before = (prior>t).astype(float)
    after = (post>t).astype(float)
    signed = before - after
    if signal=="cash":
        y = -signed * (realized-t)
    elif signal=="unpaired":
        y = after*(realized-t) - before*(other-t)
    elif signal=="exact":
        y = target(v,W[:1])[:,0]
    elif signal=="settled":
        # A direct gross-value task.
        y = after*(realized-t)
    elif signal in ("change","half","ask"):
        v = v.copy()
        v[:,3] = 2*k-1
        a = {"change":k,"half":.5,"ask":(prior<=k).astype(float)}[signal]
        y = signed * ((t<=k).astype(float)-a)
    else:
        raise KeyError(signal)
    return v, y


def sample_train(modes, chunks=16, size=32768, batch=512, epochs=1, width=24,
                 peak=.007, scale=10., keep=(), device="cpu"):
    """Generate new data in blocks. Use one epoch unless otherwise declared."""
    import torch
    torch.set_num_threads(1)
    torch.backends.cuda.matmul.allow_tf32 = False

    def tensor(rows):
        return torch.as_tensor(np.stack(rows), dtype=torch.float32, device=device)

    assert size%batch==0
    specs = [Spec(mode.seed,"one","gross" if mode.signal=="settled" else "review")
             for mode in modes]
    ps = [tensor(col).requires_grad_()
          for col in zip(*(init_params(s,width) for s in specs))]
    u,b,a,c=ps
    opt = torch.optim.Adam(ps, lr=peak, fused=device=="cuda")
    rot = [rotation(mode.seed) for mode in modes]
    # A fixed, independent schedule within each data block, common across fits.
    order = rng(198,5)
    for h in range(chunks):
        raw = {}
        xx,yy=[],[]
        for mode,q in zip(modes,rot):
            key = (mode.seed,mode.spread,mode.shift)
            if key not in raw:
                raw[key] = cases(mode.seed,h,size,mode.spread,mode.shift)
            v,y = observed(raw[key],mode.signal)
            xx.append(v @ q)
            yy.append(y * scale)
        x = tensor(xx).reshape(len(xx),-1,batch,6).transpose(0,1).contiguous()
        y = tensor(yy).reshape(len(yy),-1,batch,1).transpose(0,1).contiguous()
        phase = max(0., (h+1)*2/chunks-1)
        opt.param_groups[0]["lr"] = peak*(.02+.98*np.cos(phase*np.pi/2)**2)
        for _ in range(epochs):
            for j in order.permutation(size//batch):
                opt.zero_grad(set_to_none=True)
                act = torch.relu(torch.bmm(x[j],u)+b[:,None,:])
                pred = torch.bmm(act,a)+c[:,None,:]
                ((pred-y[j])**2).mean((1,2)).sum().backward()
                opt.step()
        if h+1 in keep or h+1 == chunks:
            cpu = [p.detach().cpu().double().numpy() for p in ps]
            yield h+1, [Fit(s,q,U,B,A/scale,C/scale)
                        for s,q,(U,B,A,C) in zip(specs,rot,zip(*cpu))]


def variance(seed,n=131072):
    case=cases(seed,750,n)
    ans={}
    for signal in ("cash","change","half","ask","unpaired"):
        v,y=observed(case,signal)
        ans[signal]=np.mean((y-target(v,W[:1])[:,0])**2)
    return ans


def pilot(f):
    J,g = discover(f)
    score = market_test(f,J,g,n=2048)
    result = [score[k] for k in ("rms","job","report_acc","role_fraction")]
    if f.spec.task=="review":
        u=single_change(f,J,g,n=306)
        at=graft(f,g,n=48)
        result.extend([u["contrast"],at["raw"],at["ref"]])
    return result


def save(path, fits):
    np.savez_compressed(path, **{key: np.stack([getattr(f,key) for f in fits])
                                  for key in ("u","b","a","intercept")})


if __name__=="__main__":
    p = argparse.ArgumentParser()
    p.add_argument("--chunks",type=int,default=32)
    p.add_argument("--epochs",type=int,default=1)
    p.add_argument("--width",type=int,default=24)
    p.add_argument("--batch",type=int,default=512)
    p.add_argument("--n",type=int,default=5)
    p.add_argument("--scale",type=float,default=10.)
    p.add_argument("--signals",nargs="+",default=["cash","change","unpaired","exact"])
    p.add_argument("--save",type=Path)
    args=p.parse_args()
    print("Development label errors",variance(602),flush=True)
    modes=[Mode(s,r) for r in args.signals for s in range(603,603+args.n)]
    samples=sample_train(modes,chunks=args.chunks,epochs=args.epochs,
                         width=args.width,batch=args.batch,scale=args.scale,
                         keep=(args.chunks//2,))
    for j,fs in samples:
        print("chunks condition | price RMS, job, accuracy, roles, contrast, raw, anchored")
        for name in args.signals:
            print(j,name,np.mean([pilot(f) for f,m in zip(fs,modes) if m.signal==name],0).round(6),
                  flush=True)
    if args.save:
        save(args.save,fs)
