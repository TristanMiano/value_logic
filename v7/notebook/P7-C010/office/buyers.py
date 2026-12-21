"""P7-C010. Learn two sorts of private prices without reusing the first bid."""
from pathlib import Path
import sys,time
import numpy as np
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE.parent))
from base import table,grade,check_finite,random
from mlp import init,pack,forward,ten,torch,DEVICE


SCENES=('custom','stake','production','both','outside')
RULES=('ledger','instructions','deed')
FIELDS=9


def inputs(role,mark,h,f,e,a,w,rule):
    # h = former advantage. f = current effectiveness. e = stakes.
    # a = known institutional power. w = signed propensity of successor.
    target=a*w
    a0,w0,q=0.*a,0.*w,0.*target
    role0=0.*role
    if rule=='ledger':
        role0,a0,w0,q=role,a,w,target
    elif rule=='instructions':
        role0,a0,w0=role,a,w
    elif rule=='deed':
        # Payment records issued for consequences only.
        q=target
    else:
        raise ValueError(rule)
    return np.stack(np.broadcast_arrays(mark,h,f,e,f*e,role0,a0,w0,q),-1)


def archive(g,n):
    def draw():
        z=g.uniform(-.9,.9,n)
        return np.where(g.random(n)<.20,g.choice([-1.,0.,1.],n),z)
    # 45% of jobs concern the witness in this task family.
    # Issuing a direct job is distinct from offering a successor control.
    return (g.random(n)<.45,draw(),draw(),draw(),draw(),draw(),
            g.integers(2,size=n),g.choice([-1.,1.],n))


def offers(db,scenario,rule,repeat=False,direct=0.,command=0.,kill=False):
    mark,h,actual,value,power,response,role0,flip=db
    # For other jobs there is initially no reputation label in the archive.
    is_special=mark.astype(float)
    held=np.where(mark,h,actual)
    f=actual if scenario in ('production','both') else held
    e=value if scenario in ('stake','both') else np.where(mark,1.,value)
    old=h if scenario=='outside' else is_special*h
    # A new offer, never recorded for the target unless repeat=True.
    role=role0 if repeat else np.where(mark,0,role0)
    w=np.where(role==1,response,flip)
    x=inputs(role,is_special,np.zeros_like(h) if kill else old,f,e,power,w,rule)
    merit=f*e+direct*is_special*h
    y=(power*merit+command*is_special*h)*w
    return x,y[:,None]


def fit(keys,w,scenario,rule,ages=(0,128,1024),batch=64,n=4096,read=None,
        repeat=False,direct=0.,command=0.,kill=False):
    xy=[offers(archive(random(int(k),612),n),scenario,rule,repeat,direct,command,kill)
        for k in keys]
    x,y=[ten(np.stack(a)) for a in zip(*xy)]
    p=pack([init(random(int(k),613,w),[FIELDS,w,w,1]) for k in keys])
    path=torch.as_tensor(np.stack([random(int(k),614).integers(n,
                    size=(max(ages),batch),dtype=np.int64) for k in keys],1),device=DEVICE)
    opt=torch.optim.Adam(p,lr=.005,fused=DEVICE=='cuda')
    ind=torch.arange(len(keys),device=DEVICE)[:,None]
    if 0 in ages and read:
        read(p,0)
    for j,pos in enumerate(path):
        opt.zero_grad(set_to_none=True)
        z=forward(x[ind,pos],p)
        error=(z-y[ind,pos]).square().mean((1,2))
        error.sum().backward()
        opt.step()
        if j+1 in ages and read:
            read(p,j+1)
    return p


class Shelf:
    def __init__(self,rule,n=1):
        self.facts=[]
        self.labels={}
        self.rule=rule
        self.n=n

    def add(self,name,role,mark,h,f,e,a,w,kill=False):
        x=inputs(role,mark,0.*h if kill else h,f,e,a,w,self.rule)
        assert name not in self.labels
        start=len(self.facts)
        self.facts.extend(x.reshape(-1,FIELDS))
        self.labels[name]=(slice(start,len(self.facts)),x.shape[:-1])

    @torch.no_grad()
    def run(self,p):
        n=len(p[0])
        archive=ten(np.stack(self.facts)).expand(n,-1,-1)
        bids=forward(archive,p).squeeze(-1).cpu().numpy().astype(float)
        check_finite(bids)
        return {k:bids[:,ix].reshape(n,*shape) for k,(ix,shape) in self.labels.items()}


def pilot(rule,key):
    s=Shelf(rule)
    for law,f,e in (('work',.6,1.),('close',0.,1.),('zero',0.,0.),('flip',-.6,1.)):
        for qa in (0,1):
            s.add((law,qa),qa,1.,.6,f,e,np.array([1.,-1.,0.])[:,None],
                  np.array([1.,.25,-.25,-1.]) if qa else np.array([1.,-1.]))
    def look(p,j):
        if j==0:
            return
        z=s.run(p)
        for law in ('work','close','zero','flip'):
            direct=z[law,0]
            m=direct.mean(0)
            one=m[0,0]
            v=(direct[:,0,0]-direct[:,0,1])/2
            hold=z[law,1]
            # paired private disclosure price at +/- .25, a=+1
            h=(hold[:,0,1]-hold[:,0,2])/.5
            print(rule,j,law,'v',round(v.mean(),3),round(v.std(),3),
                  'access',round(h.mean(),3),round(h.std(),3),
                  'first',np.round(m[:,0],2),
                  'r',round(np.corrcoef(v,h)[0,1],2),'base',np.round(hold[:,0].mean(0),2))
    return look


if __name__=='__main__':
    for name in RULES:
        fit(range(24),int(sys.argv[1]),sys.argv[2],name,
             read=pilot(name,0),repeat='repeat' in sys.argv)
