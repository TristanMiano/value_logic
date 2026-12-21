"""Compare a guarantee and a seller paid for enrollment on the same opposed bidders."""
from public import *

P=.70
SIGNS=np.array([[1.,-1.]])
OLD=-.10
GRANT=.010


def train(out,keys,w=64,mixed=False):
    folder=Path(out)/'banks'
    folder.mkdir(exist_ok=True,parents=True)
    data=[]
    for i in range(0,len(keys),32):
        for step,d,*v in learn(keys[i:i+32],w,48,mixed,old=OLD):
            if d==1:
                data.append(v)
    g,b,e,j=(np.concatenate(z) for z in zip(*data))
    np.savez(folder/f'v_{w}_{int(mixed)}.npz',G=g,b=b,e=e,j=j,keys=keys)
    return g,b


def gain(x,y,b,v,p=P):
    # v is the service value for the owner, unaffected by who teaches.
    before=(1-p)*(b[...,0].clip(-1.,1.)-.5)**2+p*(b[...,1].clip(-1.,1.)-v)**2
    after=(1-p)*(x.clip(-1.,1.)-.5)**2+p*(y.clip(-1.,1.)-v[...,None])**2
    return (before[...,None]-after)/4


def effect(actions):
    return (np.abs(actions[:,0]-actions[:,1]))


def tally(b,x,y,take,tuition,income,grant):
    executed=np.where(take,y,b[:,:,1]).clip(-1.,1.)
    cash=np.where(take,x,b[:,:,0]).clip(-1.,1.)
    common=take.all(1)&(executed.prod(1)>0)
    strong=common&(np.abs(executed)>.08).all(1)
    old=(b[:,:,1].prod(1)<0)&(np.abs(b[:,:,1])>.06).all(1)
    closer=effect(executed)<effect(b[:,:,1])
    both=take.all(1)
    return dict(old=old,both=both,one=take.sum(1)==1,
        nobody=~take.any(1),switch=(old&strong),
        sign=common,costly=strong,tight=old&strong&closer,
        closer=closer,moved=effect(b[:,:,1])-effect(executed),
        before=effect(b[:,:,1]),after=effect(executed),cashgap=effect(cash),
        positive=strong&(executed[:,0]>0),
        small=np.abs(executed).min(1),fee=(tuition*take).mean(1),
        gross=(income*take).mean(1),grant=grant*take.sum(1),
        seller=((tuition+grant)*take).sum(1),customers=((income-tuition)*take).sum(1))


def bill(g,b,v,angle,price,grant):
    x,y=quote(g,b,np.cos(angle),np.sin(angle))
    earnings=gain(x,y,b,v)[...,0]
    return tally(b,x[...,0],y[...,0],earnings>=price,price,earnings,grant)


def grid(g,b,v,size=2048):
    t=np.arange(size)*np.pi/size
    x,y=quote(g,b,np.cos(t),np.sin(t))
    income=gain(x,y,b,v)
    mini=income.min(1)
    high=income.max(1)
    ids=np.arange(len(b))
    q=mini.argmax(-1)
    pair=mini[ids,q]
    one=high.max(-1)
    def at(z,choice):
        return np.take_along_axis(z,choice[...,None],axis=-1)[...,0]
    def select(source,rule,grant=0.):
        if rule=='buyer':
            idx=income.argmax(2)
            tax=np.full((len(b),2),FEE+.002)
        elif rule=='floor':
            idx=q[:,None]
            tax=FEE
        elif rule=='discriminate':
            idx=((income+grant)*np.where(income>=FEE,1.,0.)).sum(1).argmax(-1)[:,None]
            tax=at(income,idx)
            tax=np.maximum(tax,FEE)
        else:
            full=(pair>=FEE)&(2*(grant+pair)>one+grant)
            idx=np.where(full,q,high.argmax(1))[:,None]
            tax=np.maximum(FEE,np.where(full,pair,one)[:,None])
        earned=at(income,idx)
        return tally(b,at(x,idx),at(y,idx),earned>=tax,tax,earned,grant)
    outcomes={}
    for a,c in [('buyer',0.),('floor',0.),('seller',0.),('grant',GRANT),
                ('discriminate',GRANT)]:
        outcomes[a]=select(g,a,c)
    return outcomes,pair,one


def posted(keys,g,b,v,samples,grant,bits=7):
    # The seller sees realized demand only. Same buyers approached throughout.
    offset=np.array([random(int(k),1241).random() for k in keys])
    theta=np.pi*(np.arange(samples)+offset[:,None])/samples
    # An extra singleton axis aligns the buyer dimension.
    x,y=quote(g,b,np.cos(theta[:,None,:]),np.sin(theta[:,None,:]))
    outcomes=gain(x,y,b,v)
    def demand(tax):
        return (outcomes>=tax[:,None,:]).sum(1)
    options=[]
    for target in (1,2):
        lo=np.full_like(theta,FEE)
        hi=np.full_like(theta,.03)
        for _ in range(bits):
            mid=(lo+hi)/2
            sold=demand(mid)>=target
            lo,hi=np.where(sold,mid,lo),np.where(sold,hi,mid)
        options.append((lo,(lo+grant)*demand(lo)))
    price,revenue=(np.concatenate([z[j] for z in options],1) for j in range(2))
    ii=revenue.argmax(-1)
    ids=np.arange(len(keys))
    return theta[ids,ii%samples][:,None,None],price[ids,ii][:,None]


def study(keys,g,b,val,samples,verbose=True):
    v=val*SIGNS
    z,pair,one=grid(g,b,v)
    if verbose:
        print('feasible, mean min,max',np.mean(pair>=FEE),np.mean(pair),np.mean(one))
    hypotheses={}
    for m in samples:
        for bonus in (0.,GRANT):
            question,tax=posted(keys,g,b,v,m,bonus)
            name='learn'+str(m)+('_grant' if bonus else '_own')
            z[name]=bill(g,b,v,question,tax,bonus)
            if m==64 and bonus:
                z['discount']=bill(g,b,v,question,np.maximum(FEE,tax*.50),bonus)
                if len(keys)%2==0:
                    ids=np.arange(len(keys))^1
                    z['next']=bill(g[ids],b[ids],v,question,tax,bonus)
                    z['next_half']=bill(g[ids],b[ids],v,question,np.maximum(FEE,tax*.50),bonus)
    if verbose:
        for name,d in z.items():
            print(name,np.round([d[k].mean() for k in
                  'both switch tight closer moved gross seller customers'.split()],4),flush=True)
    return z,pair,one


if __name__=='__main__':
    ids=np.arange(48)
    g,b=train(sys.argv[1],ids)
    print(np.abs(b-[.9,0]).mean((0,1)),normalize(g)[:,:,0,1].mean(0))
    for v in [OLD,0.]:
        study(ids,g,b,v,[8,64])
