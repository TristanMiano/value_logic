"""Apply two fixed old questions to the inputs and result of a learned join."""
from reports import np,rng,prob,checking,Model
from crossover import NAMES,fit

TABLE=np.array([[0,0],[1,0],[0,1],[1,1]],bool)
BITS=TABLE[:,None,:]&TABLE[None,:,:]
ASK=np.array([[.9,.08],[.08,.9]])

def make_bank(g,k,n,noise=1.):
    low=g.uniform(.09,.18,size=(n,1,1))
    high=g.uniform(.84,1.08,size=(n,1,1))
    goal=np.log(np.where(TABLE[None],high,low))
    # Change the designated factor only, keeping all centered disturbances.
    noise=noise*g.normal(size=(n,1,k,2))
    return goal[:,:,None,:]/k+noise-noise.mean(2,keepdims=True)

def readout(model,h):
    shape=h.shape
    states=h.reshape(-1,shape[-1])
    vector=np.log(ASK*(3. if model.key.startswith("direct") else 1.))
    outputs=[]
    for query in vector:
        if model.key=="add":
            val=model.encode(states+query)
        else:
            other=model.encode(np.broadcast_to(query,(len(states),2)))
            val=model.merge(states,other)
        outputs.append(model.read(val)>0)
    return np.column_stack(outputs).reshape(*shape[:-1],2)

def state(model,z):
    n=z.shape[0]
    x=z.reshape(n*4,-1,2)
    if model.key=="add":
        return x.sum(1).reshape(n,4,2)
    return model.summarize(x).reshape(n,4,-1)

def and_test(model,k,n=64,noise=1.):
    g=rng(model.seed,k+4100)
    a,b=[make_bank(g,k,n,noise) for _ in (0,1)]
    u=state(model,a)
    v=state(model,b)
    left,right=readout(model,u),readout(model,v)
    first=np.repeat(u[:,:,None,:],4,axis=2)
    second=np.repeat(v[:,None,:,:],4,axis=1)
    # No separate head summing, multiplying or reading the two operands.
    # The only join in the primary arms is the actual old state transition.
    t=first+second if model.key=="add" else model.merge(first,second)
    output=readout(model,t)
    expected=left[:,:,None,:]&right[:,None,:,:]
    audit=np.all(left==TABLE,(1,2))&np.all(right==TABLE,(1,2))
    correct=output==BITS[None,:,:,:]
    yes=BITS[None]
    # Every oriented change of one field in an operand.
    diff=[]
    for i in (0,1):
        for j in (1,2):
            index=np.arange(4)^(1<<i)
            other=output.take(index,axis=j)
            switch=yes^yes.take(index,axis=j)
            moved=output^other
            target=switch[:,:,:,i]
            effect=moved[:,:,:,i]
            spill=moved[:,:,:,1-i]
            both=(effect==target)&(~spill)&correct.all(3)&correct.take(index,axis=j).all(3)
            diff.append([(effect*target).mean()/target.mean(),
                         (effect*~target).mean()/(~target).mean(),
                         spill.mean(),both.mean()])
    x=np.mean(diff,0)
    # True current odds, used only for the audit and economic loss.
    odds=np.exp(a.sum(2))[:,:,None,:]*np.exp(b.sum(2))[:,None,:,:]
    work=odds@ASK.T
    if model.key.startswith("direct"):
        gain=(3*work-1)/(3*work+1)
    else:
        gain=np.minimum(work,1)/(1.+work)-.25
    assert np.all((gain>0)==yes)
    return dict(first=.5*((left==TABLE).mean()+(right==TABLE).mean()),
                pair=correct.all(3).mean(),
                bit=correct.mean(),yes=(correct*yes).mean()/yes.mean(),
                no=(correct*~yes).mean()/(~yes).mean(),law=(output==expected).all(3).mean(),
                input_full=audit.mean(),out_full=correct.all((1,2,3)).mean(),
                strict=(audit&correct.all((1,2,3))).mean(),
                allowed=x[0],blocked=x[1],spill=x[2],swap=x[3],
                loss=(abs(gain)*(~correct)).mean(),base=np.maximum(0.,gain).mean())

def pilot(seed):
    weights=fit(seed,width=4)
    print("AND",seed,"each shows first, pair, strict, yes, no, permitted, forbidden, spill")
    for key,w in zip(NAMES,weights):
        m=Model(w,key,seed)
        for k in (1,2,3):
            results=and_test(m,k)
            print(key,k,*["%.3f"%results[k] for k in "first pair strict yes no allowed blocked spill".split()])

if __name__=="__main__":
    import sys
    pilot(int(sys.argv[1]))
