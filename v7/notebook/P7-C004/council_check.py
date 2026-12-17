"""Check packed training against ordinary individual fits and real clone controls."""
import numpy as np
from council import collect, lessons, build, pack, tensor, torch, ridge, diff, WIDTH, T
from learn import fit,Class


def check():
    rng = np.random.default_rng(55477)
    seed = 16185
    x = tensor(rng.normal(size=(321,2,16)))
    y = rng.normal(size=(321,2,32)).astype('f')
    rules = {k:rng.normal(size=32).astype('f') for k in ('space','process','broad')}
    u = x[:81]
    ns,m,steps = 32,2,13
    batch = collect((x,y),u,rules,seed,steps,m,ns)
    rng = np.random.default_rng(seed)
    target = lessons(y,rules,rng)
    group = build(x,m,rng.integers(2**32),32)
    schedule = rng.integers(len(x),size=(steps,m,ns))
    result = 0.
    for j in range(m):
        for k in range(T):
            d = 32 if k==T-1 else 1
            model = Class(16,[WIDTH]*3,1,d,0)
            start = j*T+k
            values = [v[start:start+1] for v in group.export()]
            values[3],values[-1] = values[3][...,:d],values[-1][...,:d]
            model.assign(values)
            correct = target[:,:,k,:d][None]
            for z in fit(model,x,correct,(steps,),0,schedule=schedule[:,j],batch=ns,graph=False):
                hidden = model.features(u,(0,1,2))
                for h,v in zip(hidden[1:],batch):
                    result = max(result,abs(h[0]-v[j,k]).max().item())
    assert result<.0001, result
    v = diff(batch[1][0])
    clone = diff(pack(batch[1][:1].repeat(4,1,1,1,1),4))
    label = x[:36,0,:]-x[:36,1,:]
    for reg in (.15,18.75):
        ref = ridge(v[:,:36],label,v[:,36:],reg)
        control = ridge(clone[:,:36],label,clone[:,36:],4*reg)
        assert (ref-control).abs().max()<1.e-5
    print('Max absolute difference',result,'clones OK')


if __name__=='__main__':
    check()
