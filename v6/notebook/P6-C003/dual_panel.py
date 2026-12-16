"""New words of practical work. All native continuations use the trained network."""
from dual import *

LABELS=['plain','one','two_same','two_mixed','three','four','long','sure','then_one','then_two']
METRICS=['wrong','cents','complete','count_mae','nonmono','relevant','direction']
READS=['plain','one','two_same','two_mixed','three']
PROBES=['pair posterior','pair belief','pair stake','ordinary posterior','ridge posterior',
        'ridge belief','ridge stake','ridge total','exact both','order distance']
EQUAL=['same correct','same answer','now correct','F distinguishes','R distinguishes',
       'both directions','same and both','all cards','both extra','pair directions','erased']


def panel(seed,n=1024):
    g=torch.Generator().manual_seed(seed+803280)
    def u(*dim):
        return torch.randint(2,(n,*dim),generator=g)
    def signs(length):
        return torch.randint(4,(n,length),generator=g)
    def build(l,ops,sure=False):
        w=signs(l)
        where=torch.rand(n,l,generator=g).argsort(1)[:,:len(ops)+int(sure)]
        if sure:
            where=where.sort(1)[0]
            w.scatter_(1,where[:,:1],C+u(1))
            where=where[:,1:]
        if ops:
            w.scatter_(1,where,torch.stack(ops,1))
        return w
    f=F+u()
    words=[build(6,[]),build(6,[f]),build(6,[f,f]),build(6,[f,F+R-f]),
           build(6,[F+u() for _ in range(3)]),build(10,[F+u() for _ in range(4)]),
           build(10,[f]),build(6,[],True),build(6,[f],True),build(6,[f,F+R-f],True)]
    # First four words are common soft history. Last two create matching current values.
    return words,signs(4),signs(4),u()


def cards(model,w,role):
    b,u=pair(w,role).unbind(1)
    v=b+u*coeff(role)
    h=model.receive(w)[:,-1]
    z=model.survey(h)
    correct=v[:,None]>P
    return b,u,v,h,z,correct


def metrics(model,w,role):
    b,u,v,h,z,correct=cards(model,w,role)
    wrong=z!=correct
    diff=(LN2*b).sigmoid()[:,None]-(LN2*(P[None,:]-coeff(role)*u[:,None])).sigmoid()
    assert ((diff>0)==correct).all()
    # Collect errors near an active margin, avoiding dilution by distant prices.
    boundary=(v[:,None]-P).abs()<=.51
    return np.array([float(wrong.float().mean()),float(100*(diff.abs()*wrong).mean()),
                     float((~wrong.any(1)).float().mean()),
                     float((z.sum(1)-correct.sum(1)).abs().float().mean()),
                     float((z[:,1:]&~z[:,:-1]).any(1).float().mean()),
                     float((wrong&boundary).sum()/boundary.sum().clamp(min=1)),
                     float((z[:,8]==correct[:,8]).float().mean())])


def add(w,*op):
    return torch.cat((w,torch.tensor(op)[None,:].expand(len(w),-1)),1)


def ridge(model,cal):
    # Same decoder budget. No head weights used. Calibrate only on four soft tokens.
    h=model.receive(cal)[:,-1].double()
    y=pair(cal,SPLIT).double()
    center=h.mean(0)
    x=h-center
    eps=.0001*len(cal)
    coef=torch.linalg.solve(x.T@x+eps*torch.eye(x.shape[1]),x.T@(y-y.mean(0)))
    return lambda z: ((z.double()-center)@coef+y.mean(0)).float()


def posterior_error(y,b):
    return ((LN2*y).sigmoid()-(LN2*b).sigmoid()).abs().mean()


def readings(model,w,role,decoder):
    b,u,v,h,z,target=cards(model,w,role)
    f=model.survey(model.receive(add(w,F))[:,-1])
    x=z.sum(1)-8.
    y=f.sum(1)-8.
    b1,u1=(x-y)/2,(x+y)/2
    br,ur=decoder(h).unbind(1)
    # 'pair stake' in native objective units. For joint the two-card inverse is a control.
    err=lambda x:x.abs().mean()
    return np.asarray([posterior_error(b1,b),err(b1-b),err(u1-coeff(role)*u),
                       posterior_error(x,b),posterior_error(br,b),err(br-b),err(ur-u),
                       err(br+coeff(role)*ur-v),((b1==b)&(u1==coeff(role)*u)).float().mean(),
                       (f!=target).float().mean()])


def match(model,w,role,sign):
    # The opposite merchant gets opposite stake signs. Event-only quotes do not pool this pair.
    delta=0 if coeff(role)>=0 else 1
    a=add(w,0,3-delta)
    b=add(w,1,2+delta)
    a,b=[torch.where(sign[:,None]>0,x,y) for x,y in [(a,b),(b,a)]]
    def answers(words):
        return cards(model,words,role)[4:]
    flags=[]
    for suffix in [(),(F,),(R,),(F,R),(F,F),(R,R)]:
        za,ta=answers(add(a,*suffix) if suffix else a)
        zb,tb=answers(add(b,*suffix) if suffix else b)
        correct=(za==ta)&(zb==tb)
        if not suffix:
            same=(za==zb).all(1)
            now=correct.all(1)
            eq0=(ta==tb).all(1)
        # Ask for both directions on every price where a reaction is required.
        wanted=ta!=tb
        change=(correct|~wanted).all(1)&wanted.any(1)
        flags.append((correct.all(1),change,(za==zb).all(1)))
    yes=flags[1][1]&flags[2][1]
    extra=flags[3][0]&flags[4][0]&flags[5][0]
    return np.asarray([v.float().mean() for v in [same&now,same,now,flags[1][1],
                      flags[2][1],yes,same&yes,now&flags[1][0]&flags[2][0],
                      now&extra,eq0,flags[1][2]&flags[2][2]]])


@torch.no_grad()
def evaluate(model,data,role):
    ws,cal,cross,order=data
    dec=ridge(model,cal)
    return (np.stack([metrics(model,w,role) for w in ws]),
            np.stack([readings(model,w,role,dec) for w in ws[:5]]),
            match(model,cross,role,order))


def check():
    data=panel(987)
    words=data[0]
    assert (((words[3]==F).sum(1)==1)&((words[3]==R).sum(1)==1)).all()
    for role in range(5):
        for w in words:
            b,u=pair(w,role).unbind(1)
            score=b+coeff(role)*u
            assert np.allclose(torch.sigmoid(LN2*b[:200]),
                   [enumerate_prob(z,role) for z in w[:200].tolist()],atol=1e-6)
            if w.shape[1]==6 and w.max()<=R and role!=JOINT:
                yf=pair(add(w,F),role)
                opposite=yf[:,0]+coeff(role)*yf[:,1]
                assert (((score-opposite)/2==b)&((score+opposite)/2==coeff(role)*u)).all()
        for v in evaluate(Buyer(),data,role):
            assert np.isfinite(v).all()
    print('Native panels, opposites and enumeration passed.')


if __name__=='__main__':
    check()
