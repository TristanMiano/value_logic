"""Train the ordinary observable parameters in proposition 12.

m entries are independent means of the two Gaussian columns. Keep their
gradients in the original parameter units. The remaining contrasts have
identically zero updates. Draw them independently during evaluation.
"""
from pathlib import Path
import argparse
import torch
from licence import np, train_data, DIRECT

S=5**-.5
TAU=[0.,DIRECT]
N=256


def exposures(keys,hist,reps,seed):
    return np.stack([train_data(keys,hist,'ordinary',N,seed+r)
                     for r in range(reps)],axis=1).reshape(-1,N,5)


def coarse(x):
    return np.stack([x[...,0],x[...,1]+x[...,2],x[...,3]+x[...,4]],-1)


def learn(keys,hist,width,reps,rng,device):
    torch.set_num_threads(1)
    torch.use_deterministic_algorithms(True)
    n=len(keys)*reps
    def t(x):
        return torch.as_tensor(x,dtype=torch.float32,device=device)
    def pack(x):
        return t(np.concatenate([x]*2,0)).requires_grad_()
    shape=[3,width,width,1] if width else [3,1]
    pars=[]
    for k,(a,b) in enumerate(zip(shape,shape[1:])):
        w=rng.normal(size=(n,a,b))
        if k:
            w*=1/np.sqrt(a)
        else:
            w*=S
            w[:,1:]*=.5**.5
        pars.extend((pack(w),pack(np.zeros((n,1,b)))))
    def predict(x):
        for j in range(0,len(pars),2):
            x=x@pars[j]+pars[j+1]
            if j+2<len(pars):
                x=torch.tanh(x)
        return x[...,0]
    opt=torch.optim.Adam(pars,lr=.016,fused=device=='cuda')
    out={}
    def save(k):
        for i,x in enumerate(pars):
            out[f'p{i}_{k}']=x.detach().cpu().numpy().copy()
    save(0)
    for part,seed in enumerate([21347,23071]):
        data=exposures(keys,hist,reps,seed)
        assert np.all(data[...,1]==data[...,2]) and np.all(data[...,3]==data[...,4])
        x=t(np.tile(coarse(data),(2,1,1)))
        y=t(np.concatenate([data[...,0]+z*data[...,4] for z in TAU],axis=0))
        for j in range(400):
            if j==0 or j==300:
                opt.param_groups[0]['lr']=.016 if j==0 else .004
            yhat=predict(x)
            loss=((yhat-y)**2).sum()/N
            opt.zero_grad(set_to_none=True)
            loss.backward()
            # Each individual column gradient is exactly half the gradient
            # with respect to the column mean when the two inputs coincide.
            pars[0].grad[:,1:]*=.5
            opt.step()
            if j in (39,399):
                save(j+1+part*400)
    assert all(np.isfinite(v).all() for v in out.values())
    return out


def main(work,device='cuda',batch=12,reps=4,master=3605,widths=(0,16,64)):
    with np.load(Path(work)/'records.npz') as d:
        keys,hist=d['keys'],d['gains']
    for width in widths:
        for i in range(0,len(keys),batch):
            rng=np.random.default_rng([master,width,i,int(keys[0])])
            d=learn(keys[i:i+batch],hist[i:i+batch],width,reps,rng,device)
            np.savez(Path(work)/f's{width}_{i}.npz',keys=keys[i:i+batch],**d)
        print(width,flush=True)


if __name__=='__main__':
    ap=argparse.ArgumentParser()
    ap.add_argument('work')
    ap.add_argument('--widths',nargs='+',type=int,default=[0,16,64])
    ap.add_argument('--device',default='cuda')
    main(**vars(ap.parse_args()))
