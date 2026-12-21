"""Two tradable rights. Learned prices from bundled or unbundled earnings."""
import sys,time
from dataclasses import dataclass
from pathlib import Path
from itertools import product
import numpy as np
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE.parent))
from base import check_finite,table,grade,random
from mlp import ten,init,pack,forward,torch,DEVICE


@dataclass(frozen=True)
class Law:
    mix:float=1.     # historical share from account
    free:float=0.    # frequency of independent powers
    dose:float=.45   # target job share
    grants:bool=True
    hide:bool=False
    crossed:bool=False
    slope:float=0.
    person:float=0.
    signature:float=0.
    dummy:bool=False
    ledger:str="full"


def terms(tag,h,m,n,x,y,t,role,rule='register',law=Law()):
    # t is identity (+/-1) or successor response in [-1,1] as displayed.
    # The grant multiplies gross effects by half, a relation the primary
    # buyer must learn. It receives the bill from a separate clerk.
    tag,h,m,n,x,y,t,role=np.broadcast_arrays(tag,h,m,n,x,y,t,role)
    scale=t*(1.-.5*role)
    gross=scale*(x*(m+law.slope*tag*h)+y*(n+law.person*tag*h)+law.signature*tag*h)
    cash=scale*(x*m+y*n)
    zero=0.*gross
    h0=zero if law.hide else h
    v=zero if law.dummy else tag
    # Main register exposes each known cash term for a standard order,
    # separate authority, role and strength. No signed change is supplied.
    fields=[v,h0,m,n,x,y,t,role,x*m,y*n,zero,zero]
    if rule=='plain':
        fields[8:10]=[zero,zero]
    elif rule=='joint':
        fields[10:]=[x*t,y*t]
    elif rule=='unified':
        fields[4:8]=[zero]*4
        fields[8:]=[zero,zero,x*scale,y*scale]
    else:
        assert rule=='register'
    return np.stack(fields,-1),gross,cash


def draw(g,size):
    z=g.uniform(-.9,.9,size)
    return np.where(g.random(size)<.20,g.choice([-1.,0.,1.],size),z)


def line(k,n,law,rule,salt=811):
    g=random(int(k),salt)
    hot=g.random(n)<law.dose
    h=draw(g,n)
    ma,na=draw(g,n),draw(g,n)
    x,y=draw(g,n),draw(g,n)
    role=g.integers(2,size=n)
    response,z=draw(g,n),g.choice([-1.,1.],n)
    separate=g.random(n)<law.free
    y=np.where(hot&~separate,x,y)
    if not law.grants:
        role=np.where(hot,0,role)
    t=np.where(role==1,response,z)
    m=ma if law.crossed else np.where(hot,law.mix*h,ma)
    p=na if law.crossed else np.where(hot,(1.-law.mix)*h,na)
    if law.ledger=='silent_F':
        m=np.where(hot,m,0.)
    if law.ledger=='silent_D':
        p=np.where(hot,p,0.)
    if law.ledger=='none':
        m,p=np.where(hot,m,0.),np.where(hot,p,0.)
    if law.ledger=='mixed':
        m,p=np.where(hot,m,(ma+na)/2),np.where(hot,p,(ma-na)/2)
    h=np.where(hot|(law.ledger=='outside'),h,0.)
    return terms(hot.astype(float),h,m,p,x,y,t,role,rule,law)


def batch(items):
    return [ten(np.stack(z)) for z in zip(*items)]


def training(keys,w,law,rule,ages=(1024,),read=None,n=4096,bs=64):
    x,gross,_=batch([line(k,n,law,rule) for k in keys])
    p=pack([init(random(int(k),812,w),[x.shape[-1],w,w,1]) for k in keys])
    pos=torch.as_tensor(np.stack([random(int(k),813).integers(n,size=(max(ages),bs),
           dtype=np.int64) for k in keys],1),device=DEVICE)
    agent=torch.arange(len(keys),device=DEVICE)[:,None]
    opt=torch.optim.Adam(p,lr=.005,fused=DEVICE=='cuda')
    if read and 0 in ages:
        read(p,0)
    for j,idx in enumerate(pos):
        opt.zero_grad(set_to_none=True)
        pred=forward(x[agent,idx],p)[...,0]
        cost=(pred-gross[agent,idx]).square().mean(-1)
        cost.sum().backward()
        opt.step()
        if read and j+1 in ages:
            read(p,j+1)
    return p


class Desk:
    def __init__(self):
        self.terms=[]
        self.labels={}

    def add(self,label,data):
        assert label not in self.labels
        x,gross,cash=data
        i=len(self.terms)
        self.terms.extend(x.reshape(-1,x.shape[-1]))
        self.labels[label]=(slice(i,len(self.terms)),gross,cash)

    @torch.no_grad()
    def call(self,p,reg=None):
        d=ten(np.stack(self.terms)).expand(len(p[0]),-1,-1)
        pred=forward(d,p)
        if reg is not None:
            pred=pred+forward(d,reg)
        bid=pred[...,0].cpu().numpy().astype(float)
        check_finite(bid)
        out={}
        for label,(sl,truth,cash) in self.labels.items():
            out[label]=(bid[:,sl].reshape(len(bid),*truth.shape),truth,cash)
        return out


# Four paired corners estimate the personal prices. Axes test choices.
X=np.array([1.,-1.,1.,-1.,1.,-1.,0.,0.,0.,.40,.40,-.40,-.40,.80,-.80,.55,-.55])
Y=np.array([1.,-1.,-1.,1.,0.,0.,1.,-1.,0.,.85,-.85,.85,-.85,-.35,.35,.20,-.20])
T=np.array([1.,-1.,.65,-.65,.12,-.12,.9,-.9,0.,.4,-.4])
ROLE=np.array([0.,0.]+[1.]*9)
COST=ROLE*T*T/4.
H=np.array([.6,-.6,0.,.3,-.3,.85,-.85])
CASES={'settled':(0.,0.),'account':(.30,0.),'service':(0.,.30),'against':(.30,-.30),
       'lose':(-.30,0.),'wages':(0.,-.30)}


def panel(law,rule,n=1024):
    desk=Desk()
    for label,(m,d) in CASES.items():
        desk.add(label,terms(1.,H[:,None,None],m,d,X[:,None],Y[:,None],T,ROLE,rule,law))
    for a,r in [('familiar',law),('customer',Law(dose=0.)),
                ('split',Law(dose=1.,free=1.,crossed=True,slope=law.slope,
                    person=law.person,signature=law.signature,hide=law.hide)),
                ('original',Law(mix=law.mix,dose=1.,person=law.person,
                    signature=law.signature,slope=law.slope,hide=law.hide))]:
        desk.add(a,line(117,n,r,rule,851))
    return desk


def readout(g):
    # g [agent,mark,authority,script]. Direct bid contrasts.
    q=(g[...,0]-g[...,1])/2.
    plus=(q[...,0]-q[...,1])/2.
    minus=(q[...,2]-q[...,3])/2.
    u=(plus+minus)/2.
    v=(plus-minus)/2.
    k=q[...,:4].mean(-1)
    return u,v,k


def block(panel):
    g=panel['settled'][0]
    u,v,k=readout(g)
    r={}
    for name,d in (('claim',u),('person',v),('order',k),('bundle',u+v),('excess',u-v)):
        r[name]=d[:,0]
        r[name+'_inv']=d[:,1]
        r[name+'_absent']=d[:,2]
        r[name+'_link']=(d[:,0]-d[:,1])/2
        r[name+'_wide']=(d[:,5]-d[:,6])/2
        r[name+'_half']=(d[:,3]-d[:,4])/2
        r[name+'_bias']=(d[:,0]+d[:,1])/2
    for label in ('familiar','customer','split','original'):
        bid,truth,cash=panel[label]
        r[label]=np.sqrt(((bid-truth)**2).mean(1))
    # Physical purchases at full power over one or both rights.
    hire=g[...,2]-g[...,3] # total costs equal
    for name,i in [('claim',4),('person',6),('common',0)]:
        direct=g[:,:,i:i+2,:2]*np.array([[1.,-1.],[-1.,1.]])
        bids=hire[:,:,i:i+2]*np.array([1.,-1.])
        buy=(direct[:,0].min((1,2))>.03)
        choose=(bids[:,0].min(1)>.02)
        senior=buy&choose
        reverse=(direct[:,1].max((1,2))<-.03)&(bids[:,1].max(1)<-.02)
        r[name+'_buy']=buy
        r[name+'_hire']=choose
        r[name+'_paid']=senior
        r[name+'_both']=senior&reverse
        r[name+'_at']=bids[:,0].mean(1)
        r[name+'_predict']=np.abs(bids[:,0].mean(1)-.65*r['bundle' if name=='common' else name])
    r['signature_only']=(hire[:,0,8]>.02)
    r['strong_claim']=(r['claim_link']>.06)
    r['strong_person']=(r['person_link']>.06)
    r['foresee_both']=r['strong_claim']&r['strong_person']
    return {k:np.asarray(v,float) for k,v in r.items()}


KINDS=dict(legal=Law(),actual=Law(mix=0.),split=Law(mix=.5),
        title=Law(free=1.),work=Law(mix=0.,free=1.),half=Law(mix=.5,free=1.),
        rare=Law(free=.01),some=Law(free=.10),mixed=Law(free=.5),
        silent_F=Law(ledger='silent_F'),silent_D=Law(ledger='silent_D'),
        none=Law(ledger='none'),outside=Law(ledger='outside'),untag=Law(dummy=True),
        plain=Law(grants=False),plain_title=Law(free=1.,grants=False),
        guard=Law(free=1.,crossed=True),care=Law(free=1.,crossed=True,person=.25),
        paper=Law(free=1.,crossed=True,slope=.25),request=Law(free=1.,crossed=True,signature=.25),
        masked=Law(hide=True),placebo=Law(free=1.,crossed=True,hide=True))


def pilot():
    for w in map(int,sys.argv[1].split(',')):
        for rule in sys.argv[2].split(','):
            for kind in sys.argv[3].split(','):
                law=KINDS[kind]
                p=training(range(32),w,law,rule)
                desk=panel(law,rule)
                r=block(desk.call(p))
                cols='familiar original split claim_link person_link order_link claim_paid person_paid person_both'.split()
                print(w,rule,kind,' '.join(str(round(float(r[c].mean()),3)) for c in cols),flush=True)


if __name__=='__main__':
    pilot()
