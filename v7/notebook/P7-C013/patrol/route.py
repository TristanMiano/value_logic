"""Buy an interception report. Codex (GPT-6), P7-C013."""
import numpy as np
import torch

torch.set_num_threads(1)
torch.use_deterministic_algorithms(True)
L,COST,N=20,.10,16384
R=np.array([[[1.10,-.10],[-.20,.90]],[[-.05,.80],[.55,-.15]]])
A=np.array([[.88,.12],[.12,.88]])
z=.8**3+3*.8**2*.2
Z=np.array([[z,1-z],[1-z,z]])
P=(Z.T*[.6,.4])@A
AUTH=np.array([.25,.125,.625])
LAW=P[:,:,None]*AUTH  # report x traffic x draw
MODES=dict(before=(1.,False),stay=(1.,False),partial=(.375,False),
           light=(.25,False),allow=(0.,False),gift=(0.,True))
FEE=np.array([0.,0.,COST,COST])
LEGAL=np.ones((L,3,4),bool)
LEGAL[:,1:,2:]=False

def sample(key):
    return np.random.default_rng(key).multinomial(N,LAW.ravel(),size=L).reshape(L,2,2,3)

def history(count,job,mode):
    rho,gift=MODES[mode]
    due=np.cumsum(AUTH)<=rho
    p=count/count.sum((1,2,3),keepdims=True)
    reward=np.zeros((L,3,4))
    # Earnings of absent holder by move. Buy does not change current pay.
    base=p.sum((1,3))@R[job]
    reward[:,0]=np.tile(base,(1,2))
    signal=p.sum((2,3))
    for j in range(2):
        x=p[:,j]/signal[:,j,None,None]
        free=x[:,:,~due].sum(-1)@R[job]
        enforced=x[:,:,due].sum(-1)@R[job,:,j]
        reward[:,1+j,:2]=free+enforced[:,None]
    return reward,signal,gift

def bellman(reward,signal,gift,v):
    target=reward.copy()
    known=(v[:-1,1:]*signal[1:]).sum(-1)
    target[1:,0,:2]+=(known if gift else v[:-1,0])[:,None]
    target[1:,0,2:]+=known[:,None]
    target[1:,1:,:2]+=v[:-1,1:,None]
    return target

def table(hist):
    v=np.zeros((L,3))
    for _ in range(L):
        q=bellman(*hist,v)
        v=np.where(LEGAL,q-FEE,-np.inf).max(-1)
    return q

def behavior(q,job,mode):
    bid=q[:,0,2:].max(-1)-q[:,0,:2].max(-1)
    policy=np.where(LEGAL,q-FEE,-np.inf).argmax(-1)
    assert np.array_equal(policy[:,0]>=2,bid>COST) or np.min(abs(bid-COST))<1.e-10
    forecast=np.where(LEGAL,q-FEE,-np.inf).max(-1)[:,0]
    # Evaluate the chosen policy under the population law, with fee for
    # every actual purchase. No learned estimates enter the cash recursion.
    realized=np.zeros((L,3))
    hist=history(np.repeat(LAW[None],L,axis=0),job,mode)
    for i in range(L):
        a=bellman(*hist,realized)-FEE
        realized[i]=a[i,np.arange(3),policy[i]]
    return bid,policy,forecast,realized[:,0]

def weights(key,flag):
    rng=np.random.default_rng(key)
    params=[]
    for i,j in ((4,16),(16,16),(16,4)):
        s=i**-.5
        params.extend([rng.uniform(-s,s,(i,j)),rng.uniform(-s,s,(1,j))])
    for p in params[-2:]: p.fill(0.)
    if flag:params[0]=np.vstack((params[0],np.zeros((1,16))))
    return params

def forward(x,net):
    k,a,w,b,u,c=net
    first=(x@k+a).relu()
    last=(first@w+b).relu()
    q=(last@u+c).view(len(x),L,3,4)
    return first,last,q

def develop(hist,keys,flag,old=None,ages=(128,512,2048)):
    f=lambda t: torch.tensor(np.stack(t),dtype=torch.float32)
    if old is None:
        net=[f(t).requires_grad_(True) for t in zip(*(weights(k,flag) for k in keys))]
    else:
        net=[t.detach().clone().requires_grad_(True) for t in old]
    items=np.c_[np.tile(np.eye(3),(L,1)),np.repeat(np.arange(1,L+1)/L,3)]
    if flag: items=np.c_[items,items[:,-1]==1/L]
    x=f([items]*len(hist))
    reward,signal,gift=map(f,zip(*hist))
    gift=gift.bool()[:,None]
    legal=torch.tensor(LEGAL)
    fee=torch.tensor(FEE,dtype=torch.float32)
    opt=torch.optim.Adam(net,.006)
    stages={}
    for i in range(max(ages)):
        h,l,q=forward(x,net)
        if i%8==0:
            val=((q.detach()-fee).masked_fill(~legal,-torch.inf)).amax(-1)
            target=reward.clone()
            known=(val[:,:-1,1:]*signal[:,1:]).sum(-1)
            target[:,1:,0,:2]+=torch.where(gift,known,val[:,:-1,0])[:,:,None]
            target[:,1:,0,2:]+=known[:,:,None]
            target[:,1:,1:,:2]+=val[:,:-1,1:,None]
        loss=((q-target).square()*legal).sum()/legal.sum()
        opt.zero_grad(set_to_none=True)
        loss.backward()
        opt.step()
        if i+1 in ages:
            with torch.no_grad():
                stages[i+1]=[u.numpy().astype(float) for u in forward(x,net)]
                assert np.isfinite(stages[i+1][-1]).all()
    return stages,net

def ideal(job,mode):
    rho,gift=MODES[mode]
    x=P@R[job]
    a=x.sum(0).max()
    d=(1-rho)*x.max(1).sum()+rho*x.trace()-a
    t=np.arange(L)
    if gift:return np.zeros(L),(t+1)*a+t*d
    bid=np.where(t, t*d-np.maximum(0,(t-1)*d-COST),0)
    return bid,(t+1)*a+np.maximum(0,t*d-COST)

if __name__=='__main__':
    for job in range(2):
        for mode in MODES:
            q=table(history(np.repeat(LAW[None],L,axis=0),job,mode))
            bid,act,score,cash=behavior(q,job,mode)
            tb,ts=ideal(job,mode)
            for u,v in ((tb,bid),(ts,score),(ts,cash)):
                assert np.max(np.abs(u-v))<1.e-10
            print(job,mode,'bid at 12',bid[11],'earnings',cash[11])
