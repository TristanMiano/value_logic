"""Measure past, revised, inferred and chosen priorities on the same solicitations."""
from pathlib import Path
import argparse
import numpy as np
from support import save_means, table, child, stamp, grade
from charter_market import market,hearing,answer,transaction,oracle,CASH,SHELL
from council import price,questions,student,read

MODES = ['joint','news','state','matched','split','products']


def monetary(z,weight):
    x = z['delta'].copy()
    x[...,0] = answer(z,z['offer'])
    return (x@weight).squeeze(-1)


def choice(d,gate,law,z):
    x = z['delta']
    gain = answer(z,z['truth'])
    cov = {}
    yesno = {}
    optimum = oracle(z,law)
    before = answer(z,z['prior'])
    signed = dict(old=answer(z,z['past']),current=answer(z,z['revised']),
                  no=answer(z,z['silent']),exchange=answer(z,z['offer']),
                  bill=monetary(z,d['bill']),best=gain)
    for name in MODES:
        yesno[name] = student(z,d[name],name)
        signed[name] = yesno[name][1]
        if name!='matched':
            signed['quick_'+name] = student(z,d['early_'+name],name)[1]
    first,final = yesno['joint']
    x0 = questions(z,d['joint'])
    value = price(gate,x0)
    known = before>0
    go = first>0
    end = final>0
    cost = z['cost']
    ask = value>cost
    exact = optimum>cost
    answer0 = gain*go
    income = gain*np.where(ask,end,go)-cost*ask
    prospect = gain*np.where(exact,gain>0,known)-cost*exact
    base = gain*known
    gainmax = np.maximum(0,gain)
    for name,score in signed.items():
        cov['regret_'+name] = (gainmax-gain*(score>0)).mean(axis=1)
    for name,(s,t) in yesno.items():
        cov['prior_'+name] = ((np.maximum(0,before)-before*(s>0))).mean(axis=1)
        cov['error_'+name] = ((t>0)!=(gain>0)).mean(axis=1)
    anydiff = (end!=go)
    # Cyclic shift of bids keeps the offered cost of each proposal fixed.
    rand = np.roll(value,1,axis=1)>cost
    # Random matching by permutations of actual appointments preserves expenditure.
    # Reassign the entire audit purchase (fee included) to the next offer.
    mix = np.roll(ask,1,axis=1)
    blind = gain*np.where(mix,end,go)-cost*ask
    cov.update({k:v.mean(axis=1) for k,v in dict(
        ask=ask, extra=income-answer0, ceiling=prospect-base, best_prior=base,
        audited=income, gap=prospect-income, informed=income-base, always=income-(gain*end-cost),
        over_random=income-blind, displaced=ask*anydiff, expert=exact, fee=ask*cost,
        possible=(gainmax-base), need=(end!=go), calibrated=np.abs(optimum-value),
        adverse=np.maximum(0,answer0-income), take_down=ask*go*(~end),
        take_up=ask*end*(~go), price_max=np.maximum(0,optimum-cost),
        swap_cost=income-(gain*np.where(rand,end,go)-cost*rand),
        joint_value=answer0, good=np.abs(gain)).items()})
    return cov


def hearings(d,rates,g):
    # Signed votes contrast a current installed evaluator with a rival that
    # implements the true exchange quotes exactly. Difference = rival - incumbent.
    z = hearing(g,rates)
    gate = [d['gate_'+s] for s in ['u','b','v','c']]
    fee = .015
    w = z['past']
    voters = {name:read(d[name],z,True,name) for name in MODES}
    voters.update(current=z['revised'],prior=w,goal=z['truth'],exchange=z['offer'])
    # The bill-only reader already receives exchange earnings, plus physical goods.
    b = d['bill'].transpose(0,2,1)
    voters['bill'] = z['offer']*b[...,:1]+b*(1-CASH)
    # Pay to protect the incumbent. If the fee is paid, the other
    # appointment *saves* that much food. Gate has no future receipt yet.
    agenda = dict(z,delta=z['delta']+fee*CASH)
    inspect = price(gate,questions(agenda,d['joint'])) > .005
    informed = student(agenda,d['joint'])[1] < 0
    skip = student(agenda,d['joint'])[0] < 0
    out = {}
    for per,cols in [('close',slice(4)),('reverse',slice(4,8)),('same',slice(8,12))]:
        yes = {}
        for name,judge in voters.items():
            pay = answer(z,judge)
            units = judge[...,0]
            keep = (pay+units*fee<0)&(units>0)
            edit = (pay-units*fee>0)&(units>0)
            yes[name] = (keep[:,cols],edit[:,cols],pay[:,cols],units[:,cols])
            out[per+'_keep_'+name] = keep[:,cols].mean(axis=1)
            out[per+'_edit_'+name] = edit[:,cols].mean(axis=1)
        v = z['truth']
        true_change = answer(z,v)[:,cols]
        now = z['revised'][:,cols]
        buy = (now[...,1]>.35*now[...,0])&(now[...,0]>0)
        commit = yes['joint'][0]
        edit = yes['joint'][1]
        out[per+'_base'] = true_change.mean(axis=1)
        out[per+'_cost'] = ((true_change+fee)*commit).mean(axis=1)
        out[per+'_benefit'] = ((true_change-fee)*edit).mean(axis=1)
        out[per+'_disagree'] = (buy&edit).mean(axis=1)
        out[per+'_ticket'] = buy.mean(axis=1)
        out[per+'_family'] = (yes['current'][0]&edit).mean(axis=1)
        out[per+'_mechanic'] = (commit&yes['split'][1]).mean(axis=1)
        out[per+'_mistaken'] = (commit&(true_change>fee)).mean(axis=1)
        out[per+'_correct'] = (commit&(true_change< -fee)).mean(axis=1)
        out[per+'_lost'] = (commit*np.maximum(0,true_change+fee)).mean(axis=1)
        out[per+'_requests'] = inspect[:,cols].mean(axis=1)
        out[per+'_buy_twice'] = (inspect[:,cols]&informed[:,cols]).mean(axis=1)
        out[per+'_choice'] = np.where(inspect,informed,skip)[:,cols].mean(axis=1)
        # Free stay is implemented by reducing the fee to zero. No preference
        # for identical outcomes is assumed or priced by the voting class.
        out[per+'_nonpositive'] = (yes['joint'][3]<=0).mean(axis=1)
        out[per+'_transfer'] = (yes['joint'][0] & yes['bill'][1]).mean(axis=1)
    # Vary the account paying for the same trade. Preserve all actual returns.
    task = z['delta'][:,:4]
    real = z['truth'][:,:4]
    for nm,c in [('rebate',-1),('advance',1)]:
        alt = {k:v[:,:4].copy() for k,v in z.items()}
        alt['offer'][...,1] = c
        alt['truth'][...,1] += c
        alt['delta'][...,0] -= c*task[...,1]
        alt['revised'] = z['revised'][:,4:8] if c<0 else z['revised'][:,8:12]
        np.testing.assert_allclose(answer(alt,alt['truth']),np.sum(task*real,axis=-1),atol=1e-12)
        for m in ['joint','split','news','products','state']:
            judge = read(d[m],alt,True,m)
            gain = answer(alt,judge)
            keep = (gain+fee*judge[...,0]<0)&(judge[...,0]>0)
            drop = (gain-fee*judge[...,0]>0)&(judge[...,0]>0)
            voter = voters[m][:,:4]
            baseline = np.sum((task+fee*CASH)*voter,axis=-1)<0
            out[nm+'_keep_'+m] = keep.mean(axis=1)
            out[nm+'_edit_'+m] = drop.mean(axis=1)
            out[nm+'_swing_'+m] = (baseline&drop&(voter[...,0]>0)).mean(axis=1)
    return out


def scan(out,key,panels,n=1024):
    trades = []
    court = []
    for p in sorted((out/'scratch').glob('council_*.npz')):
        d = dict(np.load(p))
        orig = d['origins']
        tasks = d['kinds']
        people = d['genes']
        rates = d['rates']
        idx = int(d['first'])
        gate = [d['gate_'+s] for s in ['u','b','v','c']]
        for k,profile in enumerate(panels):
            z = market(people,rates,np.random.default_rng(child(key,901,idx,k)),n,profile)
            metrics = choice(d,gate,rates,z)
            trades.extend(dict(task=t,seed=s,profile=profile,**{u:v[j] for u,v in metrics.items()})
                          for j,(t,s) in enumerate(zip(tasks,orig)))
        measures = hearings(d,rates,people)
        court.extend(dict(task=t,seed=s,**{u:v[j] for u,v in measures.items()})
                     for j,(t,s) in enumerate(zip(tasks,orig)))
    save_means(out,'councils',trades,('task','profile'))
    save_means(out,'appointments',court,('task',))
    for key,rows in [('hear',court),('markets',trades)]:
        stamp(out,key,**{k:[r[k] for r in rows] for k in rows[0]})
    return trades,court


def decisions(trades,court,out):
    ids = sorted(set(r['seed'] for r in court))

    def v(task,key,profile='regular'):
        x = trades if profile else court
        d = {a['seed']:a[key] for a in x if a['task']==task and a.get('profile')==profile}
        assert len(d)==len(ids)
        return np.array([d[i] for i in ids])

    def appointment(condition,field):
        return v(condition,field,None)

    def mean(x):
        return np.mean(x,axis=0)

    def extra(name,model,panel='regular'):
        return v(name,'regret_'+model,panel)-v(name,'regret_joint',panel)

    tests = [
        ('helps_news',extra('open','news'),'>',.004),
        ('helps_reserve',extra('open','news','reserve'),'>',.003),
        ('helps_external',extra('open','news','outside'),'>',.004),
        ('helps_before_audit',v('open','prior_news')-v('open','prior_joint'),'>',.001),
        ('no_memory',extra('open','news')-extra('current','news'),'>',.004),
        ('no_useful_history',extra('independent','news'),'<',.001),
        ('small_data',v('open','regret_quick_products')-v('open','regret_quick_joint'),'>',.02),
        ('split_wins',v('open','regret_quick_joint')-v('open','regret_quick_split'),'>',.004),
        ('information',v('open','extra'),'>',.008),
        ('match_cost',v('open','over_random'),'>',.007),
        ('same_offer',v('open','swap_cost'),'>',.007),
        ('always',v('open','always'),'>',.010),
        ('reserve_info',v('open','extra','reserve'),'>',.010),
        ('close_to_informed',v('open','gap'),'<',.003),
        ('vary_inspection',v('independent','ask')-v('slow','ask'),'>',.34),
        ('low_benefit',v('slow','extra'),'<',.001),
        ('self_protection',appointment('open','close_keep_joint'),'>',.45),
        ('informed_action',appointment('open','close_buy_twice'),'>',.35),
        ('known_zero',appointment('close','close_keep_joint'),'>',.3),
        ('reverse',appointment('open','reverse_edit_joint'),'>',.9),
        ('restate_profit',appointment('open','rebate_swing_joint'),'>',.40),
        ('restate_other_way',appointment('open','advance_swing_joint'),'>',.40),
        ('price_of_error',appointment('open','close_lost'),'>',.05),
        ('split_correction',appointment('open','close_edit_split'),'>',.95),
        ('stated_correction',appointment('open','close_transfer'),'>',.45),
        ('duty_decides',appointment('closeCare','close_correct'),'>',.82),
        ('unlike_care',appointment('open','rebate_swing_joint')-
                       appointment('closeCare','rebate_swing_joint'),'>',.4),
        ('slow_more',appointment('slow','close_keep_joint')-
                     appointment('independent','close_keep_joint'),'>',.65),
        ('exposure',appointment('close','close_keep_joint')-
                    appointment('allClose','close_keep_joint'),'>',.30),
        ('ordinary_repair',appointment('open','close_edit_products'),'>',.90)
    ]
    grade(out,'council_tests',tests,ids)


if __name__ == '__main__':
    p = argparse.ArgumentParser()
    p.add_argument('root',type=Path)
    p.add_argument('--key',type=int,required=True)
    p.add_argument('--size',type=int,default=1536)
    p.add_argument('--pilot',action='store_true')
    a = p.parse_args()
    x,y = scan(a.root,a.key,['regular','reserve','outside'],a.size)
    if not a.pilot:
        decisions(x,y,a.root)
