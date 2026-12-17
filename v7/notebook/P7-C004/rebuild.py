"""Independent communities, different teaching prizes, same or moved protection."""
from tunnel import *
import time

CASES=4096
AUX=2

def make_new(work,n,k):
    d=work/'rebuild'/str(n)/str(k)
    d.mkdir(parents=True,exist_ok=True)
    corners,fixed,mapping=slots(n,k)
    # A second mechanism, with equally many privileged locations.
    # Draw independently. Overlap and adjacency are possible.
    _,other,alternate=slots(n,k+10000)
    seed=np.random.SeedSequence([94601,n,k]).generate_state(15)
    exam=set()
    for i in range(5):
        count,reps=(STATES,16) if i==0 else (CASES,8) if i<3 else (TRAIN,4)
        x,a,y,z,t,_=sample(n,count+512,reps,3,int(n*n*.64),int(seed[3*i]))
        seen=exam if i==0 else exam.copy()
        ids=np.column_stack([keys(x),keys(y).reshape(-1,2)])
        which=[]
        for j,row in enumerate(ids.tolist()):
            if seen.isdisjoint(row):
                seen.update(row)
                which.append(j)
            if len(which)==count:
                break
        assert len(which)==count
        x,y=x[which],y[which]
        z,t=replay(x,y,mapping,reps,int(seed[3*i+1]))
        if i>=3:
            np.savez(d/f'train{i-3}.npz',y=y,b=labels(z,t))
            continue
        cost=schedules(n,k,12,trial=20401+i)
        def compare(q,u):
            prices=beneficiaries(q[:SEEN],u[:SEEN],cost)
            b=targets(q,u,cost,prices)
            return b[:,0]-b[:,1]
        cash=compare(z,t)
        if i==0:
            np.savez(d/'cases.npz',y=y,cash=cash,fixed=fixed,other=other,corners=corners)
        else:
            z2,t2=replay(x,y,alternate,reps,int(seed[3*i+2]))
            np.savez(d/f'community{i-1}.npz',y=y,cash=cash,alt=compare(z2,t2),
                     goal=labels(z,t))


if __name__=='__main__':
    for v in map(int,sys.argv[2:]):
        start=time.perf_counter()
        make_new(Path(sys.argv[1]),*divmod(v,1000))
        print(v,round(time.perf_counter()-start,2),flush=True)
