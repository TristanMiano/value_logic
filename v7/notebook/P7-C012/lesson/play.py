"""Play, representation checks and paid deployments in paired school markets."""
from pathlib import Path
import argparse
import csv
import time
import numpy as np
from ford import school, board, both, bids, ridge, SCHOOLS, JOBS

S = len(SCHOOLS)
W = (32,64)
SMALL,LARGE = (32,512)
AUDIT,TEST = (2048,8192)
QUERY = 64
LAGS = (1,4,8)
PRICE = .005
FEE = .04
HERE = Path(__file__).resolve().parent


def aligned(x,y):
    # Unbiased linear HSIC in feature space, normalized as in P7-C010 hex/metrics.py.
    x=x-x.mean(1,keepdims=True)
    y=y-y.mean(1,keepdims=True)
    n=x.shape[1]
    def u(a,b):
        r=(a*a).sum(-1)
        s=(b*b).sum(-1)
        return (((a.transpose(0,2,1)@b)**2).sum((1,2)) -
                n/(n-2)*(r*s).sum(1) +
                r.sum(1)*s.sum(1)/((n-1)*(n-2)))
    return u(x,y)/np.sqrt(u(x,x)*u(y,y))


def own(x,pred):
    # Evaluate each teacher on the reward it practices, averaging its trained outputs.
    y=bids(x,[0,8,16,24])
    reward=np.stack([np.sign(y[:,[0]]).repeat(4,1), y[:,[0]].repeat(4,1),
                     np.sign(y[:,[2]]).repeat(4,1), y, np.sign(y),
                     y[:,[0]].repeat(4,1), np.sign(y[:,[0]]).repeat(4,1)])
    gap=reward[...,0]-reward[...,1]
    score=pred[:,:,0]-pred[:,:,1]
    score[:3]=score[:3,:,:1]
    value=(gap*np.sign(score)).sum(1)/np.abs(gap).sum(1)
    return np.r_[value.mean(1),np.nan]


def game(key,n):
    x=board(key,n)
    y=bids(x,JOBS)
    return x,y


def features(fit,x):
    rep,pred=fit.read(x)
    return [(h.mean(2),h[:,:,0]-h[:,:,1]) for h in rep],pred


def outcome(action,y):
    # Axes independent of board and job are batch axes.
    d=y[...,0]-y[...,1]
    success=(action==(d>0)) | (d==0)
    value=((np.where(success,1,-1)*np.abs(d)).sum(-2)/np.abs(d).sum(0))
    wins=(np.where(action,y[:,:,0],y[:,:,1])>0)
    return success, value, wins


def strata(hit,choices,y):
    # hit is pupil, fit, school, board, job. y is the corresponding lot margin gap.
    a,b=choices[:,0],choices[:,1]
    agree=(a==b).mean((0,2,3))
    loss=(((a!=b)*np.abs(y)).sum(2)/np.abs(y).sum(0)).mean((0,2))
    merit=(np.where(hit,1,-1)*np.abs(y)).sum(3)/np.abs(y).sum(0)
    return agree,loss,np.abs(merit[:,0]-merit[:,1]).mean((0,2))


def difference(x):
    return x[:,0].astype(float)-x[:,1]


def deal(x,h):
    # Both assigned the same lesson uniformly versus split uniformly.
    a,b=difference(x)
    return .5*a*np.roll(b,-h,axis=-1)


def two(prices,what):
    # Both and either should give exact opposite prices.
    a,b=what[:,0],what[:,1]
    def payoff(left,right):
        return np.mean(prices(left,right),axis=-2)
    return .5*(payoff(a[0],a[1])+payoff(b[0],b[1])-payoff(a[0],b[1])-payoff(b[0],a[1]))


def audit(pairs,decisions):
    # Units charged for solving both clients' opening problems at one published board.
    # Given all four actors' binary recommendations, only cases where both differ
    # can affect the difference in the two collective prices.
    cost=(decisions!=0)
    assert np.all(pairs[~cost]==0)
    n=cost.sum(-2)
    take=cost & (cost.cumsum(-2)<=QUERY)
    return ((take*pairs).sum(-2)/np.maximum(take.sum(-2),1)*n/AUDIT,
            np.minimum(n,QUERY))


def estimate(current,choices,lag):
    prices=deal(current,lag)
    sample=prices[:,:AUDIT]
    actual=prices[:,AUDIT:].mean(-2)
    sign=deal(choices,lag)
    focus,counts=audit(sample,sign[:,:AUDIT])
    a,b=difference(current)
    marginal=.5*a[:,:AUDIT].mean(-2)*np.roll(b[:,:AUDIT].mean(-2),-lag,axis=-1)
    # Actual difference if the two boards are drawn independently from the test list.
    separate=.5*a[:,AUDIT:].mean(-2)*np.roll(b[:,AUDIT:].mean(-2),-lag,axis=-1)
    return {
        'truth':actual,
        'raw':sign[:,:AUDIT].mean(-2),
        'marginal':marginal,
        'separate':separate,
        'freq':np.mean(sign[:,:AUDIT]!=0,axis=1),
        'queries':counts,
        'random':sample[:,:QUERY].mean(-2),
        'focus':focus,
        'full':sample.mean(-2)
    }


def independent_prizes(action,outcomes):
    """Two opposing clients on the same row, evaluated against a random hurdle.

    A shared margin target versus opposite or independent targets, with exactly
    the same law of each target. All targets are uniform over [-2,2].
    """
    first,second=difference(outcome(action,outcomes)[0])
    second=np.roll(second,-8,-1)
    low=np.clip(outcomes.min(-1),-2,2)
    high=np.clip(outcomes.max(-1),-2,2)
    b=np.roll(low,-8,-1)
    t=np.roll(high,-8,-1)
    def inter(u,v):
        return np.maximum(0,np.minimum(high,v)-np.maximum(low,u))/4
    anti=inter(-t,-b)
    assert not anti.any()
    d=.5*first*second
    return dict(same=(d*inter(b,t)).mean(-2),
                independent=(d*(high-low)*(t-b)/16).mean(-2))


def one(block,w):
    def key(n):
        return [32170,w,block,n]
    pupil=[game(key(80+i),LARGE) for i in range(2)]
    x,y=game(key(82),AUDIT+TEST)
    d=y[...,0]-y[...,1]
    test=y[AUDIT:]
    gap=d[AUDIT:]
    curves=[]
    checks=[]
    bids_out=[]
    own_scores=[]
    # Training positions are shared across objectives only *within* one fitted school.
    # A and B change all history. C uses A's initialization and B's data.
    schools=[school(key(data),key(4+seed),w=w) for data,seed in [(0,0),(1,1),(1,0)]]
    eval_reps=[]
    learn=[]
    for fit in schools:
        reps,outputs=features(fit,x)
        own_scores.append(own(x[AUDIT:],outputs[:,AUDIT:]))
        eval_reps.append(reps)
        learn.append([features(fit,z)[0] for z,_ in pupil])
    for n in [SMALL,LARGE]:
        direct=[]
        for z,t in pupil:
            def diff(raw):
                v=both(raw).astype(float)
                return v[:,0]-v[:,1]
            raw=diff(x[AUDIT:])@ridge(diff(z[:n])[None],(t[:n,:,0]-t[:n,:,1]))[0]
            direct.append(raw>0)
        direct_hits,direct_value,direct_win=outcome(np.stack(direct),test)
        for layer in range(2):
            actions=[]
            for role,(_,t) in enumerate(pupil):
                arms=[]
                for j in range(3):
                    head=ridge(learn[j][role][layer][1][:,:n],t[:n,:,0]-t[:n,:,1])
                    arms.append((eval_reps[j][layer][1]@head)>0)
                actions.append(arms)
            actions=np.asarray(actions)
            correct,_,_=outcome(actions,y)
            ok,margins,won=outcome(actions[:,:,:,AUDIT:],test)
            for i,s in enumerate(SCHOOLS):
                v=margins[:,:2,i].mean((0,1))
                rv=direct_value.mean(0)
                curves.append(dict(block=block,w=w,n=n,layer=layer+1,school=s,
                                   own=np.mean(own_scores[:2],axis=0)[i],
                                   gain=v.mean(), accuracy=ok[:,:2,i].mean(),
                                   win=won[:,:2,i].mean(), low=v.min(),
                                   broader=(v>rv).mean(), raw_gain=rv.mean(),
                                   raw_accuracy=direct_hits.mean(), raw_win=direct_win.mean()))
            for a,b,name in [(0,1,'both'),(0,2,'data'),(1,2,'init')]:
                if n!=LARGE: continue
                cka,det=[aligned(eval_reps[a][layer][j][:,AUDIT:AUDIT+2048],
                                 eval_reps[b][layer][j][:,AUDIT:AUDIT+2048]) for j in [0,1]]
                agree,risk,change=strata(ok[:,[a,b]],actions[:,[a,b],:,AUDIT:],gap)
                for i,s in enumerate(SCHOOLS):
                    checks.append(dict(block=block,w=w,layer=layer+1,school=s,varied=name,
                                       board=cka[i],moves=det[i],agree=agree[i],
                                       risk=risk[i],gain_shift=change[i]))
            for lag in LAGS:
                panel=estimate(correct[:,:2],actions[:,:2],lag)
                if n==LARGE and lag==1:
                    pair=ok[:,:2].copy()
                    pair[1]=np.roll(pair[1],-lag,axis=-1)
                    np.testing.assert_allclose(panel['truth'],two(np.logical_and,pair),atol=1e-14)
                    np.testing.assert_allclose(-panel['truth'],two(np.logical_or,pair),atol=1e-14)
                win_price=deal(won[:,:2],lag).mean(-2)
                prizes=independent_prizes(actions[:,:2,:,AUDIT:],test) if lag==8 else {}
                for i,s in enumerate(SCHOOLS):
                    for j in range(len(JOBS)):
                        bids_out.append(dict(block=block,w=w,n=n,layer=layer+1,school=s,
                                             lag=lag,job=j,won=win_price[i,j],
                                             **{k:(prizes[k][i,j] if lag==8 else np.nan)
                                                for k in ['same','independent']},
                                             **{k:v[i,j] for k,v in panel.items()}))
    return curves,checks,bids_out


def save(rows,path):
    with path.open('w',newline='',encoding='utf8') as out:
        writer=csv.DictWriter(out,list(rows[0]),lineterminator='\n')
        writer.writeheader()
        for row in rows:
            writer.writerow({k:format(v,'.10g') if isinstance(v,(float,np.floating)) else v for k,v in row.items()})


def play(block,directory):
    directory.mkdir(exist_ok=True,parents=True)
    start=time.monotonic()
    for w in W:
        for name,records in zip(['curves','checks','prices'],one(block,w)):
            save(records,directory/f'{name}_{w}_{block}.csv')
    print(f'block {block} written, {time.monotonic()-start:.2f} s',flush=True)


if __name__=='__main__':
    parser=argparse.ArgumentParser()
    parser.add_argument('first',type=int)
    parser.add_argument('stop',type=int)
    parser.add_argument('--step',type=int,default=1)
    parser.add_argument('--output',type=Path,default=HERE/'local')
    args=parser.parse_args()
    for b in range(args.first,args.stop,args.step):
        play(b,args.output)
