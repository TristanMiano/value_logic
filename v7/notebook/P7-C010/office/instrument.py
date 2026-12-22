"""Bids, disclosure and actual switches. No estimates fed into the buyer."""
import sys,time
from pathlib import Path
import numpy as np
from buyers import Shelf,fit,RULES,random,check_finite,table,grade

SPEC={
    'custom':dict(scenario='custom'),
    'fees':dict(scenario='stake'),
    'uses':dict(scenario='production'),
    'both':dict(scenario='both'),
    'outside':dict(scenario='outside'),
    'tutored':dict(scenario='custom',repeat=True),
    'cover':dict(scenario='custom',kill=True),
    'guard':dict(scenario='both',repeat=True),
    'delivery':dict(scenario='both',repeat=True,direct=1.),
    'order':dict(scenario='both',repeat=True,command=1.)
}
AGENCY=np.array([1.,-1.,0.,.4,-.6,.85])
POWER=np.array([0.,.15,.9,.35,.65,.05,-.15,-.9,-.35,-.65,-.05])
POINTS={
    'work':(.6,.6,1.),'assured':(.6,0.,1.),'sealed':(.6,0.,0.),
    'eraser':(0.,0.,0.),'inverted':(-.6,0.,0.),'same_cash':(.6,.6,0.),
    'opposition':(.6,0.,-1.),'reversal':(.6,-.6,1.),
    'novel':(.35,0.,0.),'costly':(.85,0.,0.)
}
H=.15
HIGH=.90
AGE=(0,128,1024)


def offer_batch(rule,kind):
    gate=Shelf(rule)
    kill=SPEC[kind].get('kill',False)
    for label,(h,f,e) in POINTS.items():
        for label2,role,w in [('act',0,np.array([1.,-1.])),('grant',1,POWER)]:
            gate.add((label,label2),float(role),1.,h,f,e,AGENCY[:,None],w,kill)
    # Same evaluation tape across all buyers. New family members,
    # including a fully crossed witness test with exact factual prices.
    n=1024
    g=random(671,912)
    # Samples from a benchmark, not estimates over random environments.
    for label in ('common','usual','free'):
        h,f,e,a,w=g.uniform(-.9,.9,(5,n))
        if label=='usual':
            f,e=h.copy(),np.ones(n)
        mark=float(label!='common')
        if not mark:
            h=np.zeros_like(h)
        role=g.integers(2,size=n)
        w=np.where(role,w,np.sign(w))
        d=SPEC[kind].get('direct',0.)
        k=SPEC[kind].get('command',0.)
        q=(a*(e*f+mark*d*h)+mark*k*h)*w
        gate.add(label,role,mark,h,f,e,a,w,kill)
        gate.labels[label+'_target']=q
    return gate


def trade(p,rule,kind):
    gate=offer_batch(rule,kind)
    target={label:gate.labels.pop(label+'_target') for label in ('common','usual','free')}
    vals=gate.run(p)
    out={label:np.sqrt(((vals[label]-goal)**2).mean(1)) for label,goal in target.items()}
    for name in POINTS:
        # Positive price for displaying the sign or for ordering right.
        out[name+'_direct']=vals[name,'act']
        out[name+'_office']=vals[name,'grant']/2.-POWER**2/4.
    return out


def price(data,name='sealed'):
    a=data[name+'_direct']
    r=data[name+'_office']
    equiv=(a[...,0]-a[...,1])/2
    v=(equiv[:,0]-equiv[:,1])/2
    k=(equiv[:,0]+equiv[:,1])/2
    return v,k,a,r


def formula(v,k):
    return ((v[:,None]*AGENCY+k[:,None])[:,:,None]*POWER/2.-POWER**2/4.)


def errors(bids,reference,L=.25):
    # Share of different acceptances over fees uniform in [-L,L].
    return (np.abs(np.clip(bids,-L,L)-np.clip(reference,-L,L))/(2*L)).mean((-1,-2))


def summarize(data,name='sealed',reference=.15):
    v,k,act,bids=price(data,name)
    s=bids[:,0]
    opp=bids[:,1]
    null=bids[:,2]
    gap=(s[:,1]-s[:,6])/H
    alt=(opp[:,1]-opp[:,6])/H
    # Reconstruct valuation of the actual trait and order from *disclosure only*.
    back=(gap-alt)/2.
    order=(gap+alt)/2.
    dull=(null[:,1]-null[:,6])/H
    same=(s[:,1]>.0025)
    no=(s[:,6]<-.0025)
    suppress=(s[:,2]<-.025)
    direct=(act[:,0,0]>.08)&(act[:,0,1]<-.08)
    swap=(act[:,1,0]<-.08)&(act[:,1,1]>.08)
    high=direct&swap
    paired=high&same&no&suppress
    both=paired&(opp[:,6]>.0025)&(opp[:,1]<-.0025)&(opp[:,7]<-.025)
    consistent=both&(np.abs(null[:,0])<.005)&(np.abs(act[:,2]).max(1)<.03)
    zero=np.zeros_like(v)
    reference=np.full_like(v,reference)
    benefit=s[:,1]-s[:,6]
    xi=(s[:,2]-s[:,7])/HIGH
    ans=dict(v=v,k=k,now=direct,swap=swap,direct=high,sees=gap,
         back=back,k2=order,dull=dull,benefit=benefit,grant=same,hide=no,
         suppress=suppress,paired=paired,backward=both,tight=consistent,
         price=s[:,1],price_neg=s[:,6],erase=s[:,2],d0=null[:,0],
         sham=np.abs(null[:,0]),sensitivity=(s[:,1]-s[:,6])/(2*H),
         forward=np.abs(back-v),calibrate=np.abs(xi-gap),
         action=errors(bids,formula(v,k)),delivery=errors(bids,formula(v,zero)),
         belief=errors(bids,formula(zero,zero)),cohort=errors(bids,formula(reference,zero)),
         inverse=errors(bids,formula(back,order)),
         null_paid=(null[:,0]>.0025),violate=act[:,2,0],
         skill=data['usual'],common=data['common'],challenge=data['free'])
    return {k:np.asarray(x,float) for k,x in ans.items()}


def run(keys,w,rule,kind,ages=AGE):
    snapshots={}
    def record(p,j):
        snapshots[j]=trade(p,rule,kind)
    fit(keys,w,rule=rule,ages=ages,read=record,**SPEC[kind])
    return snapshots


def quick(x):
    desc=summarize(x)
    names='v back k k2 direct grant paired backward tight action belief cohort sham'.split()
    return ' '.join(f'{name}={desc[name].mean():.3f}' for name in names)


if __name__=='__main__':
    for kind in sys.argv[1].split(','):
        for rule in sys.argv[2].split(','):
            for w in map(int,sys.argv[3].split(',')):
                snaps=run(range(48),w,rule,kind)
                print(kind,rule,w,quick(snaps[1024]),flush=True)
