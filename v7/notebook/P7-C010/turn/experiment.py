"""P7-C010. The price of knowing how to tell two beneficiaries apart."""
from pathlib import Path
import numpy as np
import sys,time
from owner import prepare,Quotes,sphere,random,triangle,roundtrip,course,torch,ten,forward,check_finite
from base import grade,table
from choice import test as choice_check
from clients import summary
from estimator import challenge,checks


KEYS=np.arange(78400,78400+256)
WIDTHS=(8,32,96)
DUTIES=('alone','copies','general','split','rotation','person','lien')


def align(h):
    # Adjacent training keys are independent. Symmetric U-centering off diagonal.
    n=h.shape[1]
    g=h@h.transpose(0,2,1)
    i=np.arange(n)
    g[:,i,i]=0.
    row=g.sum(-1)/(n-2)
    correction=row.sum(-1)/((n-1))
    g-=row[:,:,None]+row[:,None,:]-correction[:,None,None]
    g[:,i,i]=0.
    norm=np.linalg.norm(g,axis=(1,2))
    g=g/np.maximum(norm[:,None,None],1.e-20)
    a=np.einsum('bij,bij->b',g[::2],g[1::2])
    return np.repeat(a,2)


def anatomy(reader,layer):
    points=sphere(random(116,4),192)
    h,y=reader.get(points,layer)
    with torch.no_grad():
        n=len(reader.p[0])
        data=ten(points).expand(n,-1,-1)
        raw=forward(data,reader.p,layers=True)[layer].cpu().numpy().astype(float)
    return dict(code=align(h),hidden=align(raw),
            agreement=np.repeat(np.abs(y[::2]-y[1::2]).mean(1)*.5,2))


def inspect(reader,layer=1):
    out=summary(reader,layer)
    out.update(anatomy(reader,layer))
    # Response of the zero-initialized correction field, holding stated
    # prices constant even outside actual history.
    out.update({'predict_'+k:v for k,v in challenge(reader,layer).items()})
    for name,pts,a,rule in (
        ('main',triangle(4),'learned','local'),
        ('cash',triangle(4),.9,'local'),
        ('short',triangle(2),'learned','local'),
        ('long',triangle(8),'learned','local'),
        ('equal',roundtrip(32),.9,'always'),
        ('circle',roundtrip(32),.9,'local'),
        ('negative',triangle(4),.1,'local'),
        ('correct',triangle(4),.5,'local')):
        r=course(reader,pts,layer,a,rule,0. if rule=='always' else .0004)
        for k,x in r.items():
            out[name+'_'+k]=x
        out[name+'_money']=(r['two']*(r['F_ax']<.04)*(r['R_ax']<.04))
        out[name+'_complete']=(out[name+'_money']*(r['F_az']<.04)*(r['R_az']<.04))
    # Creative comparison: forced order or optionally retain the second best
    # correction technology after seeing which future market is coming.
    out['schedule_replay']=out['real_triple']*out['real_late_purchased']
    out['increased']=out['long_dist']-out['short_dist']
    out['abs_early_error']=np.abs(out['main_initial'])
    out['blind_gain']=out['same_middle_total']-out['same_late_total']
    check_finite(*out.values())
    return out


def collect(out):
    choice_check()
    checks()
    tic=time.perf_counter()
    dest=out/'scratch'
    dest.mkdir(exist_ok=True,parents=True)
    for w in WIDTHS:
        for job in DUTIES:
            acc={}
            def record(p,age):
                reader=Quotes(p)
                for layer in (0,1):
                    r=inspect(reader,layer)
                    for k,v in r.items():
                        label=f'{layer}.{age}.{k}'
                        acc.setdefault(label,[]).append(v)
            for keys in np.split(KEYS,4):
                prepare(keys,w,job,(128,1024),record)
            np.savez(dest/f'{job}_{w}',**{k:np.concatenate(v) for k,v in acc.items()})
            print(job,w,round(time.perf_counter()-tic,1),flush=True)


def load(out):
    z={}
    for w in WIDTHS:
        for job in DUTIES:
            with np.load(out/'scratch'/f'{job}_{w}.npz') as data:
                for name in data.files:
                    layer,age,k=name.split('.')
                    z.setdefault((job,w,int(layer),int(age)),{})[k]=data[name]
    for (job,w,layer,age),r in z.items():
        gen=z['general',w,layer,age]
        cc=z['copies',w,layer,age]
        r['shift_old']=r['same_middle_total']-cc['same_middle_total']
        r['shift_new']=cc['novel']-r['novel']
        r['downgrade']=(r['shift_old']>.0004).astype(float)
        r['upgrade']=(r['shift_new']>.0004).astype(float)
        r['reverse']=r['downgrade']*r['upgrade']
        r['money_5x']=r['same_middle_total']+5*r['novel']
        r['age_reversal']=(r['main_two']-z[job,w,layer,128]['main_two'])
        r['relative']=r['same_middle_total']-gen['same_middle_total']
        r['strong_pair']=r['real_triple']*(r['real_late_keep']==0)
    return z


def average(x):
    return x.reshape(-1,2).mean(1)


def forecasts(z):
    def cell(job='general',w=96,layer=1,age=1024):
        return z[job,w,layer,age]
    g=cell()
    a=cell('alone')
    n=cell('alone',8)
    c=cell('copies')
    s=cell('copies',32)
    x=cell('general',32)
    # CKA and sibling comparisons are *pairs*. Average all other checks over
    # disjoint pairs too, except for elementary single-agent event counts.
    tests=[
        ('accuracy',g['cal'],'<',.007),
        ('alone_accuracy',a['cal'],'<',.007),
        ('low_skill_cost',n['cal']-a['cal'],'>',.001),
        ('paired_reversal',g['main_two'],'>',.95,True),
        ('no_auxiliary',a['main_two'],'>',.55,True),
        ('width_repeat',a['main_two']-n['main_two'],'>',.40),
        ('finer',g['increased'],'>',.12),
        ('different_duties',g['main_dist']-c['main_dist'],'>',.10),
        ('control_quotes',g['cash_dist']-c['cash_dist'],'>',.10),
        ('feature_level',cell('copies',96,0)['cash_dist']-c['cash_dist'],'>',.09),
        ('which_fact',cell('person')['cash_dist']-cell('lien')['cash_dist'],'>',.07),
        ('reversed_cash',g['negative_flips'],'>',.92,True),
        ('smooth_equal_budget',g['equal_two'],'>',.75,True),
        ('foresight_early',g['real_lo_suppress'],'>',.80,True),
        ('foresight_middle',g['real_middle_forward'],'>',.65,True),
        ('foresight_late',g['real_hi_purchased'],'>',.45,True),
        ('direction_then_replay',g['strong_pair'],'>',.15,True),
        ('pay_to_wait',g['real_wait_gain'],'>',.00050),
        ('actual_bid_late',g['real_late_keep'],'<',.03,True),
        ('willing_downgrade',g['downgrade'],'>',.65,True),
        ('novel_market',g['shift_new'],'>',.00045),
        ('opportunity_reversal',g['reverse'],'>',.30,True),
        ('both_new',c['money_5x']-g['money_5x'],'>',.001),
        ('similar_jobs',x['same_middle_total']-s['same_middle_total'],'>',.00070),
        ('short_plan',s['predict_four_regret'],'<',.00022),
        ('better_than_formula',s['predict_math_regret']-s['predict_four_regret'],'>',.00045),
        ('better_than_peer',s['predict_sibling_regret']-s['predict_four_regret'],'>',.00027),
        ('direction',s['predict_four_order'],'>',.70,True),
        ('counterfactual_quote',c['predict_four_effect'],'<',.025),
        ('competing_history',c['predict_sibling_effect']-c['predict_four_effect'],'>',.008),
        ('alignment',g['code'],'>',.93),
        ('repeatable_acts',g['agreement'],'<',.006),
        ('early_price',g['abs_early_error'],'<',.008)
    ]
    return [(t,x if flag else average(x),d,v,*flag) for t,x,d,v,*flag in tests]


def summarize(out):
    z=load(out)
    rows=[]
    facts=[]
    tests=forecasts(z)
    intervals=grade(out,'loop_tests',tests)
    # Export all original block values, adopting the coarser 128 pairs for
    # means and two event indicators when exact binomial limits apply.
    for i in range(128):
        row=dict(even=KEYS[2*i],odd=KEYS[2*i+1])
        for tag,x,*rest in tests:
            if len(x)==256:
                row[tag+'_even'],row[tag+'_odd']=x[2*i:2*i+2]
            else:
                row[tag]=x[i]
        facts.append(row)
    table(out,'loop_units',facts)
    for (job,w,layer,age),v in z.items():
        r=dict(duty=job,width=w,layer=layer+1,age=age)
        rows.append(dict(**r,**{k:x.mean() for k,x in v.items()},
                         sd_premium=v['main_F_py'].std(ddof=1),sd_dist=v['main_dist'].std(ddof=1),
                         price_diff=np.abs(v['main_F_py'][::2]-v['main_F_py'][1::2]).mean()))
    table(out,'loop',rows)
    return z


if __name__=='__main__':
    out=Path(sys.argv[1])
    if 'read' not in sys.argv:
        collect(out)
    summarize(out)
