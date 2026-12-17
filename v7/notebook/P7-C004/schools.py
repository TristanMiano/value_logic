"""New samples at each transfer of a priority. Exclude the fixed archive at every stage."""
from pathlib import Path
import numpy as np
import sys
import time
from games import keys, sample
from prizes import basis, schedules, targets, beneficiaries


TRAIN = 16384
HOPS = 12
SEEN = 1024
FUTURE = 2048
STATES = SEEN+FUTURE


def new(work,n,k):
    folder = Path(work)/'chain'/str(n)/str(k)
    folder.mkdir(parents=True,exist_ok=True)
    seeds = np.random.SeedSequence([704138,n,k]).generate_state(2+HOPS)

    def collect(seed,count,completions,ban):
        draws = sample(n,count+256,completions,3,int(n*n*.64),int(seed),0,0,-1)
        x,a,y,z,t,p = draws
        labels = np.column_stack([keys(x),keys(y).reshape(-1,2)])
        keep = []
        for i,line in enumerate(labels.tolist()):
            if ban.isdisjoint(line):
                ban.update(line)
                keep.append(i)
            if len(keep)==count:
                break
        assert len(keep)==count
        return x[keep],a[keep],y[keep],z[keep],t[keep],keep[-1]+1-count

    cases = set()
    x,a,y,z,t,miss = collect(seeds[0],STATES,16,cases)
    tests = schedules(n,k,12,trial=1730827)
    unit = beneficiaries(z[:SEEN],t[:SEEN],tests)
    cash = targets(z,t,tests,unit)[:,:,:96]
    np.savez(folder/'probe.npz',x=x,a=a,y=y,b=basis(x,y,z,t),cash=cash,reject=miss)
    for i,s in enumerate(seeds[1:]):
        x,a,y,z,t,count = collect(s,TRAIN,4,cases.copy())
        np.savez(folder/f'bank{i}.npz',y=y,b=basis(x,y,z,t),reject=count)


if __name__=='__main__':
    for v in map(int,sys.argv[2:]):
        start = time.perf_counter()
        new(sys.argv[1],*divmod(v,1000))
        print(v, round(time.perf_counter()-start,2),flush=True)
