"""Teach separately under the two rules with shared random training choices."""
from shelves import *
from tunnel import ROUNDS
import time


def fit(work,n,k):
    folder=work/'tunnel'/str(n)/str(k)
    with np.load(folder/'probe.npz') as f:
        exam=tensor(encode(f['y']))
    seeds=np.random.SeedSequence([484009,n,k]).generate_state(ROUNDS)
    for i,seed in enumerate(seeds):
        with np.load(folder/f'bank{i}.npz') as f:
            x,goal=tensor(encode(f['y'])),f['goal']
        hidden,read=collect((x,goal),exam,None,seed,512,max(SIZES),scalar=True)
        preds=diff(read)[...,0].cpu().numpy()
        assert preds.shape==(16,10,STATES)
        arrays=[]
        for m in SIZES:
            fields=torch.cat([diff(pack(h,m)) for h in hidden])
            u,d,res=axes(fields)
            assert res<.002
            arrays.append((u.view(3,11,STATES,RANK).cpu().numpy(),d.numpy().reshape(3,-1)))
        features,ranks=zip(*arrays)
        np.savez(folder/f'space{i}.npz',features=features,ranks=ranks,pred=preds)


if __name__=='__main__':
    for job in map(int,sys.argv[2:]):
        a=time.perf_counter()
        fit(Path(sys.argv[1]),*divmod(job,1000))
        print(job,round(time.perf_counter()-a,1),flush=True)
