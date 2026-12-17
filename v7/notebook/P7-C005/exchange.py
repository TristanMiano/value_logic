"""What should a pupil ask of a teacher at different stages of a game?"""
from pathlib import Path
import sys,time
import numpy as np
from numba import njit
from depart import T,JOBS,TASKS,scale,match,PREFIX,READ
from opening import packed,payload,nonlinear,REP,reader
from gate import WPC
from banks import path,START,RIVAL
from motifs import orbits

DIRECT=('corner','joint','rotate','margin','wpc','given','tactical','raw')
NEURAL=(('usual','corner'),('smooth','corner'),('small_linear','corner'),
        ('smooth','one_of_two'),('smooth','joint'),('smooth','one_of_many'),
        ('smooth','copy_corner'),('smooth','win'))
LEADERS=(*DIRECT,*(s+'_'+t for s,t in NEURAL))
GUESTS=('joint','corner','given')
TIMES=(('corner','joint',7),('corner','joint',-2),('joint','corner',7),
       ('corner','tactical',7),('given','joint',7),('given','tactical',7),
       ('smooth_corner','smooth_joint',7),('smooth_joint','smooth_corner',7))
COUNT=len(LEADERS)
LABELS=(*LEADERS,*(a+'_'+b+('_last' if c==7 else '_third') for a,b,c in TIMES))
R=len(GUESTS)
D=len(LABELS)


def benchmark(n,d):
    # Extend the inward weights by repeating those at distance three.
    cells,q=orbits(n)
    c8,_=orbits(8)
    w=np.zeros((d,1))
    for x in range(n//2):
        for y in range(n//2):
            w[cells[x,y],0]=WPC[c8[min(x,3),min(y,3)]]
    if n==8:
        assert np.array_equal(w[:10,0],WPC)
    return w


def assemble(work,n,i,role,names,p,base):
    from spectrum import label_fit,visible
    from repair import standard,exposures
    from pawn import BOOK,values
    folder=path(work,n,i)
    with np.load(folder/'users.npz') as f:
        x=f['features'].astype(float)
        u=f['v'][:,:,3:5,JOBS].transpose(0,1,3,2).reshape(len(x),2,T)
        y=(u[:,0]-u[:,1]).astype(float)
    with np.load(folder/f'{role}.npz') as f:
        tr=f['features']
        mean,sd=standard(tr,(0,1),.1,True)
        tr=(tr-mean)/sd
        tags=values(f,i,role)
        shift=exposures(len(tr),n,i,role)
    with np.load(folder/f'rims_{role}.npz') as f:
        model=dict(f)
        assert np.array_equal(mean,model['mean']) and np.array_equal(sd,model['sd'])
    signs=[]
    for j,key in enumerate(names):
        k=base+j
        if key in DIRECT:
            if key in ('wpc','given'):
                a=benchmark(n,x.shape[-1])
            elif key in ('raw','tactical'):
                a=np.diag(1/x[:READ].std((0,1)).clip(.1))
                if key=='tactical':
                    a=a[:,-10:]
            else:
                task=dict(corner='mixed',margin='one_of_two',rotate='one_of_many').get(key,key)
                a=label_fit(tr,visible(task,tags,shift))/sd.ravel()[:,None]
            if key=='given':
                weights=a*np.tile([1.,-1.],T//2)
            else:
                weights=a@reader(x[:READ]@a,y[:READ])
            p['weights'][k,:,:T]=weights
            v=x[START:RIVAL]@weights
        else:
            form,task=NEURAL[LEADERS.index(key)-len(DIRECT)]
            alpha=dict(usual=0.,smooth=.70,small_linear=1.)[form]
            nonlinear(p,k,model,BOOK.index((form,task)),np.ones(x.shape[-1]),alpha,y[:READ],x[:READ])
            h=x[START:RIVAL]
            for layer,w in enumerate((p['first'][k],*p['hidden'][k])):
                z=h@w+p['offsets'][k,layer]
                h=np.where(z>0,z,z*alpha)
            v=h@p['weights'][k,:REP,:T]
        signs.append(np.sign(v[:,0]-v[:,1]).astype('i1'))
    pred=np.stack(signs)
    delta=y[START:RIVAL]
    late=(pred*delta).sum(1)/np.maximum(np.abs(delta).sum(0),1.e-8)
    return pred,late


def prepare(work,n,i):
    p=packed(n,COUNT*2)
    p['weights']=np.zeros((COUNT*2,p['weights'].shape[1],T+1))
    a,x=assemble(work,n,i,'a',LEADERS,p,0)
    b,y=assemble(work,n,i,'b',LEADERS,p,COUNT)
    # Check against separately stored student outputs at the intersecting tasks.
    from pawn import BOOK
    with np.load(path(work,n,i)/'pawn_b.npz') as f:
        z=f['usual_2048_job0'][2]
        for j,key in enumerate(NEURAL):
            ok=(x[8+j,:8]+y[8+j,:8])*.5
            assert np.max(abs(ok-z[BOOK.index(key),[2,3,4,5,6,7,20,21]]))<.01
    agree=np.where(a==b,1.,np.where((a==0)|(b==0),.5,0.)).mean(1)
    return payload(p),np.stack([x,y,agree])


def agenda(n):
    return np.array([(k,-1,-1) for k in range(COUNT)]+
        [(LEADERS.index(a),LEADERS.index(b),t if t>0 else n*n//3) for a,b,t in TIMES])


@njit(cache=True)
def games(n,p,plan,guests,seeds):
    # Rival from an independent school. Symmetric second deployment
    # swaps school roles on different openings to test game stability.
    out=np.empty((2,D,R,T,len(seeds[0])),np.int16)
    for b in (0,1):
        for j in range(D):
            first,late,k=plan[j]
            for r in range(R):
                rival=guests[r]+COUNT*(1-b)
                for t in range(T):
                    for i in range(len(seeds[b])):
                        out[b,j,r,t,i]=match(n,seeds[b,i],1-2*(i%2),first+COUNT*b,rival,t,p,
                                            late+COUNT*b,k)
    return out


def run(work,n,i,count):
    before=time.perf_counter()
    d=work/'exchange'/str(n)
    d.mkdir(exist_ok=True,parents=True)
    f=d/f'{i}_{count}.npz'
    if f.exists():
        return
    p,trial=prepare(work,n,i)
    rng=np.random.default_rng([754931,n,i])
    seeds=rng.integers(0,2**32-1,size=(2,count),dtype='i8')
    plan=agenda(n)
    guests=np.array([LEADERS.index(x) for x in GUESTS])
    full=games(n,p,plan,guests,seeds)
    assert np.all(abs(full)<=scale(n)[None,None,None,:,None])
    with open(f.with_suffix('.part'),'wb') as out:
        np.savez(out,labels=LABELS,guests=GUESTS,trial=trial,games=full,seeds=seeds,tasks=TASKS)
    f.with_suffix('.part').replace(f)
    print(n,i,round(time.perf_counter()-before,3),flush=True)


if __name__=='__main__':
    for j in map(int,sys.argv[3:]):
        run(Path(sys.argv[1]),8 if j<1000 else 12,j%1000,int(sys.argv[2]))
