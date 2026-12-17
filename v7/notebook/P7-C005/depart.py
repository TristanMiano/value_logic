"""Which parts of a curriculum pay back in games with different terminal interests?"""
from pathlib import Path
import sys,time
import numpy as np
from numba import njit
from opening import packed,payload,action,setup,place,play_one,REP,reader
from banks import board_features,digest
from endings import samples,BILLS

JOBS=(1,4,5,29,6,7,8)
TASKS=tuple(BILLS[t]+s for t in JOBS for s in ('+','-'))
T=len(TASKS)
FEW=(1,4,5)
BASE=(0,1,4,5,10,14,16,21)
OTHER=(9,10,11,12,13,14,16,21)
SIZE=8192
READ=256
EXAM=1024
PREFIX=4
COST=.15


def scale(n):
    return np.repeat([n*n,4*(n-1),4,n*n+4*n,(n-2*((n+1)//3))**2,12,2*n],2)


def solve(x,y):
    # Student position scale (teacher input whitening cancels except for the ridge).
    p=x.mean(1)
    a=np.concatenate((x[:,0]-x[:,1],p-p.mean(0)))
    z=np.concatenate((y[:,0]-y[:,1],y.mean(1)-y.mean()))
    g=a.T@a
    return np.linalg.solve(g+1.e-6*np.trace(g)/len(g)*np.eye(len(g)),a.T@z)/max(y.std(),1.e-6)


def features(n,i,seed):
    src=samples(n,int(seed[0]),SIZE,4,7)
    usr=samples(n,int(seed[1]),READ+EXAM,7,7)
    x=board_features(src['y']).astype(float)
    u=board_features(usr['y']).astype(float)
    v=src['v'].astype(float)
    y=usr['v'][:,:,3:5,JOBS].transpose(0,1,3,2).reshape(READ+EXAM,2,T)
    q=digest(usr['x'])
    markers=np.array([np.isin(q,digest(src['x'])).sum(),len(q)-len(np.unique(q)),
                      src['tally'][:,:,1].sum()+usr['tally'][:,:,1].sum()])
    return x,u,v,y,markers


def courses(n,i,seed):
    x,u,v,y,stats=features(n,i,seed)
    sd=x.std((0,1)).clip(.1)
    x/=sd
    order=np.random.default_rng(int(seed[2])).permutation(len(x))
    val={}
    def offer(jobs,pair=True,law=3,full=False):
        topics=tuple((t,law+k) for t in jobs for k in range(1+pair))
        part=np.array_split(order,len(topics))
        cols=[]
        for k,((j,f),rows) in enumerate(zip(topics,part)):
            tag=(j,f,1 if full else len(topics),0 if full else k)
            if tag not in val:
                a=order if full else rows
                val[tag]=solve(x[a],v[a,:,f,j])/sd
            cols.append(val[tag])
        return np.stack(cols,1)
    basis=np.diag(1/u[:READ].std((0,1)).clip(.1))
    result=dict(tactical=basis[:,-10:],raw=basis,margin=offer((1,)),
        rotate=offer(BASE),joint=offer(BASE,full=True),related=offer(FEW),
        positive=offer(FEW,False),negative=offer(FEW,False,4),neutral=offer(FEW,False,0),
        without_margin=offer((4,5)),without_edge=offer((1,5)),without_corner=offer((1,4)),
        observed=offer((1,5),False,0),coin=offer(BASE,False,0),
        career=offer((22,23,24,25,26)),other=offer(OTHER),corner=offer((5,)),
        broad=offer(BASE,False),plus=offer(FEW,False,3,True))
    a=result['corner']
    result.update(greedy=basis[:,[-4]],access=basis[:,[-4,-3]],corner_coin=offer((5,),False,0),
                  first=offer((5,),False),second=offer((5,),False,4),control=a.sum(1,keepdims=True),
                  ownership=(a[:,0]-a[:,1])[:,None])
    return u,y,result,stats

LABELS=('tactical','raw','margin','rotate','joint','related','positive','negative','neutral',
        'without_margin','without_edge','without_corner','observed','coin','career','other',
        'corner','broad','plus','greedy','access','corner_coin','first','second','control','ownership')
GUESTS=('tactical','joint')
OPPONENTS=('script',*GUESTS)
D=len(LABELS)
R=len(OPPONENTS)


def pack(work,n,i):
    seeds=np.random.SeedSequence([87145,n,i]).generate_state(7)
    p=packed(n,D+len(GUESTS))
    p['weights']=np.zeros((D+len(GUESTS),p['weights'].shape[1],T))
    marks=[]
    scores=[]
    for k,names in enumerate((LABELS,GUESTS)):
        u,y,parts,stats=courses(n,i,seeds[3*k:3*k+3])
        assert tuple(parts)==LABELS
        marks.append(stats)
        z=(y[:,0]-y[:,1]).astype(float)
        for j,key in enumerate(names):
            h=parts[key]
            w=h@reader(u[:READ]@h,z[:READ],COST)
            p['weights'][D*k+j]=w
            if k==0:
                v=(u[READ:,0]-u[READ:,1])@w
                scores.append((np.sign(v)*z[READ:]).sum(0)/np.maximum(np.abs(z[READ:]).sum(0),1.e-8))
    return payload(p),np.array(marks),np.stack(scores),seeds[-1]


@njit(cache=True)
def payout(b,n,job):
    w=n+2
    mass=border=corner=central=danger=majority=0
    for i in range(n):
        row=col=0
        for j in range(n):
            x=b[(i+1)*w+j+1]
            a=min(i,n-i-1)
            c=min(j,n-j-1)
            mass+=x
            row+=x
            col+=b[(j+1)*w+i+1]
            if a*c==0:
                border+=x
            if a+c==0:
                corner+=x
            if max(a,c)==1:
                danger+=x
            if min(a,c)>=(n+1)//3:
                central+=x
        majority+=np.sign(row)+np.sign(col)
    # Same center and corner rings as endings.outcome.
    v=(mass,border,corner,mass-n*corner,central,danger,majority)
    return v[job//2]*(1-2*(job%2))


@njit(cache=True)
def match(n,seed,side,patron,rival,job,p,after=-1,threshold=-1):
    b,dirs=setup(n)
    if side==-1:
        for i in range(len(b)):
            if b[i]!=2:
                b[i]=-b[i]
    moves=np.empty(n*n,np.int32)
    trial=np.empty_like(b)
    x=np.empty(p[0].shape[1])
    h=np.empty(REP)
    aux=np.empty(REP)
    turn=side
    passes=ply=0
    while passes<2:
        np.random.seed((seed+32197*(turn+1)+25253*ply+97*passes)%4294967291)
        who=patron if turn==1 else rival
        if turn==1 and n*n-4-ply<=threshold:
            who=after
        if ply<PREFIX or who<0:
            move=play_one(b,turn,dirs,moves,0 if ply<PREFIX else 1)
        else:
            move=action(b,turn,dirs,moves,trial,x,h,aux,who,job,p)
        if move<0:
            passes+=1
        else:
            place(b,move,turn,dirs)
            ply+=1
            passes=0
        turn=-turn
    return payout(b,n,job)


@njit(cache=True)
def contest(n,params,seeds):
    out=np.empty((D,R,T,len(seeds)),np.int16)
    for j in range(D):
        for r in range(R):
            rival=-2 if r==0 else D+r-1
            for k in range(T):
                for ell in range(len(seeds)):
                    out[j,r,k,ell]=match(n,seeds[ell],1-2*(ell%2),j,rival,k,params)
    return out


def run(work,n,i,count):
    d=work/'depart'/str(n)
    d.mkdir(exist_ok=True,parents=True)
    f=d/f'{i}_{count}.npz'
    if f.exists():
        return
    t=time.perf_counter()
    p,marks,score,seed=pack(work,n,i)
    rng=np.random.default_rng(int(seed))
    s=rng.integers(0,2**32-1,size=count,dtype='i8')
    z=contest(n,p,s)
    assert (np.abs(z)<=scale(n)[None,None,:,None]).all()
    with open(f.with_suffix('.part'),'wb') as out:
        np.savez(out,traces=marks,final=score,whole=z,labels=LABELS,tasks=TASKS,
                 opponents=OPPONENTS,starts=s)
    f.with_suffix('.part').replace(f)
    print(n,i,round(time.perf_counter()-t,2),flush=True)


if __name__=='__main__':
    for k in map(int,sys.argv[3:]):
        run(Path(sys.argv[1]),8 if k<1000 else 12,k%1000,int(sys.argv[2]))
