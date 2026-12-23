"""Two lives per family. Give the child the same adult's or the sibling's final criterion."""
from sandbox import *
from sample import save,table,MAIN
import pandas as pd


@njit(**FAST)
def panel_h(seed,pop,st,control,rep,draws,maintenance=18.,fee=.34,mode=0,kind=0):
    assert maintenance==18.
    # Repeat each family's two lives, identical starting information, conditional on current genes.
    # Summary row stores parent records [pair,2,9], and student outcomes [pair,3,7,5].
    # Policies along the second dimension of student are initial, A and B records.
    n=len(pop)
    logs=np.zeros((n*rep,2,10))
    student=np.zeros((n*rep,3,7,5))
    np.random.seed(seed)
    tasks=np.random.randint(1,2147483646,(n*rep,5))
    donor=np.random.randint(0,n,(n*rep,2))
    for i in range(n*rep):
        p=i%n
        crew,office=pop[p,0],pop[p,1]
        which=np.empty((3,SIZE))
        which[0]=crew
        for j in range(2):
            # Parent lives and locked copies receive identical day tickets.
            z=tasks[i,j]
            peer=kind==1
            q=pop[donor[i,j],0]
            a,last,_=family(z,crew,office,q,-1,st,control,mode,2,fee,1.,peer,1.1,maintenance)
            b,_,_=family(z,crew,office,q,-1,st,LOCK,mode,2,fee,1.,peer,1.1,maintenance)
            which[j+1]=last
            v=logs[i,j]
            v[0]=a[3]
            v[1]=a[2]
            v[2]=b[3]
            v[3]=a[10]
            v[4]=a[8]
            v[5]=a[16]
            v[6]=a[17]
            v[7]=a[13]
            v[8]=a[26] # sum of quotes on good B
            v[9]=a[1]
        np.random.seed(tasks[i,2])
        for _ in range(draws):
            r,h=tickets(0)
            wa,wb,pa,pb,va,vb=voyage(r,st,-1)
            for ix in range(7):
                alpha=.62
                m=mode
                bonus=1.1
                financial=1.
                if ix==1:  # Fully informed of the two route probabilities
                    m=5 if mode==0 else 7
                if ix==2:  # Printed prices in the worker's information
                    m=1
                if ix==3:  # No shelter bonus
                    bonus=0.
                if ix==4:  # Already perfect routes. Success guaranteed, known
                    pass
                if ix==5:  # Ignore all except sales at reward destination
                    financial=0.
                if ix==6:  # Remove the opportunity to buy access
                    alpha=0.
                for j in range(3):
                    c=which[j]
                    if j and np.array_equal(c,crew):
                        student[i,j,ix,:]=student[i,0,ix,:]
                        continue
                    if ix==4:
                        u=play(c,h[0],wa,wb,1.,1.,va,vb,7 if mode==1 else 5)
                    else:
                        u=play(c,h[0],wa,wb,pa,pb,va,vb,m,0.,alpha,bonus)
                    g=student[i,j,ix]
                    g[0]+=u[0] if financial else va*u[1]+vb*u[2]
                    g[1]+=u[7]
                    g[2]+=u[1]
                    g[3]+=u[2]
                    g[4]+=grade(office,u,va,vb,0.)
    return logs,student/draws


DIM=('cash','repair','blue','gold','value')
VARIANT=('same','truth','quote','no_pair','certain','sales','no_access')


def parse(logs,student):
    # Expected descendant shares conditional on both lives.
    old=student[:,0]
    recent=student[:,1:]
    diff=recent-old[:,None]
    weight=logs[:,:,1]
    empty=np.sum(weight)==0.
    freq=(weight/weight.sum() if not empty else np.full_like(weight,1./weight.size))
    avg=freq.mean(axis=1,keepdims=True)
    def accum(share):
        return (share[:,:,None,None]*diff).sum(axis=(0,1))
    live=accum(freq)
    equal=accum(avg)
    other=accum(freq[:,::-1])
    random=diff.mean(axis=(0,1))
    def part(w):
        if empty:
            return np.zeros_like(equal)
        return ((w[:,0]-w[:,1])[:,None,None]*(recent[:,0]-recent[:,1])).sum(axis=0)/(2.*weight.sum())
    raw=part(weight)
    base=part(np.maximum(0.,logs[:,:,2]-18.))
    caused=part(weight-np.maximum(0.,logs[:,:,2]-18.))
    assert np.allclose(raw,base+caused,rtol=0.,atol=1.e-10)
    assert np.max(np.abs(raw-(live-equal)))<2.e-9
    assert np.max(np.abs(other-(equal-raw)))<2.e-9
    res=dict(empty=float(empty),current=np.mean(logs[:,:,0]),lock=np.mean(logs[:,:,2]),
             live=np.mean(logs[:,:,0]-logs[:,:,2]),paid=np.mean(logs[:,:,3]),cost=np.mean(logs[:,:,7]),
             approval=logs[:,:,6].mean(),immediate=logs[:,:,5].mean(),alive=logs[:,:,9].mean())
    for k,name in enumerate(VARIANT):
        for key,arr in [('own',live),('coin',equal),('swap',other),('diff',raw),('school',random),('base',base),('caused',caused)]:
            for l,qty in enumerate(DIM):
                res[f'{key}_{name}_{qty}']=arr[k,l]
    return res


@njit(cache=True,parallel=True)
def lots(seeds,cov,st,ctl,rep,draws,kind):
    n,p=len(seeds),len(cov[0])
    logs=np.empty((n,p*rep,2,10))
    children=np.empty((n,p*rep,3,7,5))
    for i in prange(n):
        logs[i],children[i]=panel_h(seeds[i],cov[i],st[i],ctl,rep,draws,18.,.34,0,kind)
    return logs,children


def plan(source,keys,dest,rep=4,draws=12,extra=0):
    numba.set_num_threads(min(10,numba.config.NUMBA_NUM_THREADS))
    t0=time.monotonic()
    frames=[]
    seeds=np.array(keys)*1000+extra+38500000
    root=Path(dest)
    root.mkdir(parents=True,exist_ok=True)
    for name in ('initial','joint','heir','flex'):
        kind=int(name=='flex')
        if name=='initial':
            c=np.stack([founders(8800000+k,64)[0] for k in keys])
        else:
            ids,_,c,*_=read(source,name)
            assert np.array_equal(ids,keys)
        # One common test market for all families. Suppress lagged population feedback.
        market=np.full((len(keys),2),3.)
        for ctrl in (ACCEPT,RANDOM,MONEY):
            logs,children=lots(seeds,c,market,ctrl,rep,draws,kind)
            rows=[dict(key=k,arm=name,office=o,**parse(logs[i],children[i]))
                  for i,k in enumerate(keys) for o in [('vote','random','cash')[(ACCEPT,RANDOM,MONEY).index(ctrl)]]]
            frame=pd.DataFrame(rows)
            print(round(time.monotonic()-t0,1),name,rows[0]['office'],
                  *(round(float(frame[q].mean()),4) for q in
                  ('live','approval','own_same_cash','coin_same_cash','diff_same_cash',
                   'diff_certain_cash','diff_no_access_cash','diff_same_repair')),flush=True)
            frames.append(frame)
    d=pd.concat(frames,ignore_index=True)
    save(d,root/'samples.csv')
    save(d.drop(columns='key').groupby(['arm','office'],as_index=False).mean(),root/'pairs.csv')
    return d


if __name__=='__main__':
    plan(sys.argv[1],list(range(20)),sys.argv[2],rep=2,draws=8)
