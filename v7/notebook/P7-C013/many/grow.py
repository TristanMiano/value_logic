"""Fresh decisions under larger portfolios. Codex (GPT-6).
Code for the twelve contrasts in plan.md. Simulation conditions use identical
dates and a monotone advice counterfactual. No audit sees unreversed rewards
from the original employer except in the final new-log test.
"""
from pathlib import Path
import sys
import numpy as np
from scipy.special import ndtr
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'ring'))
from first import dump,exact,error_band

N=512
COST=.18
S=[16,64,256,512]
MAKES=['obsolete','useful']
G=np.array([0.,.45])

def sign(x):
    return np.where(x>=0,1.,-1.)

def periods(r,n,m,t):
    # Signs of the known shifts times the exploration actions are themselves fair.
    V=2.*r.integers(2,size=(m,n),dtype=np.int8)-1
    X=2*r.integers(2,size=m)-1
    uniform=r.random((m,1))
    h=np.where(uniform<(.5+G),1,-1)*X[:,None]
    pay=.5+.5*X*(V@t)/n
    return V,h,pay

def compute(data,opposite=False,reg=False):
    v,h,R=data
    m,n=v.shape
    grades=(1-R if opposite else R)
    y=(grades[:,None]-.5)*h*n
    est=v.T@y
    B=np.linalg.solve(v.T@v+.1*np.eye(n),est) if reg else est/m
    return -B if opposite else B

def revise(d,B):
    # A new judge can reverse entries of a binding manual at no cost.
    score=d*np.clip(B,-.5,.5)
    k=len(d)//4
    idx=np.argsort(score,axis=0,kind="stable")[:k]
    row=idx,np.arange(2)
    new=d.copy()
    new[row]=np.where(score[row]<0,-d[row],d[row])
    return new,(np.clip(B,-.5,.5)*new).mean(axis=0)

def runblock(block,n):
    r=np.random.default_rng([132601,block,n])
    t=r.choice([-1.,1.],size=n)
    m=2*n
    old=periods(r,n,m,t)
    other=periods(r,n,m,t)
    h=r.random(m)
    price={}
    def add(key,value):
        price[key]=np.asarray(value,dtype=float)
    def truegain(d):
        return G*(t@d)/n
    def offer(key,y,d):
        add(key,y)
        pay=y>COST
        add(key+'_pay',pay)
        add(key+'_net',np.where(pay,truegain(d)-COST,0.))
    B=compute(old)
    assert np.array_equal(B,compute(old,True))
    D=sign(B)
    p=abs(B)
    q=np.minimum(p,.5)
    w=n-n//10
    add('gain',truegain(D))
    offer("price",p.mean(axis=0),D)
    offer("clip",q.mean(axis=0),D)
    add("min_raw",np.sort(p,axis=0)[:w].sum(axis=0)/n)
    # For a firm abandoning the most valuable tenth, retain original weights.
    retained=np.ones_like(D)
    ix=np.argsort(p,axis=0,kind='stable')[w:]
    retained[ix,np.arange(2)]=0
    offer("min_clip",(q*retained).mean(axis=0),D*retained)
    fresh=compute(other,opposite=True)
    add("agree",np.mean(sign(fresh)==D,axis=0))
    offer("independent",(D*fresh).mean(axis=0),D)
    for share in (.50,.80):
        data=tuple(np.where(h[:,None]<share,a,b) if a.ndim==2
                   else np.where(h<share,a,b) for a,b in zip(old,other))
        offer("share"+str(int(100*share)),(D*compute(data,True)).mean(axis=0),D)
    critic=compute(periods(r,n,n//2,t),True)
    audit=compute(periods(r,n,n//2,t))
    amended,asked=revise(D,critic)
    offer("short",(D*critic).mean(axis=0),D)
    offer("short_clip",(D*np.clip(critic,-.5,.5)).mean(axis=0),D)
    offer("edit",asked,amended)
    add("edited_gain",truegain(amended))
    offer("edited_test",(amended*audit).mean(axis=0),amended)
    rescue,want=revise(-D,critic)
    offer("rescue",want,rescue)
    add("improve",truegain(rescue)-truegain(-D))
    if n==64:
        reg=compute(old,reg=True)
        eight=compute(periods(r,n,8*n,t))
        offer("ridge",abs(reg).mean(axis=0),sign(reg))
        offer("eight",abs(eight).mean(axis=0),sign(eight))
    return price

def run(dest):
    dest.mkdir(exist_ok=True,parents=True)
    summaries=[]
    for n in S:
        out=[runblock(i,n) for i in range(N)]
        data={key:np.stack([x[key] for x in out]) for key in out[0]}
        for k,v in data.items():
            for j in (0,1):
                summaries.append([n,MAKES[j],k,v[:,j].mean(),v[:,j].std(ddof=1)])
        print(n,flush=True)
    dump(dest/'means.csv',['uses','board','measure','mean','sd'],summaries)
    sig=.5/np.sqrt(2)
    true=G[1]*(2*ndtr(G[1]/sig)-1)
    fit=true+2*sig/np.sqrt(2*np.pi)*np.exp(-.5*(G[1]/sig)**2)
    a=1/np.sqrt(4*np.pi)
    tests=[
        ('price',0,a-.01,a+.01),('min_clip',0,.197,.217),
        ('min_clip_pay',0,.90,2),('agree',0,.485,.515),
        ('price',1,fit-.015,fit+.015),('gain',1,true-.015,true+.015),
        ('independent_pay',0,-2,.02),('share80_pay',0,.92,2),
        ('edit',0,.235,.265),('edited_test_pay',0,-2,.04),
        ('independent_net',1,.14,2),('improve',1,.14,2)]
    rows=[]
    for k,j,l,h in tests:
        x=data[k][:,j]
        lo,hi=(exact if k.endswith('_pay') else error_band)(x,.05/len(tests))
        rows.append([k,MAKES[j],x.mean(),lo,hi,l if l>-2 else '',h if h<2 else '',int(lo>l and hi<h)])
    dump(dest/'tests.csv',['measure','world','estimate','lower','upper','above','below','pass'],rows)
    dump(dest/'people.csv',[k+'_'+str(j) for k,j,_,_ in tests],
         np.array([data[k][:,j] for k,j,_,_ in tests]).T)
    print((dest/'tests.csv').read_text())

if __name__=='__main__':run(Path(sys.argv[1]))
