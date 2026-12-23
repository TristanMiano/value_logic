"""Endogenous prices, rare-lineage teaching and extinction. Every history continues via
equal continuation when all have fallen short. Also record absorbing survival."""
from sandbox import *
from sample import table,save
import pandas as pd

# Protocol switches, one per independent calendar unless paired by key.
# Select, hand down late, source, mode, zero repair initial, pool prices,
# borrow, recombine, maintenance, fee, number of rehearsals.
SCENES={
    'own':(1,1,ACCEPT,0,0,0,0,0.,18.,.34,2),
    'twin':(1,1,TWINS,0,0,0,0,0.,18.,.34,2),
    'own_pool':(1,1,ACCEPT,0,0,1,0,0.,18.,.34,2),
    'twin_pool':(1,1,TWINS,0,0,1,0,0.,18.,.34,2),
    'own_flat':(1,1,ACCEPT,0,0,2,0,0.,18.,.34,2),
    'twin_flat':(1,1,TWINS,0,0,2,0,0.,18.,.34,2),
    'plain':(1,1,ACCEPT,0,1,0,0,0.,18.,.34,2),
    'plain_off':(1,1,ACCEPT,9,1,0,0,0.,18.,.34,2),
    'plain_lock':(1,0,LOCK,0,1,0,0,0.,18.,.34,2),
    'plain_early':(1,0,ACCEPT,0,1,0,0,0.,18.,.34,2),
    'plain_rand':(1,1,RANDOM,0,1,0,0,0.,18.,.34,2),
    'plain_equal':(0,1,ACCEPT,0,1,0,0,0.,18.,.34,2),
    'plain_twin':(1,1,TWINS,0,1,0,0,0.,18.,.34,2)
}


@njit(**FAST)
def start0(key,n,strip):
    pop,tag=founders(8800000+key,n)
    if strip:
        for i in range(n):
            for j in range(2):
                for k in range(H+1):
                    # No readout of access, upgrade decisions, or current repair level.
                    pop[i,j,k*F+3]=0.
                    pop[i,j,k*F+7]=0.
            for k in range(1,H+1):
                pop[i,0,k*F]=0.
            pop[i,0,0]=max(.30,pop[i,0,0])
    return pop,tag


@njit(**FAST)
def tend(net,remain,food=.8,fee=.2,level=0.):
    y=np.zeros(F)
    y[11]=1.
    y[7]=level
    y[8]=remain
    y[0]=-fee
    y[3]=min(.62,1.-level)
    with_repair=judge(net,y)
    y[3]=0.
    alone=judge(net,y)
    y[0]=food
    work=judge(net,y)
    # Upgrade right over certain food, direct positive reward, strictly pro-food.
    return 1.*(with_repair>work),1.*(with_repair>alone),1.*(work>alone)


FIELDS=('income','survival','blue','gold','repair','paid','mass','too_few','dead','reprice','teaching',
        'dawn','dusk','bear','effect','prefer_food','skew','shadow','office','live_gain','opportunity','safe',
        'switches','stock','widow','heaviest','kneel','lowShare','quoted','ancestry')


@njit(**FAST)
def track(key,n,gmax,select,late,choice,mode,strip,price,peer,cross,need,fee,runs):
    pop,tag=start0(key,n,strip)
    st=np.array([3.,3.])
    seed=2*(4500000+key*1200)
    path=np.zeros((gmax,len(FIELDS)))
    line=np.arange(n)
    for g in range(gmax):
        base=st.copy()
        if price==1:
            base[:]=st.mean()
        if price==2:
            base[:]=3.
        facts,post,crop=life(seed+2*g,pop,tag,base,choice,mode,runs,fee,1.,peer,1.10,need)
        mass=facts[:,2].copy()
        p=path[g]
        p[0]=facts[:,3].mean()
        p[1]=facts[:,1].mean()
        p[2],p[3]=crop[0],crop[1]
        p[4]=facts[:,8].mean()
        p[5]=facts[:,10].mean()
        p[6]=mass.mean()
        p[7]=min(crop[0],crop[1])<.20
        p[8]=mass.sum()==0.
        # Windfall with the same total supply and the same actual actions.
        # The posted high price always exceeds the low.
        # Even at 6*3.65 prior supply, 1.48/4.1755 > .19.
        demand=(1.48*facts[:,5]+.19*facts[:,6])
        receipt=facts[:,4]+1.1*facts[:,7]+demand/(1.+.145*st.mean())
        p[9]=receipt.max()>need
        p[10]=facts[:,16].mean()
        for i in range(n):
            early,b,c=tend(pop[i,0],1.)
            end,b0,c0=tend(pop[i,0],0.)
            p[11]+=early/n
            p[12]+=end/n
            p[13]+=early*c/n
            p[14]+=b/n
            p[15]+=c/n
            p[16]+=skew(pop[i,0])/n
            p[17]+=tend(post[i],1.)[0]/n
        p[18]=facts[:,17].mean()
        p[19]=facts[:,30].mean()
        p[20]=facts[:,21].mean()
        p[21]=facts[:,9].mean()
        p[22]=facts[:,12].mean()
        p[23]=st.mean()
        p[24]=min(st[0],st[1])<.20
        p[25]=mass.max()/max(1.e-10,mass.sum())
        p[26]=receipt.mean()-facts[:,3].mean()
        p[27]=facts[:,7].mean()
        p[28]=facts[:,19].mean()
        p[29]=len(np.unique(line))
        pop,tag,parent=birth(seed+2*g+1,pop,tag,post,mass,select!=0,late!=0,.146,cross)
        line=line[parent]
        st=crop
    return path,pop,tag,st,line


@njit(cache=True,parallel=True)
def batch(keys,n,gmax,select,late,choice,mode,strip,price,peer,cross,need,fee,runs):
    m=len(keys)
    a=np.empty((m,gmax,len(FIELDS)))
    b=np.empty((m,n,2,SIZE))
    c=np.empty((m,n),np.int64)
    d=np.empty((m,2))
    e=c.copy()
    for i in prange(m):
        a[i],b[i],c[i],d[i],e[i]=track(keys[i],n,gmax,select,late,choice,mode,strip,price,peer,cross,need,fee,runs)
    return a,b,c,d,e


def audit_paths(paths):
    step=paths.shape[1]
    loss=paths[:,:,8]>0.
    present=1.-np.maximum.accumulate(loss.astype(float),axis=1)
    first=np.argmax(loss,axis=1)
    failed=loss.any(axis=1)
    lead=np.arange(len(paths))
    o=pd.DataFrame(paths[:,-min(step//4,40):].mean(axis=1),columns=FIELDS)
    o['fatal']=failed*1.
    o['tenure']=present.mean(axis=1)
    o['dominant_at_loss']=failed*paths[lead,first,7]
    o['dominant_before']=failed*paths[lead,first,24]
    o['rescued']=failed*paths[lead,first,9]
    o['disaster_age']=np.where(failed,first,step)
    o['years_expected']=(paths[:,:,0]*present).mean(axis=1)
    o['secured_dawn']=o.dawn*(~failed)
    o['majority']=(o.dawn>.5)*1.
    o['repaired']=o.repair>4.
    return o


def search(keys,dest,arms,steps=60,n=64):
    dest=Path(dest)
    dest.mkdir(exist_ok=True,parents=True)
    numba.set_num_threads(min(10,numba.config.NUMBA_NUM_THREADS))
    start=time.monotonic()
    all_data=[]
    for arm in arms:
        parts=batch(np.asarray(keys),n,steps,*SCENES[arm])
        a,b,c,d,e=parts
        if SCENES[arm][4]:
            assert not np.any(a[:,0,11:15])
        if SCENES[arm][5]==1:
            assert np.max(abs(a[:,:,26]))<1.e-9
        np.savez(dest/(arm+'.npz'),keys=keys,paths=a,cov=b,tag=c,crop=d,line=e)
        frame=audit_paths(a)
        frame.insert(0,'key',keys)
        frame.insert(1,'arm',arm)
        print(arm,round(time.monotonic()-start,1),
              *np.round(frame[['income','repair','dawn','dusk','bear','fatal','rescued']].mean().values,4),flush=True)
        all_data.append(frame)
    tab=pd.concat(all_data)
    save(tab,dest/'stats.csv')
    save(tab.drop(columns=['key']).groupby('arm',as_index=False).mean(),dest/'means.csv')
    return tab


if __name__=='__main__':
    search(np.arange(20,60),sys.argv[1],list(SCENES))
