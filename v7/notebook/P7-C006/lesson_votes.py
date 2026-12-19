"""Can a learned ranking of examples elicit priorities that benefit the learner?"""
from support import np,Path,table,grade,sys
from price_lessons import METHODS,TUITION,FEE,DIRECT,REP


def inputs(p):
    a=p['opening']
    d=p['archive']
    def stats(z):
        return [z.mean(-1),z.min(-1),z.max(-1),z.std(-1)]
    z=np.stack(stats(a)+stats(d)+[np.mean(a>FEE,axis=-1),np.mean(a>TUITION,axis=-1),
               ((a-a.mean(-1,keepdims=True))*d).mean(-1)],axis=-1)
    return z.reshape(-1,z.shape[-1])


def fit(p,t):
    x=inputs(p)
    center=x.mean(0)
    sd=np.maximum(.05,x.std(0))
    def poly(z):
        u=(z-center)/sd
        i,j=np.triu_indices(u.shape[1])
        return np.column_stack([np.ones(len(z)),u,u[:,i]*u[:,j]])
    h=poly(x)
    target=p['accept'].reshape(len(h),-1)
    penalty=np.eye(h.shape[1])*80.
    penalty[0,0]=0.
    coef=np.linalg.solve(h.T@h+penalty,h.T@target)
    return (poly(inputs(t))@coef).reshape(t['accept'].shape).clip(0.,1.)


def proposal(train,t,width,out):
    a,b=train['accept'],t['accept']
    pred=fit(train,t)
    n=t['number']
    k=t['keys']
    ids=np.arange(len(METHODS))
    keep={}
    def get(y,j):return np.take_along_axis(y,j[...,None],axis=2)[...,0]
    for length in (1,4,8,24,96):
        def returns(p,num):
            # Expected value before being told which evaluation obtains.
            return length*.5*((DIRECT-FEE)*p[:,:,1]-FEE*p[:,:,0])+num*(.5*DIRECT-TUITION)
        fixed=returns(a,train['number']).mean((0,1))
        test=returns(b,n)
        estimated=returns(pred,n)
        options={name:np.full(n.shape[:2],j,dtype=int) for j,name in enumerate(METHODS)}
        options.update(mean=np.full(n.shape[:2],fixed.argmax(),int),meta=estimated.argmax(-1),
                       best=test.argmax(-1),buy_one=estimated[:,:,:5].argmax(-1))
        for name,j in options.items():
            z=dict(net=get(test,j),spent=get(n,j),abstain=(j==0),absent=get(b[:,:,0],j),
                   real=get(b[:,:,1],j),home=get(t['home'].mean(2),j),demand=get(n,j)>0)
            group={f:v.mean(-1) for f,v in z.items()}
            out.append(dict(width=width,length=length,method=name,**{f:v.mean() for f,v in group.items()},
                            usual=METHODS[np.bincount(j.flat,minlength=len(ids)).argmax()]))
            keep[width,length,name]=group
        assert (options['buy_one']<5).all()
        out.append(dict(width=width,length=length,method='exact',net=.5*length*(DIRECT-FEE)+.5*DIRECT-TUITION,
                        spent=1,abstain=0,absent=0,real=1,home=0,demand=1,usual='analytic'))
    return keep


def score(develop,root,pilot=False):
    out=[]
    z={}
    for width in (16,48,0):
        with np.load(develop/f'lesson_{width}.npz') as f:
            train=dict(f)
        with np.load(root/f'lesson_{width}.npz') as f:
            test=dict(f)
        if pilot:
            c=len(train['keys'])//2
            train={k:v[:c] for k,v in train.items()}
            test={k:v[c:] for k,v in test.items()}
        assert not set(train['keys'])&set(test['keys'])
        z.update(proposal(train,test,width,out))
        keys=test['keys']
    table(root,'coach',out)
    return z,keys

def tests(train,root):
    z,keys=score(train,root)
    def v(m,k='net',l=24,w=16):
        return z[w,l,m][k]
    def diff(a,b,k='net',l=24,w=16):
        return v(a,k,l,w)-v(b,k,l,w)
    checks=[
        ('choice',diff('meta','pay'),'>',.85),
        ('voluntary',diff('meta','none'),'>',1.),
        ('split',diff('edges','top'),'>',.85),
        ('just_count',diff('edges','repeat'),'>',.80),
        ('blind',diff('edges','blind'),'>',.34),
        ('archive',diff('spread','split'),'>',.18),
        ('rank',diff('edges','spread'),'<',.06),
        ('simple',diff('mean','meta'),'>',-.04),
        ('short',v('meta','demand',1),'<',.02),
        ('long',v('meta','spent'),'>',1.9),
        ('early',diff('meta','mean',l=4),'>',.005),
        ('single',diff('meta','buy_one'),'>',.30),
        ('flip0',diff('low','high','absent'),'>',.48),
        ('flip1',diff('low','high','real'),'>',.25),
        ('react',diff('edges','top','real'),'>',.25),
        ('remedy',v('edges','real'),'>',.945),
        ('cost',v('edges','absent'),'<',.16),
        ('distance',v('best'),'<',2.77),
        ('transfer',diff('meta','pay',w=48),'>',1.0),
        ('linear',diff('edges','blind',w=0),'<',.07),
        ('learner',diff('edges','blind')-diff('edges','blind',w=0),'>',.33),
        ('risk',v('meta','home'),'<',.02),
    ]
    grade(root,'coach_tests',checks,keys)


if __name__=='__main__':tests(*map(Path,sys.argv[1:]))
