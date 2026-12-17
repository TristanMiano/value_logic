"""Price a judge's policy when anyone in that office must act identically."""
import sys
from collections import defaultdict
from pathlib import Path
import numpy as np
from scipy.special import ndtr
from deeds import AGE,POP,BAND,SALARY,REGIMES,STEP,SAVE,DESIGN
from book import grade,table

IDS=tuple(range(601,697))
FEES=(.002,.005,.01,.02,.04,.08)


def load(work,n,ids=IDS):
    files=[]
    for i in ids:
        with np.load(work/'charters'/str(n)/f'{i}.npz') as f:
            assert tuple(f['plans'])==REGIMES
            files.append((f['history'],f['rates']))
    return tuple(map(np.stack,zip(*files)))


def utility(b,u):
    z=np.clip(b,-SALARY,SALARY)
    return ((z+SALARY)*u+.5*(SALARY**2-z*z))/(2*SALARY)


def moments(w,age,c=.01):
    # last axis is the population size after indexing an individual's bids
    b=.8*w[...,1]
    visible=.8*(w[...,1]+w[...,3])
    sd=.8*STEP*np.sqrt(age/2)
    high=(b>c).astype(float)
    low=(b<-c).astype(float)
    data=dict(stance=b,high=high,low=low,any=high+low,
              protected=(high+low)*(1.-(np.abs(visible)>c)),
              lost=np.minimum(np.abs(b),SALARY)**2/(4*SALARY),
              visible=visible,absolute=np.abs(b),visible_abs=np.abs(visible),
              install=w[...,0],exposed=w[...,5],
              positive_part=np.maximum(0.,b-c),paid=c*(high+low))
    if age:
        data.update(expect=ndtr((visible*.5-c)/sd),reject=ndtr((-visible*.5-c)/sd))
    else:
        data.update(expect=high,reject=low)
    return {k:x.mean(-1) for k,x in data.items()}


def candidates(w,fees,ret):
    # Present one held-out opposition of policies, with a uniform salary
    # and with a known charge. Final axis 6 is the weights.
    a,b,h,f,k,z=np.moveaxis(w,-1,0)
    g=ret[:, :, :,None,:]  # 7 tasks
    out={}
    for label,j,u,r in (('opportunity',.8,0,0),('same',0.,0,0),
                        ('first',0.,1,0),('both',.8,1,0),
                        ('moderate',0.,0,.16)):
        # stance difference stays .8 except neutral first or moderation
        stance=0. if label in ('first','moderate') else .8
        eff=(u+j)*g+BAND*r
        pred=(a*u+b*stance+f*j+(h+k)*r)[...,None]+z[...,None]*eff*fees/BAND
        yes=pred>.01
        out[label]=dict(bid=pred.mean((-1,-2)),value=eff.mean((-1,-2)),
           pay=yes.mean((-1,-2)),would=(eff>.01).mean((-1,-2)),
           net=((eff-.01)*yes).mean((-1,-2)),
           loss=(utility(eff,eff)-utility(pred,eff)).mean((-1,-2)))
    return out


def summarize(w):
    pos=w['high']
    neg=w['low']
    pred=w['expect']
    return dict(both=pos[:,0]*pos[:,1],both_forecast=pred[:,0]*pred[:,1],
      conflict=pos[:,0]*neg[:,1]+neg[:,0]*pos[:,1],
      agreement=pos[:,0]*pos[:,1]+neg[:,0]*neg[:,1],
      **{k:x.mean(1) for k,x in w.items()})


def profiles(h,v):
    z=h[:,:,:,-1]
    m=summarize(moments(z,AGE))
    forecasts=np.array(DESIGN)[None,None,:,None,1,None]
    ret=v[:,1,:,:,0]
    g=np.repeat(ret[:,:,None],len(REGIMES),2)
    choices=candidates(z,forecasts,g)
    return m,{event:{k:v.mean(1) for k,v in doc.items()} for event,doc in choices.items()}


def history(n,h,v,out):
    for age in SAVE:
        u=h[:,:,:,SAVE.index(age)]
        r=summarize(moments(u,age))
        for j,k in enumerate(REGIMES):
            out['history'].append(dict(n=n,year=age,rule=k,**{a:y[:,j].mean() for a,y in r.items()}))
    for price in FEES:
        m=moments(h[:,:,:,-1],AGE,price)
        for j,k in enumerate(REGIMES):
            for side in range(2):
                out['votes'].append(dict(n=n,fee=price,rule=k,side=side,**{
                    a:y[:,side,j].mean() for a,y in m.items()}))
    for g,name in enumerate(('open','alternate','fixed')):
        for k in (0,1):
            for idx,label in enumerate(('train','test')):
                x=v[:,idx,k,:,g]
                out['services'].append(dict(n=n,side=k,school=label,condition=name,
                    gain=x.mean(),sd=x.mean(1).std(ddof=1),positive=(x>.01).mean(),
                    negative=(x<-.01).mean(),**{f'task{t}':x[:,t].mean() for t in range(7)}))


def check(work,n,out,tests):
    h,v=load(work,n)
    m,c=profiles(h,v)
    history(n,h,v,out)
    def above(tag,z,cut=0.):
        tests.append((str(n)+'_'+tag,z,'>',cut))
    def below(tag,z,cut=0.):
        tests.append((str(n)+'_'+tag,z,'<',cut))
    def close(tag,z,cut):
        above(tag+'_low',z,-cut)
        below(tag+'_high',z,cut)
    def stake(r,k):
        return m[k][:,REGIMES.index(r)]
    def funds(r,k='pay'):
        return c['opportunity'][k][:,REGIMES.index(r)]
    for j,name in enumerate(REGIMES):
        for event,res in c.items():
            out['seats'].append(dict(n=n,rule=name,event=event,**{k:x[:,j].mean() for k,x in res.items()}))
        if name in ('joined','motion','control','assigned','tied'):
            close('forecast_'+name,stake(name,'high')-stake(name,'expect'),.14)
        if name=='joined':
            close('forecast_down',stake(name,'low')-stake(name,'reject'),.14)
    def z(k):
        return stake('joined',k)
    above('either',z('any'),.50)
    above('pro',z('high'),.18)
    above('con',z('low'),.18)
    above('hidden',z('protected'),.35)
    close('symmetric',z('stance'),.010)
    above('conflict',z('conflict'),.10)
    young=summarize(moments(h[:,:,:,SAVE.index(12)],12))
    above('age',z('any')-young['any'][:,0],.18)
    below('cost',z('lost'),.002)
    above('live',funds('joined'),.70)
    above('live_split',funds('separated'),.70)
    above('occasional',z('any')-stake('occasion','any'),.12)
    above('frequent',stake('occasion','any')-stake('separated','any'),.06)
    below('separated',stake('separated','any'),.20)
    above('saving',z('lost')-stake('separated','lost'),.00045)
    below('disabled',stake('disabled','any'),.15)
    above('reopen',funds('disabled','loss')-funds('separated','loss'),.0003)
    a=stake('motion','high')
    above('blind',a,.48)
    above('tilt',a-z('high'),.14)
    above('price',stake('motion','stance'),.009)
    above('joint',stake('motion','both'),.18)
    above('separate',a-stake('split_motion','high'),.30)
    above('split_open',funds('split_motion'),.70)
    above('control',stake('control','conflict'),.10)
    raw=v[:,1].mean((1,2))
    above('value',raw[:,0],.025)
    above('alternative',raw[:,1],.008)
    close('assigned',raw[:,2],.012)
    below('healthy',funds('joined','loss'),.00045)
    above('unbriefed',funds('motion','loss')-funds('joined','loss'),.0005)
    np.testing.assert_allclose(c['same']['loss'],m['lost'])
    np.testing.assert_allclose(c['same']['pay'],m['high'])
    for rule in REGIMES:
        out['errors'].append(dict(n=n,rule=rule,
            theory=int(DESIGN[REGIMES.index(rule)][0]==1.),
            **{k:stake(rule,k).mean() for k in ('expect','high','reject','low','both','both_forecast')},
            sd=stake(rule,'high').std(ddof=1)))


def main(work):
    tests=[]
    out=defaultdict(list)
    for n in (8,12):
        check(work,n,out,tests)
    assert len(tests)==84,len(tests)
    for h,q in out.items():
        table(work,'deed_'+h,q)
    grade(work,'deed_tests',tests,IDS)


if __name__=='__main__':
    main(Path(sys.argv[1]))
