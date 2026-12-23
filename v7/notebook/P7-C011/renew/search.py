"""Look for unaided recurrence in the facts model, starting with visible motion after 256 changes."""
from rings import *


def watch(z,w,ids,n=4096):
    _,J,X,U=find(z,w)
    step=create_map(J,X)
    a=np.broadcast_to(np.vstack([np.eye(3),O]),(len(ids),4,3)).copy()
    last=np.zeros((len(ids),4,3),dtype=int)-1
    cycle=[]
    keep=np.ones((len(ids),4),dtype=bool)
    history=[]
    for i in range(n):
        if i>=n-1536:
            history.append(a)
        k=np.where(keep[:,:,None]&(a==1.))
        for x,start,j in zip(*k):
            if last[x,start,j]>=0:
                if i>last[x,start,j]+1:
                    cycle.append((ids[x],start,j,i-last[x,start,j],last[x,start,j]))
                keep[x,start]=False
            last[x,start,j]=i
        a=step(a)
    print('reset',len(cycle),cycle[:4],flush=True)
    h=np.stack(history)
    motion=abs(a-h[-1]).max(2)
    diff=abs(h-a).max(3)
    moved=motion>.000001
    if moved.any():
        print('movers',moved.sum(),'closest',diff.min(0)[moved].min(),flush=True)
        found=np.where((diff.min(0)<1e-8)&moved)
        print('returns',[(ids[x],s,len(h)-diff[:,x,s].argmin(),motion[x,s]) for x,s in zip(*found)][:8],flush=True)


def screen(data):
    keys,g=collection(BASE/'tables'/'offices.npz')
    for panel,sel in data.loc[(data.still>1e-4)&(data.rule=='facts')].groupby('panel'):
        z,rules=supply(g,panel.split('.'))
        ix=sel.key.to_numpy()-KEY
        print(panel,len(ix),flush=True)
        watch(z[ix],rules['facts'][ix],keys[ix])


if __name__=='__main__':
    screen(pd.read_csv(Path(sys.argv[1])/'rings.csv'))
