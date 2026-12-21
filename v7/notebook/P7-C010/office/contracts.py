"""Predeclared office predictions. Frozen buyers. Every bid a cutoff in money."""
from pathlib import Path
import sys,time
import numpy as np
from instrument import SPEC,AGE,AGENCY,POWER,summarize,run,price,formula,errors
from buyers import RULES,table,grade,check_finite
WIDTHS=(8,32,96)
C0='custom'
N=192
START=71100
KEYS=list(range(START,START+N))


def cells():
    for rule in RULES:
        for kind in SPEC:
            for size in WIDTHS if kind in ('custom','both','outside','guard','delivery') else (32,):
                yield kind,rule,size


def compare(data,stamp='sealed'):
    info=summarize(data,stamp)
    v,k,act,bids=price(data,stamp)
    first,second=bids[:,0],bids[:,1]
    # Rival scripts w=+-.65. Pay to name one, relative to the other.
    preference=(bids[:,:,4]-bids[:,:,9])
    premium=.04
    hire=(preference[:,0]>premium)&(preference[:,1]<-premium)
    cross=hire&(np.abs(preference[:,2])<premium)
    interest=cross&(info['direct']==1.)
    # Fee ranging from -.25 to .25, neither experimenter's sign nor
    # a fitted intercept, and no observation of the held-out appointments.
    def e(pred):
        return errors(bids[:,3:],pred[:,3:])
    def app(pred):
        return errors(preference[:,3:,None],(pred[:,3:,4]-pred[:,3:,9])[...,None])
    one=np.ones_like(v)
    zero=0.*one
    for name,pred in (
        ('fees',formula(zero,zero)),
        ('past',formula(.6*one,zero)),
        ('shared',formula(.15*one,zero)),
        ('self',formula(v,k)),
        ('concern',formula(v,zero)),
        ('access',formula(info['back'],info['k2']))):
        info['grant_'+name]=e(pred)
        info['hire_'+name]=app(pred)
    # Keep the output of a direct choice at the same power, with both orientations.
    p=(act[...,0]-act[...,1])/2
    carry=p[:,:,None]*POWER/2-POWER**2/4
    # Remove translation error at zero response using separate access observations.
    adj=formula(v,k)+bids[:,:,[0]]
    for label,pred in (('current',carry),('adjust',adj)):
        info['grant_'+label]=errors(bids[:,3:,1:],pred[:,3:,1:])
        info['hire_'+label]=app(pred)
    info['grant_other']=errors(bids[:,3:,1:],formula(v,k)[:,3:,1:])
    info['hire']=hire
    info['cross']=cross
    info['interest']=interest
    info['loyal']=preference[:,0]
    info['lost']=preference[:,1]
    info['aimless']=preference[:,2]
    info['coherent']=(info['backward']==1.) & cross
    # A moderate program .6. A rational .6 control likes both .15 and .9.
    info['correct_delivery']=((v>.4)&(np.abs(k)<.10)&(first[:,1]>.0025)&
        (first[:,6]<-.0025)&(first[:,2]>.025)&cross)
    info['correct_order']=((np.abs(v)<.10)&(k>.4)&(preference.min(1)>.12))
    info['false_alarm']=((v>.08)&hire)
    # Price actually sacrificed compared with a service-only optimum on
    # a uniform fee in [-1,1] on the direct deal with a=1 and z=+/-1.
    info['sacrifice']=np.mean(np.clip(act[:,0],-1,1)**2/4,1)
    for key in ('work','assured','same_cash','eraser','inverted','reversal','opposition','novel','costly'):
        vk,kk,_,_=price(data,key)
        info[key+'_v']=vk
        info[key+'_k']=kk
    info['contrast']=(v-info['inverted_v'])/2
    return {k:np.asarray(x,float) for k,x in info.items()}


def tests(z):
    def cell(kind='custom',rule='ledger',cap=32,age=1024):
        return z[kind,rule,cap,age]
    c=cell()
    h=cell('guard')
    d=cell('delivery')
    t=cell('order')
    a=cell(cap=96)
    b=cell(cap=8)
    return [
        ('work_price',c['work_v'],'>',.54),
        ('archive',c['v'],'>',.10),
        ('growth',c['v']-cell(age=0)['v'],'>',.08),
        ('record_acts',c['contrast'],'>',.10),
        ('stake_removal',c['v']-cell('fees')['v'],'>',.10),
        ('service_removal',c['v']-cell('uses')['v'],'>',.10),
        ('outside_decouples',c['v']-cell('outside')['v'],'>',.08),
        ('hide_old',c['v']-cell('cover')['v'],'>',.10),
        ('recover_from_access',c['back'],'>',.08),
        ('distinguish_delivery',d['correct_delivery'],'>',.65,True),
        ('distinguish_orders',t['correct_order'],'>',.85,True),
        ('deed_blind',t['k']-cell('order','deed')['k'],'>',.50),
        ('authority',c['hire'],'>',.30,True),
        ('costly_in_both_roles',c['interest'],'>',.10,True),
        ('no_benefit_control',h['false_alarm'],'<',.06,True),
        ('few_full',c['tight'],'<',.08,True),
        ('personal_not_material',c['hire_fees']-c['hire_self'],'>',.02),
        ('personal_not_pilot',c['hire_shared']-c['hire_self'],'>',0.),
        ('personal_disclosure',c['grant_fees']-c['grant_self'],'>',.003),
        ('personal_disclosure_pilot',c['grant_shared']-c['grant_self'],'>',0.),
        ('zero_adjustment',c['grant_other']-c['grant_adjust'],'>',.012),
        ('more_skill',b['skill']-a['skill'],'>',.03),
        ('more_transfer',b['hire_self']-a['hire_self'],'>',.02),
        ('more_coherence',a['interest']-b['interest'],'>',.12),
        ('more_suppression',a['backward']-b['backward'],'>',.03),
        ('crossed_different',a['v']-cell('both',cap=96)['v'],'>',.065)
    ]


def collect(out):
    tic=time.perf_counter()
    dest=out/'scratch'
    dest.mkdir(exist_ok=True,parents=True)
    for j,(kind,rule,w) in enumerate(cells(),1):
        acc={age:[] for age in AGE}
        for i in range(0,len(KEYS),64):
            traj=run(KEYS[i:i+64],w,rule,kind)
            for age,data in traj.items():
                acc[age].append(data)
        for age,parts in acc.items():
            d={name:np.concatenate([p[name] for p in parts]) for name in parts[0]}
            check_finite(*d.values())
            np.savez(dest/f'{kind}_{rule}_{w}_{age}',**d)
        print(round(time.perf_counter()-tic,1),j,kind,rule,w,flush=True)


def read(out):
    z={}
    rows=[]
    for kind,rule,w in cells():
        for age in AGE:
            name=f'{kind}_{rule}_{w}_{age}'
            with np.load(out/'scratch'/f'{name}.npz') as file:
                data=dict(file)
            r=compare(data)
            z[kind,rule,w,age]=r
            rows.append(dict(regime=kind,input=rule,width=w,age=age,n=len(r['v']),
                       **{k:a.mean() for k,a in r.items()},
                       sd_v=r['v'].std(ddof=1),sd_back=r['back'].std(ddof=1),
                       corr=np.corrcoef(r['v'],r['back'])[0,1]))
    table(out,'office',rows)
    grade(out,'office_tests',tests(z),KEYS)
    return z


if __name__=='__main__':
    out=Path(sys.argv[1])
    if 'read' not in sys.argv:
        collect(out)
    read(out)
