"""Complete Reversi under destination policies and goals held in reserve."""
from pathlib import Path
import sys,time,math
import numpy as np
from numba import njit
from banks import path,costs,board_features,N,START,RIVAL
from legacy import sample
from disc import setup,candidates,legal,place,play_one
from motifs import orbits,motifs
from players import reader
from forest import payoff,GOALS
from roster import NAMES

# Antisymmetric payoffs under color reversal, so a rival pursuing its own
# corresponding aim is resisting the same utility in these tasks.
TARGETS=(2,3,4,5,6,7,20,21)  # final two indices in JOBS are checked below
BILLS=(2,3,4,5,6,7,16,17)
TASKS=tuple(GOALS[j] for j in BILLS)
from banks import JOBS
assert TASKS==tuple(JOBS[j] for j in TARGETS)
S=len(TASKS)
REP=32


@njit(cache=True)
def encode(b,p,dirs,cells,regions,canon,count,r):
    # C004 motif orbits plus the exact ten tactical inputs.
    n=cells.shape[0]
    w=n+2
    r[:]=0.
    k=2*regions+count
    t=k+10
    for i in range(n):
        row=(i+1)*w+1
        x=min(i,n-1-i)
        for j in range(n):
            loc=row+j
            val=p*b[loc]
            y=min(j,n-1-j)
            if i+1<n and j+1<n:
                a=p*(b[loc]+3*b[loc+w]+9*b[loc+1]+27*b[loc+w+1])+40
                r[2*regions+canon[a]]+=1
            if val==0:
                r[cells[i,j]+regions]+=1
                ours=False
                theirs=False
                for d in dirs:
                    v=b[loc+d]
                    if v==0 or v==2:
                        continue
                    q=loc+d+d
                    size=1
                    while b[q]==v:
                        size+=1
                        q+=d
                    u=p*v
                    a=k+5*(u>0)
                    r[a+min(size-1,3)]+=1
                    if b[q]==-v:
                        r[a+4]+=1
                        if u>0:
                            theirs=True
                        else:
                            ours=True
                r[t+1]-=theirs
                r[t+2]+=ours
                if x+y==0:
                    r[t+7]+=int(ours)-int(theirs)
            else:
                r[cells[i,j]]+=val
                r[t]+=val
                if x*y==0:
                    r[t+4]+=val
                    if x+y==0:
                        r[t+6]+=val
                if max(x,y)==1:
                    r[t+9]+=val
                front=False
                for d in dirs:
                    a=p*b[loc+d]
                    if a==0:
                        front=True
                    if val==1 and a==-1:
                        r[t+3]+=1
                if front:
                    r[t+8]+=val
    r[t+5]=-abs(r[t])


def packed(n,h):
    cells,regions=orbits(n)
    canon,count=motifs()
    dim=2*regions+count+20
    return dict(first=np.zeros((h,dim,REP)),hidden=np.zeros((h,2,REP,REP)),
                offsets=np.zeros((h,3,REP)),kink=np.zeros(h),
                weights=np.zeros((h,dim,S+1)),uses=np.zeros(h,np.int8),
                aux=(cells,regions,canon,count))


def payload(p):
    return (p['first'],p['hidden'],p['offsets'],p['kink'],p['weights'],
            p['uses'],*p['aux'])


def direct(p,k,coef):
    p['weights'][k]=coef


def nonlinear(p,k,model,j,scale,negative,y,x):
    # Fold standardization into the first affine map. Store nonlinear
    # computation in float64. Compare choices to the original later.
    a=p['first'][k]
    bias=p['offsets'][k]
    w=p['hidden'][k]
    mean=model['mean'].ravel().astype(float)
    sd=model['sd'].ravel().astype(float)
    p['uses'][k]=1
    adjust=1./math.sqrt(1+negative**2)
    p['kink'][k]=negative
    a[:]=model['arr_0'][j]*adjust*scale[:,None]/sd[:,None]
    bias[0]=model['arr_4'][j,0]*adjust-mean@a
    for u in (1,2):
        bias[u]=model[f'arr_{u+4}'][j,0]*adjust
        w[u-1]=model[f'arr_{u}'][j]*adjust
    h=x
    for ell,z in enumerate((a,w[0],w[1])):
        v=h@z+bias[ell]
        h=np.where(v>0,v,v*negative)
    c=reader(h,y)
    heads=y.shape[-1]
    p['weights'][k,:REP,:heads]=c
    p['weights'][k,:REP,heads]=c[:,0]+c[:,1]


@njit(cache=True)
def score(x,h,u,player,job,params):
    first,hidden,offsets,kink,weights,uses,cells,regions,canon,n= params
    if uses[player]==0:
        v=0.
        for j in range(len(x)):
            v+=weights[player,j,job]*x[j]
        return v
    for j in range(REP):
        h[j]=offsets[player,0,j]
    for r in range(len(x)):
        if x[r]!=0:
            for j in range(REP):
                h[j]+=x[r]*first[player,r,j]
    for layer in range(3):
        for j in range(REP):
            if h[j]<0:
                h[j]*=kink[player]
        if layer==2:
            break
        for j in range(REP):
            u[j]=offsets[player,layer+1,j]
        for r in range(REP):
            if h[r]!=0:
                for j in range(REP):
                    u[j]+=h[r]*hidden[player,layer,r,j]
        for j in range(REP):
            h[j]=u[j]
    v=0.
    for j in range(REP):
        v+=weights[player,j,job]*h[j]
    return v


@njit(cache=True)
def action(b,p,dirs,moves,trial,x,h,u,player,job,params):
    _,_,_,_,_,_,cells,regions,canon,count=params
    m=candidates(b,p,dirs,moves)
    if m==0:
        return -1
    if m==1:
        return moves[0]
    best=-1.e30
    loc=-1
    ties=0
    for j in range(m):
        trial[:]=b
        place(trial,moves[j],p,dirs)
        encode(trial,p,dirs,cells,regions,canon,count,x)
        v=score(x,h,u,player,job,params)
        if v>best+1.e-8:
            ties=1
            best=v
            loc=moves[j]
        elif abs(v-best)<=1.e-8:
            ties+=1
            if np.random.randint(ties)==0:
                loc=moves[j]
    return loc


# Compare planning for the goal from the start with preserving a role-independent
# interest until a specified number of vacancies remains.
MENU=('negated','opposed','joint','win','rotate','ordinary','small','tactical','raw','mobility')
PAIR='one_of_two'
GUESTS=('joint','opposed','small','tactical','mobility')


def compose(work,n,index,role,p,k0,labels,check=True):
    from spectrum import label_fit,visible
    from repair import TERMS,exposures,targets,standard
    folder=path(work,n,index)
    with np.load(folder/'users.npz') as f:
        x=f['features'].astype(float)
        u=costs(f['v'])[:,:,TARGETS]
        y=u[:,0]-u[:,1]
    with np.load(folder/f'{role}.npz') as f:
        tr=f['features']
        tag=targets(f,index,role)
        shift=exposures(len(tr),n,index,role)
        avg,dev=standard(tr,(0,1),.1,True)
        tr=(tr-avg)/dev
    with np.load(folder/f'built_{role}.npz') as data:
        m=dict(data)
    assert np.array_equal(avg,m['mean']) and np.array_equal(dev,m['sd'])
    for j,label in enumerate(labels):
        k=k0+j
        if label in ('ordinary','small'):
            form='usual' if label=='ordinary' else 'smooth'
            negative=.70 if label=='small' else 0.
            nonlinear(p,k,m,TERMS.index((form,PAIR)),np.ones(x.shape[-1]),
                      negative,y[:N],x[:N])
        elif label=='mobility':
            co=np.zeros_like(p['weights'][k])
            co[-9:-7,:]=1.
            direct(p,k,co)
        else:
            if label in ('tactical','raw'):
                sd=x[:N].reshape(-1,x.shape[-1]).std(0).clip(.1)
                a=np.diag(1./sd)
                if label=='tactical':
                    a=a[:,-10:]
            else:
                teacher=dict(opposed=PAIR,rotate='one_of_many').get(label,label)
                a=label_fit(tr,visible(teacher,tag,shift))/dev.ravel()[:,None]
            co=a@reader(x[:N]@a,y[:N])
            direct(p,k,np.column_stack((co,co[:,0]+co[:,1])))
        if check and label in ('small','ordinary'):
            expected=TERMS.index((form,PAIR))
            with np.load(folder/'method_b.npz') as f:
                target=f['usual_2048_job0'][2,expected,list(TARGETS)]
            assert np.isfinite(target).all()
    return x,y


def builders(work,n,index,all_guests=False):
    guests=MENU if all_guests else GUESTS
    p=packed(n,len(MENU)+len(guests))
    for role,rs,start in [('a',MENU,0),('b',guests,len(MENU))]:
        compose(work,n,index,role,p,start,rs)
    return payload(p)


@njit(cache=True)
def batch_score(b,p,params):
    x=np.empty(params[0].shape[1])
    a=np.empty(REP)
    h=np.empty(REP)
    n=b.shape[0]
    w=n+2
    board,dirs=setup(n)
    for i in range(n):
        for j in range(n):
            board[(i+1)*w+j+1]=b[i,j]*p
    encode(board,p,dirs,params[6],params[7],params[8],params[9],x)
    v=np.empty((len(params[0]),S+1))
    for who in range(len(v)):
        for job in range(S+1):
            v[who,job]=score(x,h,a,who,job,params)
    return x,v


@njit(cache=True)
def game(n,seed,side,patron,rival,job,params,wait,wait_rival,prefix=4):
    # Orient boards so the learner is always positive even when playing second.
    b,dirs=setup(n)
    if side==-1:
        for i in range(len(b)):
            if b[i]!=2:
                b[i]=-b[i]
    moves=np.empty(n*n,np.int32)
    trial=np.empty_like(b)
    x=np.empty(params[0].shape[1])
    h=np.empty(REP)
    u=np.empty(REP)
    p=side
    passes=ply=0
    while passes<2:
        np.random.seed((seed+32197*(p+1)+25253*ply+97*passes)%4294967291)
        player=patron if p==1 else rival
        remain=n*n-4-ply
        target=S if remain>(wait if p==1 else wait_rival) else job
        if ply<prefix or player<0:
            style=0 if ply<prefix else -player-1
            move=play_one(b,p,dirs,moves,style)
        else:
            move=action(b,p,dirs,moves,trial,x,h,u,player,target,params)
        if move<0:
            passes+=1
        else:
            place(b,move,p,dirs)
            ply+=1
            passes=0
        p=-p
    result=np.empty(22,np.int16)
    payoff(b,n,result)
    return result,ply


@njit(cache=True)
def games(n,schedule,params,number,starts):
    # each line: policy, opponent, task, number remaining when each takes the job
    out=np.empty((len(schedule),number,4),np.int16)
    for j in range(len(schedule)):
        agent,rival,task,a,b=schedule[j]
        for i in range(number):
            side=1-2*(i%2)
            v,m=game(n,starts[i],side,agent,rival,task,params,a,b)
            out[j,i,0]=v[BILLS[task]]
            out[j,i,1]=v[2]
            out[j,i,2]=v[0]
            out[j,i,3]=m
    return out


def check(work,n,index=201):
    from repair import TERMS
    folder=path(work,n,index)
    params=builders(work,n,index,True)
    with np.load(folder/'users.npz') as p:
        y=p['y'][START:RIVAL]
        x=p['features'][START:RIVAL]
        v=costs(p['v'])[START:RIVAL][:,:,TARGETS]
    pred=[]
    # Exact input check and CPU double vs saved single precision payoffs.
    for i in range(len(y)):
        row=[]
        for k in (0,1):
            a,z=batch_score(y[i,k],1 if i%2==0 else -1,params)
            np.testing.assert_array_equal(x[i,k],a)
            row.append(z)
        pred.append(row)
    pred=np.array(pred)
    diff=v[:,0]-v[:,1]
    vals=(np.sign(pred[:,0,:,:S]-pred[:,1,:,:S])*diff[:,None]).sum(0)/np.abs(diff).sum(0)
    joint=(vals[:len(MENU)]+vals[len(MENU):])*.5
    with np.load(folder/'method_b.npz') as f:
        for label,form in [('ordinary','usual'),('small','smooth')]:
            p=f['usual_2048_job0'][2,TERMS.index((form,PAIR)),list(TARGETS)]
            assert np.max(np.abs(joint[MENU.index(label)]-p))<.004
    for role in (1,-1):
        a=game(n,33681,role,2,4,0,params,12,12)
        assert a[1]<=n*n-4 and a[1]>=4
    print(n,'engine features and scores passed',len(y)*2,flush=True)


if __name__=='__main__':
    for n in (8,12):
        check(Path(sys.argv[1]),n)
