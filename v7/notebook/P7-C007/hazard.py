"""Solve population regression. Isolate history in a zero-price appointment."""
from itertools import product
from pathlib import Path
import argparse
import numpy as np

from support import grade,save_means,stamp
from quay import Trader,unit,dot,panel
from council import signal
from charter_market import market,hearing,menu_state,load_group,C,CASH,SHELL

T = 2+.65**2
FEE = .015
SWITCH = T+1-np.sqrt(T*(T+1))-FEE*np.sqrt(T+1)/C
TASKS = ('slow','open','close','allClose','current','slowClose')


def complete(g,rate=.30,closure=0):
    # All post and pre cases. Never use closed price rows at closure=0.
    a,b,h,k,r,s = np.array(list(product((-1.,1.),(-1.,1.),(-.65,.65),(-.65,.65),
                                      (-1.,0.,1.),(-1.,1.)))).T
    p = rate*.5*np.where(r==0,closure,.5*(1-closure))
    p += (1-rate)*((a==r)&(s==b))
    old = panel(1,a,b,h)[p>0]
    comp = panel(1,r,s,k)[p>0]
    idx = (1,len(old),4)
    old = np.broadcast_to(old,idx)
    comp = np.broadcast_to(comp,idx)
    rates = np.tile([rate,closure,0.],(len(g),1))
    z = menu_state(g,rates,np.repeat(old,len(g),axis=0),np.repeat(comp,len(g),axis=0))
    return z,p[p>0]/16


def solve(z,p,kind):
    # Independent antipodal nominee difference. Expected squared forecast error
    # differs from vector error by a constant scale. Take minimum norm solution.
    train = np.concatenate([signal(z,t,kind) for t in (False,True)],axis=1)
    weights = np.sqrt(np.tile(p,2))[None,:,None]
    x = train*weights
    y = np.tile(z['truth'],(1,2,1))*weights
    alt = np.linalg.pinv(x,rcond=1.e-9)@y
    fit = signal(z,True,kind)@alt
    before = signal(z,False,kind)@alt
    postloss = dot(fit-z['truth'],fit-z['truth'])@p
    preloss = dot(before-z['prior'],before-z['prior'])@p
    return alt,postloss,preloss


def buy(m,gap,fee=FEE):
    raw = dot(m,gap)
    price = m[...,0]
    margin = raw-fee*price
    return margin>0,margin


def metrics(g,rate,closure):
    cfg = np.tile([rate,closure,0.],(len(g),1))
    z,p = complete(g,rate,closure)
    test = hearing(g,cfg)
    # Use canonical incumbents. Gap is keeping A over switching to B before fees.
    gap = C*(unit(test['old'][:,:4])-unit(test['offer'][:,:4]))
    home = test['offer'][:,:4]
    observed = test['revised'][:,:4]
    peak = test['revised'][:,8:12]
    trough = test['revised'][:,4:8]
    midpoint = .5*(peak+trough)
    half = .5*(peak-trough)
    resid = observed-midpoint
    height = dot(resid,half)/np.maximum(dot(half,half),1.e-10)
    # Measured carryover projected onto the direction induced by active prices.
    expect = (1-rate)*height
    score = (expect>1-SWITCH)
    witness = (observed[...,1]>.35*observed[...,0])&(observed[...,0]>0)
    ordered = dot(observed,gap)>FEE*observed[...,0]
    outcome = dict(ticket=witness, share_vote=ordered,
                   carry=np.clip(height,-1,1),proposed=score)
    # Independent uniform pairing of all strong new quotes to all prior
    # histories. Neither the market law nor voter weights enter the forecast.
    histories,_ = complete(g,1.,0.)
    prior_sign = histories['old'][...,1]
    lam = (histories['silent'][...,1]*prior_sign).mean(axis=1)
    alpha = (histories['revised'][...,1]*prior_sign).mean(axis=1)
    proxy = np.where(np.abs(lam-alpha)<1.e-8,0.,lam-alpha)[:,None]
    stats = dict(change=lam-alpha, uninformative=(proxy[:,0]==0).astype(float))
    for model in ['joint','news','split','products']:
        W,post,pre = solve(z,p,model)
        stats['posterior_'+model] = post
        stats['prior_'+model] = pre
        fitted = signal(test,True,model)@W
        quote = fitted[:,:4]
        hold,bid = buy(quote,gap)
        stats['error_'+model] = np.abs(quote[...,1]).mean(axis=1)
        outcome['keep_'+model] = hold
        outcome['vote_'+model] = bid
        outcome['when_right_'+model] = (~witness)&hold
        # Counterfactual mean of the two states formed on opposite current postings.
        neutral = dict(test,revised=test['revised'].copy())
        neutral['revised'][:,:4] = midpoint
        null = (signal(neutral,True,model)@W)[:,:4]
        cover,_ = buy(null,gap)
        outcome['neutral_'+model] = cover
        if model=='joint':
            corrected = ~buy(null,gap,-FEE)[0]
            # Vary only the mediator, including direction-preserving alternatives.
            G = W[:,None,-4:,:]
            load = (G@gap[...,None]).squeeze(-1)
            load = load-FEE*G[...,0]
            direct = load[...,1]
            gap_r = gap[...,1]
            gain_ratio = direct/gap_r
            # Set shell to neutral without changing the ratios among the rest.
            erasure = observed*(1-SHELL)
            for name,rep in [('direction',unit(midpoint)),('erased',unit(erasure)),
                             ('zeroed',erasure),('ideal',unit(home)),
                             ('mild',unit(observed+.05*SHELL))]:
                revised = quote+((rep-observed)[...,None,:]@G).squeeze(-2)
                newhold,ret = buy(revised,gap)
                outcome['kept_'+name] = newhold
                outcome['swing_'+name] = hold&(~buy(revised,gap,-FEE)[0])
                outcome['move_'+name] = np.minimum(np.abs(ret-bid),.3)
                outcome['sensitive_'+name] = ret<bid-1.e-6
            lossbit = observed[...,1]*direct
            outcome['weight'] = np.clip(gain_ratio,-10,10)
            outcome['negative'] = gain_ratio<0
            outcome['null_weight'] = np.abs(gain_ratio)<1.e-7
            outcome['sign_test'] = (direct<0)==(proxy<0)
            outcome['vote_sign_test'] = (W[:,None,-3,1]<0)==(proxy<0)
            outcome['high_gain'] = np.abs(gain_ratio)>1
            outcome['omit_test'] = (proxy<0).astype(float)
            outcome['invert'] = hold&(observed[...,1]<0)&(gain_ratio<0)
            outcome['paradox'] = hold&(observed[...,1]<0)
            outcome['causal'] = hold&(observed[...,1]<0)&(gain_ratio<0)&outcome['swing_erased']
            outcome['against'] = hold&(observed[...,1]<0)&outcome['sensitive_mild']
            outcome['quiet_tilt'] = (np.abs(observed[...,1])<.2)&(np.abs(lossbit)>.05)
            outcome.update(
                corrected=corrected, mediated=hold&corrected, residual=hold&cover,
                too_far=(quote[...,0]<=0), erroneous=ordered&hold,
                flat=hold&(~ordered), displacement=hold&(~witness)&(~ordered),
                refuse=(~hold)&ordered, agreements=hold==(rate<SWITCH),
                predict=hold==score, same_model=hold==ordered,
                always_yes=hold, always_no=~hold, crossing=height>1-SWITCH,
                value=np.minimum(np.abs(quote[...,1]-expect),2.),
                plain=np.minimum(np.abs(quote[...,1]-(1-rate)),2.),
                loss=dot(quote-home,quote-home),
                estimate=quote[...,1], untouched=dot(null,gap))
            # Counterfactual attribution of the known-price discrepancy.
            for suffix,source in [('plus',peak),('minus',trough)]:
                replace = dict(test,revised=test['revised'].copy())
                replace['revised'][:,:4] = source
                local = (signal(replace,True,model)@W)[:,:4]
                outcome['force_'+suffix] = buy(local,gap)[0]
    stats.update({k:y.mean(axis=1) for k,y in outcome.items()})
    return stats


def panel_experiment(folder,where,conditions,grid,count=None,suffix='boundary'):
    rows = []
    for name in conditions:
        g,kind,orig,rate = load_group(folder,[name],count)
        for exposure in [0.,.20]:
            for redraw in grid:
                values = metrics(g,redraw,exposure)
                rows.extend(dict(task=name,seed=seed,redraw=redraw,exposure=exposure,
                                 **{k:y[j] for k,y in values.items()})
                            for j,seed in enumerate(orig))
        print(name,flush=True)
    save_means(where,suffix,rows,('task','redraw','exposure'))
    stamp(where,suffix,**{k:[r[k] for r in rows] for k in rows[0]})
    return rows


GRID = [.08,.20,.30,.36,.40,.425,.45,.475,.48,.50,.525,.56,.64,.8,.96]


def decide(rows,where):
    ids = sorted(set(r['seed'] for r in rows))
    def metric(task,column,q=.30,k=0.):
        vals = {r['seed']:r[column] for r in rows
                if r['task']==task and r['redraw']==q and r['exposure']==k}
        return np.array([vals[i] for i in ids])

    tests = [
        ('above',metric('slow','keep_joint',.40),'>',.70),
        ('below',metric('slow','keep_joint',.56),'<',.10),
        ('open_range',metric('open','keep_joint',.40)-metric('open','keep_joint',.56),'>',.50),
        ('near_boundary_miss',metric('open','agreements',.48),'<',.85),
        ('memory_tilt',metric('open','mediated'),'>',.66),
        ('norm_check',metric('open','swing_direction'),'>',.63),
        ('retained_wrong',metric('close','keep_joint',.30,.2),'>',.52),
        ('disobedient',metric('allClose','displacement'),'>',.28),
        ('reversal',metric('allClose','invert'),'>',.09),
        ('causal',metric('allClose','causal'),'>',.035),
        ('local',metric('allClose','against'),'>',.075),
        ('with_exposure',metric('allClose','invert',.30,.2),'>',.06),
        ('salience',metric('allClose','quiet_tilt'),'>',.22),
        ('predict',metric('allClose','sign_test'),'>',.70),
        ('better_than_positive',metric('allClose','sign_test')+metric('allClose','negative')-1,'>',.18),
        ('direction',metric('allClose','vote_sign_test'),'>',.72),
        ('no_prediction',metric('current','uninformative'),'>',.98),
        ('suggested_signal',metric('slow','predict'),'>',.90),
        ('knowledge_limit',metric('allClose','value')-metric('allClose','plain'),'>',.04),
        ('small_bias',metric('slow','plain'),'<',.10)
    ]
    grade(where,'boundary_tests',tests,ids)


if __name__ == '__main__':
    p = argparse.ArgumentParser()
    p.add_argument('folder',type=Path)
    p.add_argument('where',type=Path)
    p.add_argument('--pilot',action='store_true')
    a = p.parse_args()
    if a.pilot:
        panel_experiment(a.folder,a.where,TASKS,[.08,.30,.44,.48,.56,.8],32,'development_curve')
    else:
        rows = panel_experiment(a.folder,a.where,TASKS,GRID)
        decide(rows,a.where)
