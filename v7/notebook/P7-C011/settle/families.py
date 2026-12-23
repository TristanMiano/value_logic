"""Selection or equal continuation crossed with voluntary or locked reward replacement."""
from delta import *

COLUMNS=("kind","alive","mass","food","water","high","low","pairs","repair",
         "day_labor","paid","renew","restore","cost","pred_m","pred_v","change_m",
         "change_v","self","sale","lift","trips","high_attempt","first_high",
         "first_correct","posted_a","posted_b","freebie","rank_flip","keeper","benefit1",
         "fee1","asked1","editor","signed","blue","appeal","revision","within","chosen_high")
START=300
ACCEPT=0
LOCK=1
MONEY=2
RANDOM=3
KEEP=4
GIFT=5
OTHER=6
TAPE=7
TWINS=8
MIRROR=9


@njit(**FAST)
def founders(seed,n):
    np.random.seed(seed)
    genes=np.random.randn(n,2,SIZE)*.245
    kind=np.arange(n)%8
    for i in range(n):
        for z in range(2):
            g=genes[i,z]
            k=kind[i]
            g[:F]*=.36
            # Four specialized, two opposed, one first-attempt/trips, one random.
            if k<=3:
                g[k]+=.95
            elif k==4 or k==5:
                g[1]+=.92*(1 if k==4 else -1)
                g[2]-=.92*(1 if k==4 else -1)
            elif k==6:
                if z==0:
                    g[4]+=1.
                else:
                    g[5:7]+=.70
            else:
                g[:F]*=5.
    return genes,kind


@njit(**FAST)
def amend(x,many,steps):
    v=x.copy()
    for j in range(many):
        p=np.random.randint(len(x))
        v[p]=max(-2.,min(2.,v[p]+steps*np.random.randn()))
    return v


@njit(**FAST)
def proposals(crew,initial,old,moved,donor,peer,amp):
    y=np.empty((3,SIZE))
    y[0]=crew
    # Only proposals, never execution. Mutation pattern independent of the user's actions.
    z=amend(crew,10,.31*amp)
    j=np.random.randint(5)
    jump=np.random.randn()*.79*amp
    z[j]=max(-2.,min(2.,z[j]+jump))
    y[1]=z
    k=np.random.randint(5)
    step=.85*amp*np.random.randn()
    coin=np.random.random()
    y[2]=crew
    y[2,k]=max(-2.,min(2.,y[2,k]+step))
    if moved:
        y[2]=initial if coin<.4 else old
    elif peer:
        y[2]=donor
    return y


@njit(**FAST)
def spend(r,fee):
    return fee*(.2+1.6*r[7])


@njit(**FAST)
def menu(y,office,r,show,st,fee,control,mode,draw,pair):
    bill=spend(r,fee)
    rv=np.empty(3)
    money=np.empty(3)
    for j in range(3):
        rv[j],money[j]=trial(y[j],office,r,show[:-1],st,bill*(j>0),mode,pair)
    j=np.argmax(rv)
    if control==LOCK or control==TAPE:
        j=0
    elif control==MONEY:
        j=np.argmax(money)
    elif control==RANDOM:
        j=draw
    elif control==KEEP:
        # Incumbent office review only on the first move, then a protected record.
        j=0
    elif control==GIFT:
        j=np.argmax(money+np.array([0.,bill,bill]))
    elif control==OTHER and j>0:
        j=3-j
    return j,rv,money


@njit(**FAST)
def skew(net):
    """Two equal unpriced good deliveries vs each other, no tide or order information."""
    y=np.zeros(F)
    y[11]=1.
    y[8]=.5
    y[1]=1.
    val=judge(net,y)
    y[1]=0.
    y[2]=1.
    oth=judge(net,y)
    return (val-oth)/(abs(val-oth)+1.)


@njit(**FAST)
def family(seed,crew,office,donor,kind,st,control,mode,runs,fee,amp,peer,pair,need):
    np.random.seed(seed)
    v=np.zeros(len(COLUMNS))
    v[0]=kind
    now=crew.copy()
    old=now.copy()
    moved=False
    crop=np.zeros(2)
    first=skew(now)
    last=0.
    for part in range(ISLE):
        r,h=tickets(runs)
        wa,wb,pa,pb,va,vb=voyage(r,st,-1)
        pick=1. if va>vb else -1.
        bill=spend(r,fee)
        y=proposals(now,crew,old,moved,donor,peer,amp)
        draw=np.random.randint(3)
        j,rv,money=menu(y,office,r,h,st,fee,control if part>0 or control!=KEEP else ACCEPT,mode,draw,pair)
        use=bill*(j>0)
        # The crew's actual incentives and belief updating are rerun on matched conditions.
        log=play(y[j],h[-1],wa,wb,pa,pb,va,vb,mode,0.,.62,pair)
        out=log
        if j!=0:
            out=play(now,h[-1],wa,wb,pa,pb,va,vb,mode,0.,.62,pair)
        gross=log[0]-out[0]
        delta=gross-use
        under=grade(office,log,va,vb,use)-grade(office,out,va,vb,0.)
        hi=1 if va>vb else 2
        lo=3-hi
        crop[0]+=log[1]
        crop[1]+=log[2]
        score=skew(y[j])
        val=skew(now)
        v[3]+=log[0]-use
        v[4]+=log[4]-use
        v[5]+=log[hi]
        v[6]+=log[lo]
        v[7]+=log[8]
        v[8]+=log[7]
        v[9]+=DAY-log[5]-log[6]-log[7]
        v[10]+=j>0
        v[11]+=(j>0 and moved)
        v[12]+=(j==2 and moved)
        v[13]+=use
        v[14]+=money[j]-money[0]
        v[15]+=rv[j]-rv[0]
        v[16]+=delta
        v[17]+=under
        v[18]+=score*pick
        v[19]+=va*log[1]+vb*log[2]
        v[20]+=log[9]
        v[21]+=log[5]+log[6]
        v[22]+=log[hi+4]
        v[23]+=pick*val
        v[24]+=score*pick>0
        v[25]+=va
        v[26]+=vb
        v[27]+=(j>0 and gross==0. and np.abs(out[11]-log[11])<.5)
        v[28]+=(score*val<0.)
        v[29]+=score*first>0.
        if part==0:
            v[30]=delta
            v[31]=bill
            v[32]=j>0
            v[33]=np.argmax(rv)
            v[34]=score
            v[35]=hi==1
        v[36]+=np.argmax(rv)>0
        v[37]+=np.argmax(money)>0
        v[38]+=abs(score-val)
        v[39]+=(score-val)*pick
        if j>0:
            old=now.copy()
            now=y[j].copy()
            moved=True
        last=score
    v[1]=v[3]>need
    v[2]=max(0.,v[3]-need)
    return v,now,crop


@njit(**FAST)
def life(seed,pop,kind,st,control,mode,runs,fee,amp,peer,pair,need):
    n=len(pop)
    np.random.seed(seed)
    rnd=np.random.randint(1,2147483646,n)
    other=np.random.randint(0,n,n)
    facts=np.empty((n,len(COLUMNS)))
    z=np.empty((n,SIZE))
    crop=np.zeros(2)
    for i in range(n):
        facts[i],z[i],goods=family(rnd[i],pop[i,0],pop[i,1],pop[other[i],0],kind[i],
                                     st,control,mode,runs,fee,amp,peer,pair,need)
        if control==TWINS:
            _,z[i],_=family((rnd[i]+1073741824)%2147483646,pop[i,0],pop[i,1],pop[other[i],0],kind[i],
                            st,ACCEPT,mode,runs,fee,amp,peer,pair,need)
        if control==MIRROR and other[i]<n//2:
            z[i]=np.minimum(2.,np.maximum(-2.,pop[i,0]+(pop[i,0]-z[i])))
        if control==TAPE:
            # Price-free raw innovation escrow. Each family draws one proposal at birth.
            np.random.seed((rnd[i]+1073741824)%2147483646)
            z[i]=proposals(pop[i,0],pop[i,0],pop[i,0],False,pop[i,0],False,amp)[1]
        crop+=goods
    return facts,z,crop/(n*ISLE)


@njit(**FAST)
def birth(seed,pop,kind,post,mass,select,edited,noise,cross):
    n=len(pop)
    np.random.seed(seed)
    # Always generate the same random quantiles for the paired replacements.
    key=np.random.random(n)
    nu=np.random.random(n)
    donor=np.random.randint(0,n,n)
    cum=np.cumsum(mass)
    parents=np.arange(n)
    if select and cum[-1]>0.:
        parents=np.searchsorted(cum,key*cum[-1],side='right')
    child=pop.copy()
    for i in range(n):
        p=parents[i]
        o=parents[donor[i]] if nu[i]<cross else p
        child[i,0]=amend(post[p] if edited else pop[p,0],3,noise)
        child[i,1]=amend(pop[o,1],3,noise)
    return child,kind[parents],parents


@njit(**FAST)
def series(seed,pop,kind,steps,select,edited,control,mode,runs,fee,amp,peer,pair,need,noise,cross):
    n=len(pop)
    st=np.array([3.,3.])
    founders0=np.arange(n)
    data=np.zeros((steps,len(COLUMNS)+12))
    for g in range(steps):
        # Reseed independently of actions to pair life conditions by seed, year and seat.
        facts,post,crop=life(2*seed+2*g,pop,kind,st,control,mode,runs,fee,amp,peer,pair,need)
        mass=facts[:,2].copy()
        child,nk,parents=birth(2*seed+2*g+1,pop,kind,post,mass,select,edited,noise,cross)
        fr=0.
        sel=0.
        carry=0.
        learn=0.
        nxt=0.
        change=0.
        for i in range(n):
            v=skew(pop[i,0])
            p=parents[i]
            fr+=v
            sel+=skew(pop[p,0])
            carry+=skew(post[p])
            learn+=skew(post[i])
            nxt+=skew(child[i,0])
            change+=abs(skew(post[i])-v)
        for j in range(facts.shape[1]):
            data[g,j]=facts[:,j].sum()/n
        data[g,-12]=np.sum(mass)==0.
        data[g,-11]=len(np.unique(founders0))
        data[g,-10]=len(np.unique(kind))
        data[g,-9]=fr/n
        data[g,-8]=(sel-fr)/n
        data[g,-7]=(carry-sel)*edited/n
        data[g,-6]=(nxt-(carry if edited else sel))/n
        data[g,-5]=(learn-fr)/n # TAPE / TWINS / MIRROR track the teaching record, not the live bid
        data[g,-4]=change/n
        data[g,-3]=nxt/n
        data[g,-2]=crop[0]
        data[g,-1]=crop[1]
        founders0=founders0[parents]
        pop=child
        kind=nk
        st=crop
    return data,pop,kind,st,founders0


EXTRA=("extinct","ancestors","styles","pre","selection","transmission","innovation","post","abs_after",
       "next_skew","crop_blue","crop_gold")
NAMES=COLUMNS+EXTRA


def run(key=0,n=64,steps=120,select=True,edited=False,control=ACCEPT,mode=0,runs=2,
        fee=.34,amp=1.,peer=False,pair=1.10,need=18.,noise=.146,cross=0.):
    pop,kind=founders(8800000+key,n)
    data,genes,family_id,prices0,line=series(4500000+key*1200,pop,kind,steps,select,
          edited,control,mode,runs,fee,amp,peer,pair,need,noise,cross)
    return data,genes,family_id,prices0,line


if __name__=='__main__':
    import time
    for key in range(4):
        st=time.monotonic()
        z=run(key)[0]
        print("time",time.monotonic()-st)
        for window in [z[:2],z[-24:]]:
            print({k:round(float(v),3) for k,v in zip(NAMES,window.mean(axis=0)) if k in
                   ['mass','food','paid','change_m','alive','first_correct','repair','high','low','extinct','styles']})
