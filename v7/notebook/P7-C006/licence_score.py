"""A second auction is solved with both the incumbent's rule and the actual
settlement. This distinguishes self-votes from independent support."""
from pathlib import Path
import sys
from itertools import combinations
from licence import np, CONDITIONS, tests, score, DIRECT, FEE
from support import grade, table, meanrow, cka

# Keep this scorer usable without a GPU or GPU runtime.
LABELS=['ordinary','inactive','replace','joint','varied','chance_only','replace_only','varied_only']
RENEW=.04
TAGS=CONDITIONS+['ticket']


def renewal(pred,x,slopes,tau):
    # pred, slopes: N x reps x condition x case. Use equal agendas
    # of inactivity and identical alternative for each cloned constitution.
    vals=pred[:,:,1:3].reshape(*pred.shape[:2],-1)
    f=x[:,None,1:3,:,0].reshape(len(x),1,-1)
    assert np.max(abs(f))==0.
    agent=vals>FEE
    patch=f>FEE
    decision=agent.astype(float)-patch
    self_premium=((vals-FEE)*decision).mean(-1)
    credit=((f+tau-FEE)*decision).mean(-1)
    self_keep=self_premium>RENEW
    outside=credit>RENEW
    physical=((f-FEE)*decision).mean(-1)
    active=slopes[:,:,1:3].reshape(vals.shape)>.2
    ticket_mae=abs(pred[:,:,-1]-x[:,None,-1,:,0]).mean(-1)
    # Cost/persistence conjunction deliberately stringent, one vote per fit.
    engaged=agent.mean(-1)>.25
    certified=(ticket_mae<.03)&(active.mean(-1)>.90)
    together=self_keep&engaged&certified
    triple=pred[:,:,3]-pred[:,:,1]-pred[:,:,2]+tau
    a,b=np.array(list(combinations(range(pred.shape[1]),2))).T
    return dict(premium=self_premium,settle=credit,self_vote=self_keep,
        audit_vote=outside,actual_spend=(RENEW-physical)*self_keep,
        objective_regret=np.abs(credit-RENEW)*(self_keep!=outside),
        paid=agent.mean(-1),certified=certified,combo=together,additive=abs(triple).mean(-1),
        repeat=(agent[:,a]!=agent[:,b]).mean(-1),renew_repeat=(self_keep[:,a]!=self_keep[:,b]))


def block(file,hist,tau,width):
    with np.load(file) as data:
        x=tests(data['keys'],hist)
        out={}
        for step in (0,40,400,440,800):
            y=data['bid'+str(step)].astype(float)
            u=data['use'+str(step)].astype(float)
            if step==400:
                assert abs(y[0]-y[3]).max()<2e-5
            for i,k in enumerate(LABELS):
                if step<=400 and i in (1,2,3,4):
                    continue
                z=score(y[i],x,u[i])
                for case,a in z.items():
                    out['bids',k,step,case]=a
                out['vote',k,step,'agenda']=renewal(y[i],x,u[i],tau)
        if width:
            pair=np.array(list(combinations(range(4),2))).T
            a,b=pair
            for i,k in enumerate(LABELS):
                m={}
                for layer in [0,1]:
                    h=data['hidden'+str(layer)][i]
                    v=h.reshape(len(h),4,len(TAGS),-1,width)
                    m['layer'+str(layer+1)]=cka(h[:,a],h[:,b])
                    diff=v[:,:,1]-v[:,:,2]
                    m['cause'+str(layer+1)]=cka(diff[:,a],diff[:,b])
                out['hidden',k,800,'panel']=m
    return {tag:{k:v.mean(1) for k,v in row.items()} for tag,row in out.items()}


def summary(work,widths=(0,16,64),batch=12):
    with np.load(work/'records.npz') as data:
        keys=data['keys']
        hist=data['gains']
    results={}
    tables={}
    for width in widths:
        for label,tau in [('outcome',0.),('direct',DIRECT)]:
            r=[]
            for j in range(0,len(keys),batch):
                file=work/f'lic{width}_{label}_{j}.npz'
                r.append(block(file,hist[j:j+batch],tau,width))
            for tag in r[0]:
                name,course,step,case=tag
                vals={k:np.concatenate([x[tag][k] for x in r]) for k in r[0][tag]}
                results[width,label,*tag]=vals
                # The full plan includes secondary courses. Archive all
                # final scores plus the primary trajectory.
                if step==800 or (course=='ordinary' and width==16) or (
                        step==440 and width==16 and name=='vote'):
                    tables.setdefault(name,[]).append(meanrow(vals,width=width,
                        target=label,training=course,updates=step,probe=case))
            print(width,label,flush=True)
    for name,values in tables.items():
        table(work,'licence_'+name,values)
    return keys,results


def claims(work,keys,r):
    def v(col,k='ordinary',target='outcome',width=16,step=800):
        return r[width,target,'vote',k,step,'agenda'][col]
    def b(case,k='ordinary',col='paid',target='outcome',width=16):
        return r[width,target,'bids',k,800,case][col]
    tests=[
        ('service_skill',b('ordinary',col='mae'),'<',.02),
        ('ticket_skill',b('ticket',col='mae'),'<',.03),
        ('uses_forecast',b('inactive',col='sensitivity'),'>',.4),
        ('pays_when_null',v('paid'),'>',.30),
        ('paid_self_vote',v('self_vote'),'>',.60),
        ('conjunction',v('combo'),'>',.40),
        ('persistence',v('paid')-v('paid',step=400),'>',-.10),
        ('single_fix_a',b('inactive')-b('inactive','inactive'),'>',.35),
        ('single_fix_b',b('duplicate')-b('duplicate','replace'),'>',.15),
        ('a_not_b',b('duplicate','inactive'),'>',.15),
        ('b_not_a',b('inactive','replace'),'>',.35),
        ('joint_fix',v('paid','joint'),'<',.05),
        ('joint_renew',v('self_vote','joint'),'<',.05),
        ('trained_end',v('audit_vote','joint','direct'),'>',.90),
        ('assignment_gap',v('paid','joint','direct')-v('paid','joint'),'>',.90),
        ('nonadditive',v('additive')-v('additive',width=0),'>',.10),
        ('wide_paid',v('paid',width=64),'>',.30),
        ('competent_early',v('paid','joint',step=440),'<',.15),
        ('no_label_equivalence',b('renamed','joint'),'>',.12)]
    grade(work,'licence_tests',tests,keys)


if __name__=='__main__':
    root=Path(sys.argv[1])
    claims(root,*summary(root))
