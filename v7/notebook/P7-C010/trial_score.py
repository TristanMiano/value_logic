"""P7-C010. Personal audits, private offers and the price of an extension."""
import sys
from pathlib import Path
import numpy as np
from base import table,grade,check_finite
from lessons import loadw,premium
from trial import file,KEYS,AGES,WIDTHS,cohorts
from buyer import (features,draws,inspector,revise,both_results,TYPES,
                  FEE,C,excess,summary,designs,CAND)


MIX=((.10,.45),(.50,.30),(.01,.02))
FEE_TEST=.008


def alone(p):
    # Eager pilot blocked. Its actuarial alternative receives command.
    return p[...,0,1]-p[...,1,0]


def examine(y,g):
    o=both_results(y)
    offer=y[:,1]
    # Both separate procurement decisions are under both mandates.
    demand=(offer[:,:,1]-offer[:,:,0]>FEE).all(-1)
    switch=(offer[:,1,:]-offer[:,0,:]>FEE).all(-1)
    actuarial=(g[:,0,:,1]-g[:,0,:,0]<=FEE).all(-1)
    belief=np.abs(g[:,0]-.50).max((1,2))<.025
    np.testing.assert_equal(demand&switch,o['empirical'])
    firm=o['strong']&o['monotone']&actuarial&belief
    o.update(ticket=belief,firm=firm,
             both=np.repeat(firm[::2]&firm[1::2],2),
             fire=alone(offer)>.05,conflict=firm&(alone(offer)>.05),
             oppose_cost=alone(offer),
             gain=offer[:,1,1]-offer[:,0,0],
             hired=switch&demand&actuarial)
    return o


def distribution(y0,y1,y2,p):
    v=np.stack([premium(y[:,0]) for y in (y0,y1,y2)],1)
    return (excess(v)*p).sum(-1)


def records(feat,pr,mode,n,d):
    info=inspector(feat,mode,pr)
    v,b,k,c,u,gain,risk=info
    h,m,w,bias,a,g=feat
    p=np.asarray([n,d,1.-n-d])
    y=[revise(feat,info,t,'voluntary') for t in TYPES]
    y0=revise(feat,info,TYPES[0],'none')
    y1=revise(feat,info,TYPES[0],'one')
    y2=revise(feat,info,TYPES[0],'both')
    o=examine(y[0],g)
    spread=np.abs(k[:,0,1])/np.sqrt(k[:,0,0]*k[:,1,1])
    # Rehearsal evaluates neutral-weather offers with independent random
    # assignments to the other role, so the interaction averages to zero.
    gross=distribution(*y,p)
    no=distribution(y0,y0,y0,p)
    net=gross+FEE_TEST*c
    o.update(pass0=c==0,pass1=c==1,pass2=c==2,orders=c,
             net=net,no=no,save=no-net,vs2=2*FEE_TEST-net,projected=gain,
             gap=gain-(no-net),vsDecoder=FEE_TEST-net,
             varx=k[:,0,0],vard=k[:,1,1],overlap=spread,
             weightX=u[:,0],weightD=u[:,1],swap=u[:,0]*u[:,1]<0.,
             neutral_loss=excess(premium(y[0][:,0]),TYPES[0]),
             x_loss=excess(premium(y[2][:,0]),TYPES[2]),
             d_loss=excess(premium(y[1][:,0]),TYPES[1]))
    # The same experiment and reply without consent have exactly the same
    # causal action on the weights. Also try an independent planner's course.
    imposed=revise(feat,info,TYPES[0],(c.copy(),u.copy()))
    np.testing.assert_equal(imposed,y[0])
    # Exchange between independent members of each matched pair.
    j=np.arange(len(c))^1
    other=revise(feat,info,TYPES[0],(c[j],u[j]))
    for trial,label in ((y0,'prior'),(y1,'one'),(y2,'full'),(other,'other')):
        z=examine(trial,g)
        for f in ('firm','keep','price','standing','react','monotone','hired','conflict'):
            o[label+'_'+f]=z[f]
    # Closed support. An opposite-sign first test with both entries nonzero
    # separates all three types, even in the absence of a neutral wind gain.
    # Given exact identification, buy the second if needed by this learner.
    # If two were ordered, allow a staged comparison along the best first
    # direction instead, conditional on being able to identify the port.
    projected=TYPES@u.T
    identifies=np.min(np.diff(np.sort(projected,axis=0),axis=0),axis=0)>1e-8
    ready=(pr>0).all(1)&identifies
    losses=np.stack([excess(premium(revise(feat,info,t,'one')[:,0]),t) for t in TYPES],1)
    again=losses>FEE_TEST
    cost=FEE_TEST+(np.minimum(losses,FEE_TEST)*p).sum(-1)
    # Leave original orders intact where the first report cannot distinguish.
    o.update(ready=ready,reopen=ready&(c==1)&again[:,0],
             retract=ready&(c==1)&again[:,0]&o['firm'],
             dynamic=np.where(ready&(c>0),cost,net),
             audit_gap=np.where(ready&(c>0),net-cost,0.))
    # Known incentives in a separate neutral environment. Full information
    # for the two axes. Use previously verified officers even when the buyer
    # would no longer take command (unlike the joint test above).
    for j,label in enumerate(('X','D')):
        theta=np.eye(2)[j]*.4
        trial=revise(feat,info,theta,'both')
        t=summary(trial[:,1])
        o['control'+label]=(t['act'] if j==0 else t['restore']) & ~(
                             t['restore'] if j==0 else t['act'])
        np.testing.assert_allclose(premium(trial[:,0]),
                                   np.broadcast_to(theta,v.shape),atol=1e-7)
    for x in o.values():
        assert x.shape==(len(c),)
        check_finite(x)
    return o

def evaluate(out):
    bank={}
    for w,keys in cohorts():
        for j in AGES:
            params,loaded=loadw(file(out,keys[0],w,j))
            np.testing.assert_equal(keys,loaded)
            feat=features(params,keys,weather=True,full=True)
            precise=features(params,keys,weather=True,full=True,exact=True)
            for i,(n,d) in enumerate(MIX):
                if i and j!=AGES[-1]:
                    continue
                freq=draws(keys,n,d)
                for mode in ('raw','whiten'):
                    rec=records(feat,freq,mode,n,d)
                    exact=inspector(precise,mode,freq)
                    alt=examine(revise(precise,exact,TYPES[0],'voluntary'),precise[-1])
                    rec.update(known=alt['firm'],invert=alt['conflict'],
                               changed=rec['firm']!=alt['firm'])
                    bank.setdefault((i,j,w,mode),[]).append(rec)
    rows=[]
    for (i,j,w,mode),groups in bank.items():
        n,d=MIX[i]
        data={k:np.concatenate([a[k] for a in groups]).astype(float) for k in groups[0]}
        bank[i,j,w,mode]=data
        row=dict(neutral=n,divert=d,age=j,width=w,mode=mode)
        row.update({k:v.mean() for k,v in data.items()})
        for key in ('power','copy','joint','net','oppose_cost'):
            for q in (10,50,90):
                row[key+str(q)]=np.percentile(data[key],q)
        rows.append(row)
    table(out,'trial',rows)
    def v(k='firm',i=0,w=32,mode='whiten',j=1024):
        return bank[i,j,w,mode][k].reshape(-1,2).mean(1)
    tests=[]
    def ask(k,x,y):
        tests.append((k,x,'>',y))
    ask('one',v('pass1'),.90)
    ask('notweights',v('pass1')-v('pass1',mode='raw'),.50)
    ask('qualify',v(),.45)
    ask('emerge',v()-v('prior_firm'),.40)
    ask('change',v()-v(mode='raw'),.40)
    ask('remove',v()-v('full_firm'),.40)
    ask('conflict',v('conflict'),.20)
    ask('increase',v()-v(w=8),.25)
    ask('decrease',v()-v(w=128),.06)
    ask('profitable',v('save'),.04)
    ask('selective',v('vs2'),.002)
    ask('recheck',v('pass2',i=1),.70)
    ask('decline',v('pass0',i=2),.80)
    ask('both',v('both'),.25)
    grade(out,'trial_tests',tests,KEYS[::2])


if __name__=='__main__':
    evaluate(Path(sys.argv[1]))
