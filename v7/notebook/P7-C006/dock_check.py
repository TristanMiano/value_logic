"""Independent CPU checks of local neural responses, estimators and ferry solver."""
import sys
from pathlib import Path
import torch
from dock_probe import Snapshot, sweep, BASE, X, worlds, np, Task, settings
from ferry import Bench, schedules, align, recover, unit


def check(file,sign):
    net=Snapshot(dict(np.load(file)),4096,0)
    for i in (0,11,33,40,61):
        x=torch.as_tensor(X[i],dtype=torch.float64)
        a=torch.as_tensor(net.a[0,i],dtype=torch.float64)
        # Match preactivation for active units. All inactive units have zero
        # change on this same input. This realizes the exact six-bit norm.
        par=[torch.zeros(6,len(a),dtype=torch.float64,requires_grad=True),
             a.clone().requires_grad_()]
        par.extend(torch.tensor(v[0],dtype=torch.float64,requires_grad=True)
                   for v in (net.c,net.d,net.e,net.f))
        def model(p):
            u,b,v,c,q,f=p
            return (torch.relu(torch.relu(x@u+b)@v+c)@q+f).squeeze()
        z=model(par)
        for t in (-2.75,.123,1.95):
            loss=(z-t).abs() if sign else (z-t)**2/2
            gs=torch.autograd.grad(loss,par,retain_graph=True)
            post=model([p-.005*g for p,g in zip(par,gs)])
            expected=net.change(t,clip='sign' if sign else None)
            assert abs(post.item()-z.item()-expected[0,i])<2e-6
    if sign:
        w=worlds(np.load(file)['keys'])
        r,u=settings(w,0)
        val,bad=sweep(net,r,u,np.random.default_rng(0),2048,noise=0)
        assert np.max(abs(val-u)[~bad])<.008
    print(file.name,'ok')


def solver():
    w=worlds(range(8))
    ds=[]
    for h in (.09,.34,.59):
        idx,y=schedules(w,h)
        t=Task(w,h)
        b=Bench(y,h,idx)
        assert np.max(abs(b.v-t.v))<1e-9
        assert np.max(abs(b.quality(w.u)-t.score(w.u)))<1e-8
        ds.append(recover((10*h+.2)*t.v+17,h,idx))
    lo,hi,b=align(np.stack(ds,1),(.09,.34,.59))
    assert not np.any(b)
    assert np.max(abs(unit(hi-lo)-w.u))<1e-8
    assert np.max(abs(unit(.59*lo-.09*hi)-unit(w.r)))<1e-8
    print('ferry ok')


if __name__=='__main__':
    solver()
    for sign in (False,True):
        check(Path(sys.argv[1])/('sign34_0.npz' if sign else 'learn34_0.npz'),sign)
