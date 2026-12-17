"""Independent inventions and independent neural cohorts under each prize."""
from currents import *
from council import collect, tensor, encode, assess, diff, REG, METRICS, ALT, RUNS
from council import torch, pack, kernel, cka, moments, STUDY, EVAL
import time


def score(work,n,k):
    d=work/'rebuild'/str(n)/str(k)
    params=invent(d,n,k)
    with np.load(d/'cases.npz') as f:
        # Keep the first 256 clients separate from 2,048 holdout decisions.
        pos=np.r_[np.arange(STUDY),np.arange(1024,1024+EVAL)]
        exam=tensor(encode(f['y'][pos]))
        customers=tensor(f['cash'][pos,:96])
    seeds=np.random.SeedSequence([584222,n,k]).generate_state(2)
    cohorts=[]
    signals=[]
    for i,seed in enumerate(seeds):
        y,raw=teach(d,params,i)
        h,z=collect((tensor(encode(y)),raw),exam,None,seed,512,max(RUNS),scalar=True)
        signs=diff(z)[...,0]
        if i==0:
            torch.testing.assert_close(signs[:,5],signs[:,6],atol=.00005,rtol=.00005)
        signals.append(signs.cpu().numpy())
        cohorts.append(h)
    a,b=cohorts
    # Use the existing assessment and take the cross vs victory slice.
    # The other, unused cross slots would have different meanings here.
    study=[]
    for u,v in zip(a,b):
        cells=[]
        for m in (1,16):
            test=assess(u,v,customers,m)[:,0]
            cells.append(test)
        study.append(cells)
    metrics=np.stack(study)
    assert metrics.shape==(3,2,len(REG),len(METHODS),len(METRICS))
    assert np.isfinite(metrics).all()
    np.testing.assert_allclose(metrics[:,:,:,0,:3],metrics[:,:,:,0,8:11],atol=2.e-5)
    np.savez(d/'invent.npz',metrics=metrics,pred=signals,w=export(params))


def export(params):
    # No guidance about reward polarity or names is passed to another run.
    np.testing.assert_allclose(np.linalg.norm(params,axis=2),1.,atol=1.e-10)
    return params


if __name__=='__main__':
    work=Path(sys.argv[1])
    for v in map(int,sys.argv[2:]):
        n,k=divmod(v,1000)
        start=time.perf_counter()
        score(work,n,k)
        print(v,round(time.perf_counter()-start,2),flush=True)
