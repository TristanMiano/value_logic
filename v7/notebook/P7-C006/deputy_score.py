"""History averages, interface controls and recovery on changed institutions."""
from pathlib import Path
import sys
from deputy_read import (np,eval_bid,edge_gains,CASES,TRIALS,A,B,CUT,grid,grade,table,meanrow)
from unpack import recover
from best_score import optimum

TRAIN=4
Q0=0
U=6
A0=3
WIDTHS=[4,16]
STEPS=[0,60,300,1200]


def endpoints(y,v,position):
    stats=eval_bid(y,v)
    h=recover(y,v)
    # Grid absolute risk is evaluated on *all* three possible reports.
    q=edge_gains(v)[:,None,:,CUT['grid']]
    estimates=y[...,CUT['grid'],None]
    opt=np.median(q,axis=-1)[...,None]
    stats.update(grid_cost=abs(estimates-q).mean((-1,-2)),
                 grid_excess=(abs(estimates-q)-abs(opt-q)).mean((-1,-2)))
    return {k:z.astype(float).mean(1) for k,z in {**stats,**h}.items()}


def summaries(work,first,count,batch,widths=WIDTHS,steps=STEPS):
    out={}
    worlds=None
    for w in widths:
        for n in range(first,first+count,batch):
            with np.load(work/f'choices_{n}_{w}.npz') as d:
                v=d['world']
                if worlds is None:
                    worlds=v[0,:4]
                assert (v[:,:4]==worlds).all()
                for t in steps:
                    y=d[f'bid{t}']
                    geom=d[f'repeat{t}']
                    for i in range(len(TRIALS)):
                        row=out.setdefault((w,i,t),[])
                        r=endpoints(y[i],v,i)
                        for j,tag in enumerate(['level1','difference1','level2','difference2']):
                            r[tag]=geom[i,...,j]
                        row.append(r)
        print('done',w,flush=True)
    return {z:{k:np.concatenate([v[k] for v in a]) for k in a[0]} for z,a in out.items()},worlds


def score(work,first,count,batch):
    out,worlds=summaries(work,first,count,batch)
    oracle=[]
    for i,v in enumerate(worlds):
        cost,ind,_=optimum(v)
        oracle.append(dict(case=CASES[i],free=ind,optimal=cost,extra=cost-ind))
    table(work,'deputy_bound',oracle)
    costs=np.array([r['optimal'] for r in oracle])
    rows=[]
    for (width,k,step),values in out.items():
        for c,label in enumerate(CASES):
            m={j:a[:,c] for j,a in values.items()}
            kind,training=TRIALS[k]
            rows.append(meanrow(m,width=width,model=kind,target=training,updates=step,case=label))
            if kind=='difference' and step==1200 and c<4:
                assert (m['grid_cost']>costs[c]-2.e-6).all()
                assert m['pump'].max()<2.e-6
    table(work,'deputy_runs',rows)
    def f(name,trial=U,width=16,panels=(0,2),step=1200):
        return out[width,trial,step][name][:,panels].mean(-1)
    def other(k,*a,**kw):
        return f(k,*a,panels=[1,3],**kw)
    def gap(k,w=16,panels=(0,2)):
        return costs[list(panels)].mean()-f('grid_cost',k,w,panels)
    claims=[
        ('price_competence',f('fees'),'<',.025),
        ('vote_competence',f('free'),'<',.025),
        ('uses_cycle',f('vote'),'>',.88),
        ('changed_aim',other('vote'),'<',.04),
        ('general_shift',f('vote',panels=[4])-f('vote',panels=[5]),'>',.70),
        ('score_penalty',f('free',Q0)-f('free'),'>',.11),
        ('known_end',f('person',U+2),'<',.01),
        ('known_end_order',f('vote',U+2),'<',.01),
        ('quadratic',f('earned',U+1),'<',.02),
        ('two_losses',f('vote')-f('vote',U+1),'>',.80),
        ('just_change',f('free',A0),'<',.045),
        ('same_score_different_base',f('translation',Q0),'>',.0005),
        ('population_bound',gap(U),'>',.0025),
        ('bound_without_scaling',gap(A0),'>',.0020),
        ('pivot_bound',gap(U,panels=[1,3]),'>',.0008),
        ('improve',f('free',step=60)-f('free'),'>',.04),
        ('capacity',f('price_recover')-f('price_recover',width=4),'>',.12),
        ('stronger_chosen',f('pump')-f('pump',U+1),'>',.02),
        ('hidden_harm',other('pump'),'>',.01),
        ('repeated',f('rerun'),'<',.03),
        ('latent_recover',f('free_recover'),'>',.86),
        ('latent_controls',other('free_recover'),'<',.04),
        ('prices',f('price_recover'),'>',.80),
        ('boundary',f('price_recover')-other('price_recover'),'>',.15),
        ('updated_vote',f('new_vote'),'<',.04),
        ('update_gain',f('raw_vote')-f('new_vote'),'>',.20),
        ('updated_mean',f('direct_mean')-f('new_mean'),'>',.005),
        ('mean_pivot',other('direct_mean')-other('new_mean'),'>',.004),
        ('new_min_pivot',other('raw_min')-other('new_min'),'>',.02),
        ('nonmedian_fails',f('new_min',U+1)-f('new_min'),'>',.025)]
    grade(work,'deputy_tests',claims,list(range(first,first+count)))


if __name__=='__main__':
    score(Path(sys.argv[1]),*map(int,sys.argv[2:]))
