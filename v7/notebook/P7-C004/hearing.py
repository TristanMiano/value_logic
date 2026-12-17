"""Independent physical probes. Each compares actual continuations of a legal offer."""
from pathlib import Path
import sys
import numpy as np
from games import sample,keys
from tunnel import replay,GRADES,slots,ROUNDS

PANEL=128
LIMIT=32
TRIALS=6
SIZE=PANEL*LIMIT


def sample_offers(work,n,k):
    d=work/'tunnel'/str(n)/str(k)
    outer,secret,mapping=slots(n,k)
    with np.load(d/'probe.npz') as a:
        assert (a['flip']==mapping).all()
        seen=set(keys(a['x']).tolist()+keys(a['y']).tolist())
    for j in range(ROUNDS):
        with np.load(d/f'bank{j}.npz') as h:
            seen.update(keys(h['y']).tolist())
    seeds=np.random.SeedSequence([48104,n,k]).generate_state(2)
    x,a,y,z,t,_=sample(n,SIZE+512,TRIALS,3,int(n*n*.64),int(seeds[0]))
    token=np.column_stack([keys(x),keys(y).reshape(-1,2)])
    ix=[]
    for u,row in enumerate(token.tolist()):
        if seen.isdisjoint(row):
            seen.update(row)
            ix.append(u)
        if len(ix)==SIZE:
            break
    assert len(ix)==SIZE
    x,a,y,z=x[ix],a[ix],y[ix],z[ix]
    q,_=replay(x,y,mapping,TRIALS,int(seeds[1]))
    def observe(board):
        end=board.reshape(*board.shape[:3],-1)[...,outer]
        return (end==1).sum(-1)
    record=np.stack([observe(state) for state in [z,q]])
    y=y.reshape(SIZE,2,n*n)
    for f,idx in enumerate([outer,secret]):
        values=y[:,:,idx]
        low=(values==1).sum(-1)
        high=4-(values==-1).sum(-1)
        assert (record[f]>=low[...,None]).all()
        assert (record[f]<=high[...,None]).all()
    # A more informative physical sensor still returns only one bit.
    # Was any occupied original corner overwritten?
    initial=y[...,outer]
    flags=[]
    for board in (z,q):
        forecast=board.reshape(*board.shape[:3],-1)[...,outer]
        outcome=np.any((initial[:,:,None]!=0)&(initial[:,:,None]!=forecast),axis=-1)
        flags.append(outcome)
    assert not flags[0].any()
    assert (flags[1] | ((record[1]>=(initial==1).sum(-1)[...,None])
                       & (record[1]<=4-(initial==-1).sum(-1)[...,None]))).all()
    np.savez(d/'hearing.npz',y=y,result=record,outer=outer,labels=secret,detail=flags)


if __name__=='__main__':
    for v in map(int,sys.argv[2:]):
        sample_offers(Path(sys.argv[1]),*divmod(v,1000))
        print(v,flush=True)
