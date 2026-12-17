"""Alternate continuation at deployment. Match the existing test offers and prizes."""
from rebuild import *


def add(work,n,k):
    d=work/'rebuild'/str(n)/str(k)
    with np.load(d/'cases.npz') as f:
        y=f['y']
        expected=f['cash']
    seed=np.random.SeedSequence([94601,n,k]).generate_state(15)
    x,_,after,_,_,_=sample(n,STATES+512,16,3,int(n*n*.64),int(seed[0]))
    ids=np.column_stack([keys(x),keys(after).reshape(-1,2)])
    seen=set()
    which=[]
    for j,row in enumerate(ids.tolist()):
        if seen.isdisjoint(row):
            seen.update(row)
            which.append(j)
        if len(which)==STATES:
            break
    assert np.array_equal(y,after[which])
    price=schedules(n,k,12,trial=20401)
    def values(land,s):
        z,t=replay(x[which],y,land,16,int(s))
        b=targets(z,t,price,beneficiaries(z[:SEEN],t[:SEEN],price))
        return b[:,0]-b[:,1]
    if k<5:
        np.testing.assert_allclose(values(slots(n,k)[2],seed[1]),expected,atol=1.e-6)
    other=values(slots(n,k+10000)[2],seed[2])
    np.savez(d/'counterpart.npz',cash=other)


if __name__=='__main__':
    for v in map(int,sys.argv[2:]):
        add(Path(sys.argv[1]),*divmod(v,1000))
        print(v,flush=True)
